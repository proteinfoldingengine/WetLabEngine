"""A single changed singleton prepares different remote overlaps with no eligible atomic loss."""
from itertools import permutations
import json

from fork_liveness import accepted_losses
from replay import producer, verifier
from two_sided_receiver import holdings


def prepare(m, common_label, branch_order=('H','A','B'), reverse=False):
    first = list(range(2*m))
    second = list(range(2*m,4*m))
    third = list(range(4*m,6*m))
    external = list(range(6*m,7*m))
    tips = {}
    def star(name, labels):
        if len(labels)==1:
            tips[name]=labels[0]
            return name,()
        parts = [[x] for x in labels] if len(labels)<=4 else [labels[:len(labels)//2],labels[len(labels)//2:]]
        children = tuple(star(f'{name}.{j}',part) for j,part in enumerate(parts))
        return name,children[::-1] if reverse else children
    r = second+third
    if common_label:
        r[0]=first[0]
    hubs = [star('U',first+second),star('V',first+third),star('R',r)]
    branches = dict(H=('H', tuple(reversed(hubs)) if reverse else tuple(hubs)),
                    A=star('A',external+first), B=star('B',external+second))
    named = ('G',tuple(branches[n] for n in branch_order))
    names,parents,rows = [],[],[]
    def aggregate(node,p):
        name,children = node
        i=len(names)
        names.append(name)
        parents.append(p)
        rows.append(frozenset({tips[name]}) if not children else frozenset())
        shape=[]
        for child in children:
            j=len(names)
            shape.append(aggregate(child,i))
            rows[i]=rows[i]|rows[j]
        return tuple(shape)
    shape=aggregate(named,-1)
    return names,tuple(parents),tuple(rows),shape


def run(names,parents,rows,shape,palette):
    n=len(names)
    bits=[sum(1<<i for i,r in enumerate(rows) if x in r) for x in palette]
    q=verifier.profile_check(shape,len(bits),bits)
    path=producer.normalize(bits,shape,len(bits),q)
    goal=verifier.model(shape,q,len(bits))[2]
    peak=verifier.path_check(shape,len(bits),q,path,bits,goal)
    end=tuple(frozenset(x for x,z in zip(palette,goal) if z>>i&1) for i in range(n))
    more=producer.normalize(goal,shape,len(bits),q)
    verifier.path_check(shape,len(bits),q,more,goal,goal)
    assert not accepted_losses(rows,parents) and not accepted_losses(end,parents)
    assert end!=rows
    children,target,width=producer.data(shape,q)
    A,B,H=map(names.index,('A','B','H'))
    active=len(frozenset.union(*(end[i] for i in children[0])))
    return dict(overlap=len(end[A]&end[B]),active_labels=active,inner_width=width[H],
                profile={names[i]:v for i,v in target.items()},primitive_edits=len(path)-1,
                max_deviation=peak,atomic_losses_before=0,atomic_losses_at_endpoint=0,
                normalization_idempotent_at_endpoint=True)


def compare(m,branch_order=('H','A','B'),reverse=False):
    n,p,left,shape=prepare(m,True,branch_order,reverse)
    nn,pp,right,ss=prepare(m,False,branch_order,reverse)
    assert n==nn and p==pp and shape==ss
    leaves=set(range(len(p)))-set(p)
    sites=[n[i] for i,(a,b) in enumerate(zip(left,right)) if a!=b]
    changed_leaf,=[n[i] for i in leaves if left[i]!=right[i]]
    assert changed_leaf.startswith('R.') and all(s=='R' or s.startswith('R.') for s in sites)
    assert all(len(a)==len(b) for a,b in zip(left,right))
    assert len(left[n.index('A')]&left[n.index('B')])==m
    palette=sorted(left[0],reverse=reverse)
    a,b=(run(n,p,rows,shape,palette) for rows in (left,right))
    assert a['inner_width']==4*m and b['inner_width']==6*m
    assert (a['overlap'],b['overlap'])==(m,0)
    assert (a['active_labels'],b['active_labels'])==(5*m,6*m)
    assert {i for i in a['profile'] if a['profile'][i]!=b['profile'][i]}=={'H'}
    assert [a['profile']['H'],b['profile']['H']]==[1,2]
    for arm in (a,b):
        del arm['profile']
    return dict(m=m,sites=len(n),tip=changed_leaf,different_prepared_rows=sites,
                initial_remote_overlap=m,common_source=a,no_common_source=b)


def allocation_minima(h,a,b):
    # Enumerate counts of the six allowed nonempty membership types, excluding triple overlap.
    best={}
    for k in range(min(a,b)+1):
        for ha in range(min(a-k,h)+1):
            for hb in range(min(b-k,h-ha)+1):
                singles=(h-ha-hb, a-k-ha, b-k-hb)
                if not k+ha+hb:
                    continue
                total=sum(singles)+ha+hb+k
                best[k]=min(best.get(k,total),total)
    return best


def interruption_controls(common):
    """Change the operation boundary explicitly: abort, optionally cut, then normalize afresh."""
    names,parents,rows,shape=prepare(1,common)
    palette=sorted(rows[0])
    def encode(state):
        return [sum(1<<i for i,r in enumerate(state) if x in r) for x in palette]
    def overlap(goal):
        a,b=(names.index(n) for n in ('A','B'))
        return sum(bool(col & (1<<a)) and bool(col & (1<<b)) for col in goal)
    raw=encode(rows)
    q=verifier.profile_check(shape,len(raw),raw)
    path=producer.normalize(raw,shape,len(raw),q)
    original=overlap(path[-1])
    witness=None
    cases=changed=changed_from_exact_frame=0
    for k,frame in enumerate(path[1:-1],1):
        state=tuple(frozenset(x for x,col in zip(palette,frame) if col & (1<<i)) for i in range(len(rows)))
        local=verifier.profile_check(shape,len(raw),frame)
        baseline=verifier.model(shape,local,len(raw))[2]
        for (i,x),rec in accepted_losses(state,parents).items():
            alt=encode(holdings(rec['after'],len(names)))
            new_q=verifier.profile_check(shape,len(raw),alt)
            alternate=verifier.model(shape,new_q,len(raw))[2]
            cases+=1
            if overlap(baseline)==overlap(alternate):
                continue
            changed+=1
            changed_from_exact_frame+=(local==q)
            if witness is None:
                for f,prof,goal in ((frame,local,baseline),(alt,new_q,alternate)):
                    route=producer.normalize(f,shape,len(raw),prof)
                    verifier.path_check(shape,len(raw),prof,route,f,goal)
                witness=dict(after_primitive=k,optional_loss=[names[i],x],trigger=rec['trigger'],
                             uninterrupted_overlap=original,restart_without_loss=overlap(baseline),
                             restart_after_loss=overlap(alternate))
    assert witness and not changed_from_exact_frame
    return dict(frame_and_legal_atomic_losses=cases,changes_to_remeasured_overlap=changed,
                changes_from_frames_at_original_exact_profile=changed_from_exact_frame,witness=witness)


def experiment():
    family=[compare(m) for m in (1,2,3,4)]
    layouts=0
    for order in permutations(('H','A','B')):
        for reverse in (False,True):
            compare(1,order,reverse)
            layouts+=1
    for m in range(1,17):
        for h,expected in [(4*m,m),(6*m,0)]:
            best=allocation_minima(h,3*m,3*m)
            assert all(n==max(6*m-k,h+k) for k,n in best.items())
            assert [k for k,n in best.items() if n==min(best.values())]==[expected]
    return dict(matched_native_runs=family,small_matched_order_controls=layouts,
                independently_enumerated_scales=16,
                preemption_controls=[interruption_controls(x) for x in (True,False)])


if __name__=='__main__':
    print(json.dumps(experiment(),indent=2,sort_keys=True))
