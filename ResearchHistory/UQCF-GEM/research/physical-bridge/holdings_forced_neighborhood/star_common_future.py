"""Complete three-worker graphs and an independent path to a common star state."""
from collections import Counter, deque
from functools import lru_cache
from itertools import permutations, product
import json

from fork_liveness import accepted_losses
from replay import producer, verifier
from two_sided_receiver import holdings
from write import case, clone_verifier, produce, tau


def elements(mask):
    return [x for x in range(mask.bit_length()) if mask & (1 << x)]


def row_mask(row):
    return sum(1 << x for x in row)


@lru_cache(maxsize=20000)
def rank(leaves,k):
    return min(test.bit_count() for test in range(1,1<<k) if all(row & test for row in leaves))


def raw_frame(leaves,k):
    return [1+sum(1<<(i+1) for i,row in enumerate(leaves) if row & (1<<x)) for x in range(k)]


def leaf_frame(columns,n):
    return tuple(sum(1<<x for x,col in enumerate(columns) if col & (1<<(i+1))) for i in range(n))


def normalization(leaves,k):
    shape = ((),)*len(leaves)
    raw = raw_frame(leaves,k)
    q = verifier.profile_check(shape,k,raw)
    assert q==[rank(leaves,k)]
    goal=verifier.model(shape,q,k)[2]
    path=producer.normalize(raw,shape,k,q)
    verifier.path_check(shape,k,q,path,raw,goal)
    return [leaf_frame(f,len(leaves)) for f in path]


def clone_call(leaves,k,ops,with_delta=False):
    matrix=[list(range(k))]+[elements(row) for row in leaves]
    q=rank(leaves,k)
    assert q==tau(matrix)
    job=case('M4','clone_sequence',k,[1]*len(matrix),q,matrix,{'operations':[list(op) for op in ops]})
    record=produce(job)
    errors=clone_verifier.verify_record(job,record)
    if record['status']=='REFUSED':
        (u,v),=ops
        slots=[r for r in matrix if u in r and v not in r]
        demands={frozenset(set(r)-{v}|{u}) for r in matrix if v in r and u not in r}
        assert len(demands)>len(slots) and record['path']==[matrix]
        assert errors==['unjustified sufficient-condition refusal']
        return None
    assert record['status']=='PASS' and not errors,errors
    assert all(f[0]==list(range(k)) for f in record['path'])
    trace=[tuple(map(row_mask,f[1:])) for f in record['path']]
    if rank(trace[-1],k)==q:
        nodes=[list(range(1,len(matrix)))]+[[] for _ in leaves]
        assert not clone_verifier.verify_nested(record['path'],nodes,{0:q},k)
    delta=sum(f['after']-f['before'] for f in record['facts']['clones'])
    assert rank(trace[-1],k)==q+delta
    return (trace,delta) if with_delta else trace


def reverse_search(graph,target):
    pred={s:[] for s in graph}
    for state,ends in graph.items():
        for end in ends:
            pred[end].append(state)
    distance={target:0}
    todo=deque([target])
    while todo:
        state=todo.popleft()
        for before in pred[state]:
            if before not in distance:
                distance[before]=distance[state]+1
                todo.append(before)
    return distance


def constructed_targets(start,k,canonical,losses,clones,normalize,commands=None):
    """Never issue a rank-lowering clone. Choose goals for one witness, not for the graph search."""
    def log(command):
        if commands is not None:
            commands.append(command)
    state=start
    q=rank(start,k)
    log(("normalize",))
    state=normalize[state]
    assert state==canonical[q]
    reached=[state]
    while q<min(len(start),k):
        repeated=next(row for row in state if state.count(row)>1)
        absent=next(1<<x for x in range(k) if 1<<x not in state)
        partner=next((r for r in state if r!=repeated),absent)
        u,v=repeated.bit_length()-1,partner.bit_length()-1
        before=state
        log(("clone",u,v))
        state=clones[state,u,v]
        full=(1<<k)-1
        indices=[i for i,r in enumerate(before) if r==repeated]
        changed=indices if q==1 else indices[1:]
        assert len(indices)>=2 and all(state[i]==full for i in changed)
        target=list(before)
        target[indices[-1]]=absent
        for i in changed:
            for x in elements(full ^ target[i]):
                end=list(state)
                end[i] ^= 1<<x
                end=tuple(end)
                log(("loss",i,x))
                assert end in losses[state]
                state=end
        assert state==tuple(target) and rank(state,k)==q+1
        q+=1
        log(("normalize",))
        state=normalize[state]
        assert state==canonical[q]
        reached.append(state)
    return reached


