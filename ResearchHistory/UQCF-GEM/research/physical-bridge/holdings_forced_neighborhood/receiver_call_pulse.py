"""Compare first and later receiver records, including stationary calls and alternative paths."""
from collections import deque
from functools import lru_cache
from itertools import groupby, permutations, product
import json

from fork_liveness import accepted_losses
from replay import atom, atom_verifier, verifier
from star_common_future import clone_call, elements, normalization, rank, raw_frame, row_mask
from two_sided_receiver import columns, holdings


COMMANDS = [('normalize',), ('clone',0,1), ('clone',1,0)]
COMMANDS += [('loss',i,x) for i in (0,1) for x in (0,1)]
PRESENTATIONS = tuple(product(permutations((0,1)),permutations((0,1))))
BOTH = (3,3)


@lru_cache(None)
def trace(leaves,command,order=(0,1),palette=(0,1)):
    """Leaves and command arguments always refer to the physical sites and labels."""
    if command[0]=='loss':
        _,i,x=command
        rows=(frozenset({0,1}),)+tuple(frozenset(elements(mask)) for mask in leaves)
        rec=accepted_losses(rows,(-1,0,0)).get((i+1,x))
        if rec is None:
            return None
        end=tuple(row_mask(r) for r in holdings(rec['after'],3)[1:])
        return (leaves,end)
    encoded=tuple(sum(1<<j for j,x in enumerate(palette) if leaves[i] & (1<<x)) for i in order)
    if command[0]=='normalize':
        path=normalization(encoded,2)
    else:
        op=tuple(palette.index(x) for x in command[1:])
        path=clone_call(encoded,2,[op])
        if path is None:
            return None
    return tuple(tuple(sum(1<<palette[j] for j in elements(frame[order.index(i)])) for i in (0,1))
                 for frame in path)


def always_split(start):
    queue=[start]
    for rows in queue:
        for command,(order,palette) in product(COMMANDS,PRESENTATIONS):
            path=trace(rows,command,order,palette)
            if path is not None:
                assert BOTH not in path
                if path[-1] not in queue:
                    queue.append(path[-1])
    assert set(queue)=={(1,2),(2,1)}
    return len(queue)


def pair_search(left,right,ignore_declines):
    root=(left,right)
    queue=deque([root])
    first={root:[]}
    while queue:
        a,b=queue.popleft()
        if a==b:
            return dict(common=list(a),commands=first[a,b])
        for c in COMMANDS:
            f=trace(a,c)
            g=trace(b,c)
            if not ignore_declines and (f is None or g is None):
                continue
            end=(a if f is None else f[-1],b if g is None else g[-1])
            if end not in first:
                first[end]=first[a,b]+[c]
                queue.append(end)
    return dict(common=None,accessible_pairs=len(first))


def contract_controls():
    nshape=((),())
    positive=(2,2)
    split=(1,2)
    def check(frames,expected_goal):
        start=raw_frame(frames[0],2)
        q=verifier.profile_check(nshape,2,start)
        goal=verifier.model(nshape,q,2)[2]
        assert goal==raw_frame(expected_goal,2)
        return verifier.path_check(nshape,2,q,[raw_frame(s,2) for s in frames],start,goal)
    # Same input and exact canonical output. A path may pass the verifier without the joint pulse.
    alternate_positive=[positive,(3,2),(1,2),(1,3),(1,1)]
    peak=check(alternate_positive,(1,1))
    assert BOTH not in alternate_positive
    # The split input is canonical in this presentation. A permitted detour contains the pulse.
    alternate_split=[split,(3,2),BOTH,(3,2),split]
    check(alternate_split,split)
    canonical=(1,1)
    check([canonical],canonical)
    assert BOTH in normalization(canonical,2)
    try:
        check([positive],(1,1))
    except verifier.InterfaceNotPreserved as error:
        assert 'endpoint' in str(error)
    else:
        raise AssertionError('incorrect stationary endpoint accepted')
    # The original same-target factor and zero-command M4 both succeed without writes.
    rows=(frozenset({0,1}),frozenset({1}),frozenset({1}))
    views=columns(rows)
    rec=atom.factor((-1,0,0),views,views)
    assert rec['steps']==[] and atom_verifier.verify_factor(rec)
    assert clone_call(positive,2,[])==[positive]
    return dict(accepted_positive_without_joint_pulse=alternate_positive,
                accepted_split_with_joint_pulse=alternate_split,
                wrong_stationary_positive_endpoint_rejected=True,
                stationary_canonical_normalization_certificate=True,positive_alternate_peak=peak,
                verified_zero_write_interfaces=['v16.26 same-target factor','v16.54 empty M4 sequence'])


