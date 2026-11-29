"""Complete three-site state graph of the archived clone worker and atomic losses."""
from collections import deque
from itertools import permutations, product
import json

from fork_liveness import accepted_losses
from reconstructed_copy import parent_search, ranks
from replay import atom_verifier
from two_sided_receiver import holdings
from write import case, clone_verifier, produce, tau


def clone_step(rows, u, v, order=(0,1,2)):
    matrix = [sorted(rows[i]) for i in order]
    job = case('M4', 'clone_sequence', 2, [1]*len(rows), tau(matrix), matrix, {'operations':[[u,v]]})
    record = produce(job)
    errors = clone_verifier.verify_record(job,record)
    slots = [row for row in matrix if u in row and v not in row]
    demands = {frozenset((set(row)-{v})|{u}) for row in matrix if v in row and u not in row}
    if record['status'] == 'REFUSED':
        # The archived verifier's REFUSED branch admits only M6/M7. Preserve this discrepancy.
        assert len(demands)>len(slots) and record['facts']['reason']=='slot criterion'
        assert record['path']==[matrix] and errors==['unjustified sufficient-condition refusal']
        return None
    assert record['status'] == 'PASS' and not errors
    back = [order.index(i) for i in range(len(rows))]
    return [tuple(frozenset(frame[i]) for i in back) for frame in record['path']]


def codes(rows):
    return ''.join(str(sum(1<<x for x in row)) for row in rows[1:])


def raw_graph():
    root = frozenset({0,1})
    parents = (-1,0,0)
    graph = {}
    clone_callbacks = {}
    raw_permutations = 0
    for leaves in product((frozenset({0}),frozenset({1}),root),repeat=2):
        rows = (root,)+leaves
        assert parent_search(rows)==(parents,)
        outcomes = {}
        for u,v in permutations((0,1)):
            path = clone_step(rows,u,v)
            end = None if path is None else path[-1]
            outcomes[str(u)+str(v)] = ('refused' if end is None else codes(end))
            for order in permutations(range(3)):
                check = clone_step(rows,u,v,order)
                assert (None if check is None else check[-1])==end
                raw_permutations+=1
            if end is not None:
                assert ranks(rows,parents)==ranks(end,parents)
                # Replay the changed trace against the stock nested-tree guard as well.
                if end!=rows:
                    q = {0:ranks(rows,parents)[0]}
                    assert not clone_verifier.verify_nested([[sorted(r) for r in f] for f in path],
                                                            [[1,2],[],[]],q,2)
            if end not in (None,rows):
                graph.setdefault(codes(rows),set()).add(codes(end))
        clone_callbacks[codes(rows)] = outcomes
        graph.setdefault(codes(rows),set())
        for cell,rec in accepted_losses(rows,parents).items():
            assert atom_verifier.verify_atomic(rec)==(rec['delta_h'],rec['trigger'])
            graph[codes(rows)].add(codes(holdings(rec['after'],3)))
    return graph,clone_callbacks,raw_permutations


def reachable(graph,start):
    todo = deque([start])
    seen = {start}
    while todo:
        for end in graph[todo.popleft()]-seen:
            seen.add(end)
            todo.append(end)
    return seen


def anonymous_signed_batches(rows):
    """Independent exhaustive check of mixed addition/withdrawal batches, including every ordering."""
    parents=(-1,0,0)
    q = ranks(rows,parents)
    cells = [(i,x) for i in (1,2) for x in (0,1)]
    group = []
    for a in permutations((1,2)):
        for b in permutations((0,1)):
            site=(0,)+a
            if all({b[x] for x in row}==rows[site[i]] for i,row in enumerate(rows)):
                group.append((site,b))
    next_states = []
    for mask in range(1,1<<len(cells)):
        selected = frozenset(c for j,c in enumerate(cells) if (mask>>j)&1)
        if any({(site[i],label[x]) for i,x in selected}!=selected for site,label in group):
            continue
        for order in permutations(sorted(selected)):
            state=rows
            for i,x in order:
                if x in state[i] and (i,x) not in accepted_losses(state,parents):
                    break
                end=list(state)
                end[i]=end[i]^{x}
                state=tuple(end)
                if not state[i] or ranks(state,parents)!=q:
                    break
            else:
                continue
            break
        else:
            next_states.append(codes(state))
    return sorted(next_states)


def experiment():
    graph,clones,presentations = raw_graph()
    yes,no,done='11','21','33'  # columns ordered as source then receiver; 1={0}, 2={1}, 3={0,1}
    assert graph[yes]=={done} and not graph[no]
    assert clones[yes]=={'01':done,'10':'refused'} and clones[no]=={'01':no,'10':no}
    assert reachable(graph,yes)==set(graph)
    assert {state for state in graph if not graph[state]}=={'12','21'}
    assert done in graph['13'] and '13' in graph[done]
    full=frozenset({0,1})
    def rows(code):
        return (full,)+tuple(frozenset(x for x in (0,1) if int(ch)&(1<<x)) for ch in code)
    anonymous={k:anonymous_signed_batches(rows(k)) for k in sorted(graph)}
    assert anonymous[yes]==[done] and anonymous[no]==anonymous[done]==[]
    # The result is covariant under reversing the two label names.
    rename=str.maketrans('12','21')
    for a,ends in graph.items():
        assert {b.translate(rename) for b in ends}==graph[a.translate(rename)]
    return dict(fixed_root_two_nonroot_sites=True, state_encoding='source then receiver: 1={0}, 2={1}, 3={0,1}',
                raw_state_graph={k:sorted(v) for k,v in sorted(graph.items())},
                archived_ordered_clone_endpoints=clones, row_order_checks=presentations,
                producer_refusals_rejected_by_stock_record_verifier=sum(v=="refused" for c in clones.values() for v in c.values()),
                anonymous_mixed_batch_graph=anonymous,
                effective_first_events={'both_hold_0':['clone(0,1)'],'source_holds_1':[]},
                raw_terminal_states=['12','21'],raw_cycle_after_write=['33','13','33'])


if __name__=='__main__':
    print(json.dumps(experiment(),indent=2,sort_keys=True))