def fixed_word(canonical,k,losses,clones,norm,trigger):
    # Design on rank-one's canonical table BEFORE replaying on every other table.
    commands=[]
    constructed_targets(canonical[1],k,canonical,losses,clones,norm,commands)
    goal=canonical[max(canonical)]
    counts=Counter()
    counter_values=set()
    for start in norm:
        count=0
        state=start
        refused=False
        for command in commands:
            if command[0]=='normalize':
                state=norm[state]
            elif command[0]=='clone':
                _,u,v=command
                end=clones.get((state,u,v))
                if end is None:
                    refused=True
                else:
                    state=end
            else:
                _,i,x=command
                end=list(state)
                end[i] &= ~(1<<x)
                end=tuple(end)
                if end not in losses[state]:
                    refused=True
                else:
                    count+=int(trigger[state,end])
                    state=end
        assert state==goal
        assert max(canonical)-count==rank(start,k)
        counter_values.add(count)
        counts['starts_with_declined_or_excluded_request' if refused else 'all_requests_admitted']+=1
    assert counter_values==set(range(max(canonical)))
    return dict(word=commands,terminal_trigger_counts=sorted(counter_values),request_handling='unavailable or rank-changing clone request leaves state fixed',
                starting_tables=dict(counts))


def acquiring_receivers(initial,path):
    return {i for i,old in enumerate(initial) if any(frame[i] & ~old for frame in path)}


def panel(n,k):
    states=list(product(range(1,1<<k),repeat=n))
    parents=(-1,)+(0,)*n
    norm={}
    clones={}
    losses={}
    trigger={}
    graph={}
    canonical={}
    stats=Counter()
    nonexact={}
    first_trace_count=first_endpoint_count=0
    for state in states:
        q=rank(state,k)
        rows=(frozenset(range(k)),)+tuple(frozenset(elements(r)) for r in state)
        loss=set()
        for rec in accepted_losses(rows,parents).values():
            end=tuple(row_mask(r) for r in holdings(rec['after'],n+1)[1:])
            assert rec['parent']==0 and rank(end,k)==q+int(rec['trigger'])
            trigger[state,end]=rec['trigger']
            loss.add(end)
        losses[state]=loss
        trace=normalization(state,k)
        goal=trace[-1]
        must_ever=set() if loss else acquiring_receivers(state,trace)
        must_end=set() if loss else acquiring_receivers(state,[goal])
        assert all(r.bit_count()==1 for r in goal) and rank(goal,k)==q
        assert canonical.setdefault(q,goal)==goal
        norm[state]=goal
        graph[state]=loss|{goal}
        for u,v in permutations(range(k),2):
            path=clone_call(state,k,[(u,v)])
            if path is None:
                stats['stationary_producer_refusals_with_verifier_disagreement']+=1
                continue
            end=path[-1]
            if rank(end,k)!=q:
                direction='raising' if rank(end,k)>q else 'lowering'
                stats['verified_rank_'+direction+'_clone_calls']+=1
                nonexact.setdefault(direction,dict(initial=state,operation=[u,v],end=end,ranks=[q,rank(end,k)]))
                continue
            must_ever.intersection_update(acquiring_receivers(state,path))
            must_end.intersection_update(acquiring_receivers(state,[end]))
            clones[state,u,v]=end
            stats['verified_exact_clone_calls']+=1
            graph[state].add(end)
        # Independent classification derived from singleton rows and unused-label symmetry.
        uniform_binary = k==2 and len(set(state))==1 and state[0].bit_count()==1
        assert must_ever==(set(range(n)) if uniform_binary else set())
        assert must_end==(set(range(n)) if uniform_binary and state[0]==2 else set())
        first_trace_count+=bool(must_ever)
        first_endpoint_count+=bool(must_end)
    for q,goal in canonical.items():
        found=set(reverse_search(graph,goal))
        assert found=={s for s in states if rank(s,k)<=q}
    for s in states:
        reached=constructed_targets(s,k,canonical,losses,clones,norm)
        assert reached==[canonical[q] for q in range(rank(s,k),min(n,k)+1)]
    top=canonical[min(n,k)]
    distances=reverse_search(graph,top)
    return dict(leaves=n,palette=k,tables=len(states),nonidle_edges=sum(len(v-{s}) for s,v in graph.items()),
                top_canonical=top,max_shortest_calls_to_top=max(distances.values()),
                states_forcing_new_label_at_some_leaf=dict(during_first_call=first_trace_count,at_first_return=first_endpoint_count),
                all_tables_reach_top=len(distances),calls=dict(stats),nonexact_clone_controls=nonexact,
                fixed_nonadaptive_word=fixed_word(canonical,k,losses,clones,norm,trigger))


if __name__=='__main__':
    cases=((2,2),(3,2),(4,2),(2,3),(3,3),(4,3),(2,4))
    print(json.dumps([panel(n,k) for n,k in cases],indent=2,sort_keys=True))