def receipt_control():
    # Both orders merge the same physical tables. Which site emits the decisive receipt changes.
    full=(3,3)
    orders=[]
    for commands in permutations((('loss',0,1),('loss',1,0))):
        leaves=full
        events=[]
        for command in commands:
            _,i,x=command
            rows=(frozenset({0,1}),)+tuple(frozenset(elements(r)) for r in leaves)
            receipt=accepted_losses(rows,(-1,0,0))[i+1,x]
            events.append(dict(site=('S','W')[i],parent=receipt['parent'],trigger=receipt['trigger']))
            leaves=trace(leaves,command)[-1]
        assert leaves==(1,2) and [e['trigger'] for e in events]==[False,True]
        orders.append(events)
    # Rank-raising and rank-lowering successful M4 receipts outside the exact-clone inventory.
    controls=[]
    for s,op in [((1,2,5),(2,1)),((1,2),(0,2))]:
        path,delta=clone_call(s,3,[op],with_delta=True)
        end=path[-1]
        r=min(len(s),3)
        assert (rank(end,3)-delta-1)%r+1==rank(s,3)
        controls.append(dict(start=s,command=op,end=end,ranks=[rank(s,3),rank(end,3)],
                             clone_receipt_delta=delta,atomic_triggers=0))
    assert [c['clone_receipt_delta'] for c in controls]==[1,-1]
    return dict(merger_loss_receipts_by_order=orders,nonexact_clone_receipts=controls)


def experiment():
    positive=(2,2)
    split=(1,2)
    checks=[]
    common_local=[]
    for order,palette in PRESENTATIONS:
        paths=[]
        for rows in (positive,split):
            paths.append({c:p for c in COMMANDS if (p:=trace(rows,c,order,palette)) is not None})
        a,b=paths
        assert set(a)=={('normalize',),('clone',1,0)}
        assert set(b)=={('normalize',),('clone',0,1),('clone',1,0)}
        assert all(BOTH in p for p in a.values()) and all(BOTH not in p for p in b.values())
        def words(branch):
            return {tuple(v for v,_ in groupby(f[1] for f in p)) for p in branch.values()}
        common_local.extend(sorted(words(a)&words(b)))
        checks.append(dict(site_order=order,palette_order=palette,
                           positive_W_endings=sorted({p[-1][1] for p in a.values()}),
                           split_W_endings=sorted({p[-1][1] for p in b.values()})))
    assert common_local
    assert checks[0]['positive_W_endings']==[1,3] and checks[0]['split_W_endings']==[2]
    assert always_split(split)==2
    off=pair_search(positive,split,False)
    on=pair_search(positive,split,True)
    assert off['common'] is None and len(on['commands'])==3
    word=[('clone',1,0),('loss',0,1),('loss',1,0)]
    runs=[]
    for initial in (positive,split):
        state=initial
        path=[state]
        status=[]
        for c in word:
            p=trace(state,c)
            if p is not None:
                state=p[-1]
            status.append(p is not None)
            path.append(state)
        runs.append(dict(states=path,accepted=status))
    assert runs[0]['states'][-1]==runs[1]['states'][-1]==split
    return dict(physical_order='S then W; masks 1={0}, 2={1}, 3={0,1}',presentations=checks,
                shared_compressed_W_histories_in_same_presentation=sorted(set(common_local)),
                common_admitted_requests=off,declines_ignored_shortest=on,
                explicit_blind_word=word,matched_replays=runs,contract_controls=contract_controls(),
                receipt_controls=receipt_control())


if __name__=='__main__':
    print(json.dumps(experiment(),indent=2,sort_keys=True))
