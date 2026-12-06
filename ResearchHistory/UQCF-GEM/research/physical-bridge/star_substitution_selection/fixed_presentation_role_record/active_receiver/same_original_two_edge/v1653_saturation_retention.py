"""Check all root-boundary returns in stock lifts and an exact-rank custody control."""
from collections import Counter
import json
from itertools import product

from v1653_live_frame import TREE, PROFILE, R, FIRST, initial_state, origin_states
from v1653_stock_arrival_pair import binary, leaf, producer, verifier, edit_stream


def control():
    initial = initial_state(4, False)
    stock = producer.normalize(initial, TREE, 4, PROFILE)
    assert stock[1] == stock[3]
    children = producer.layout(TREE)[0]
    full_mask = sum(1 << node for node in children)
    results = []
    finals = {}
    for saturate, transfer in product((False,True),repeat=2):
        path = stock[:2]
        def edit(v,j,gain):
            row = path[-1].copy()
            bit = 1 << v
            assert bool(row[j] & bit) != gain
            row[j] ^= bit
            path.append(row)
        if saturate:
            edit(R,2,True)
            edit(R,2,False)
        # Both arms open and close the same empty leaf slot.
        edit(FIRST,1,True)
        if transfer:
            edit(FIRST,0,False)
            edit(FIRST,0,True)
        edit(FIRST,1,False)
        assert path[-1] == stock[1]
        assert any(all(mask & full_mask == full_mask for mask in state) for state in path) == saturate
        tags = origin_states(TREE,path)
        diff = [(j,v) for j,row in enumerate(tags[1]) for v,value in enumerate(row)
                if value != tags[-1][j][v]]
        assert diff == ([(0,R),(0,FIRST)] if transfer else [])
        finals[saturate,transfer]=tags[-1]
        # The suffix starts after the two cancelling stock edits; saturation is tested at the return.
        complete = path + stock[4:]
        end=verifier.model(TREE,PROFILE,4)[2]
        assert verifier.path_check(TREE,4,PROFILE,complete,initial,end)==0
        results.append(dict(saturation_by_return=saturate,positive_leaf_transfer=transfer,
                            receiver_role_zero_mask=tags[-1][0][R],leaf_role_zero_mask=tags[-1][0][FIRST],
                            complete_edits=len(complete)-1))
    for transfer in (False,True):
        assert finals[False,transfer]==finals[True,transfer]
    assert finals[False,False]!=finals[False,True]
    return results


def silent_neighbor():
    tree=(binary,binary,leaf,leaf)
    profile=[1,2,2]
    receiver_sites={4,5,6}
    by_site=[7,3,2,1,7,1,2,7,7]
    state=[sum(((m>>j)&1)<<v for v,m in enumerate(by_site)) for j in range(3)]
    path=producer.normalize(state,tree,3,profile)
    end=verifier.model(tree,profile,3)[2]
    assert verifier.path_check(tree,3,profile,path,state,end)==1
    edits=edit_stream(path)
    masks=origin_states(tree,path)
    assert path[4]==path[6] and masks[4]==masks[6]
    assert edits[4:7]==[(1,2,True),(1,2,False),(4,2,False)]
    assert all(v not in receiver_sites for v,j,a in edits[:6])
    root_mask=sum(1<<u for u in producer.layout(tree)[0])
    assert [i for i,p in enumerate(path) if all(m&root_mask==root_mask for m in p)]==[5]
    assert all(verifier.profile_check(tree,3,p)==profile for p in path[4:7])
    return dict(equal_offsets=[4,6], full_offset=5, joint_membership=path[4],
                next_edits=[edits[4],edits[6]], receiver_edits_before_either_visit=0,
                complete_edits=len(edits))


def test_boundaries(path,tree,k):
    children=producer.layout(tree)[0]
    edits=edit_stream(path)
    boundaries=[0]+[i for i,e in enumerate(edits,1) if e[0] in children]
    tags=origin_states(tree,path)
    domain={(u,j) for u in children for j in range(k)}
    def missing(pos):
        return tuple(sorted((u,j) for u,j in domain if not path[pos][j]>>u&1))
    missing_entry=missing(0)
    excess=missing(boundaries[-1])
    # All tested lifts have canonical, compact initial subtrees and default order.
    # Ascending physical child indices therefore give the archived scan order.
    candidates=[(len(missing_entry)-n,len(missing_entry)+n) for n in range(1,min(len(missing_entry),len(excess))+1)
                if missing_entry[-n:]==excess[:n]]
    assert len(candidates)<=1
    seen={}
    found=[]
    for ordinal,pos in enumerate(boundaries):
        key=missing(pos)
        if key in seen:
            earlier=seen[key]
            prev=boundaries[earlier]
            assert path[prev]==path[pos] and tags[prev]==tags[pos]
            assert all(v in children for v,j,g in edits[prev:pos])
            assert all(tags[n][j][v]==0 for n,(v,j,g) in enumerate(edits[prev:pos],prev) if not g)
            assert any(not missing(n) for n in boundaries[earlier:ordinal+1])
            found.append((earlier,ordinal))
        seen[key]=ordinal
    assert found==candidates
    # Scan every primitive frame of the outer lift, including partial clearances.
    pre_full={}
    crossed=[]
    saturated=False
    for i in range(boundaries[-1]+1):
        state=tuple(path[i])
        saturated |= not missing(i)
        if not saturated:
            pre_full[state]=i
        elif state in pre_full:
            crossed.append((pre_full[state],i))
            assert tags[pre_full[state]]==tags[i]
    assert crossed==[(boundaries[a],boundaries[b]) for a,b in candidates]
    return len(found),found[0][1]-found[0][0] if found else 0


def canonical_returns():
    rows=[]
    for rank in (1,2):
        for k in (4,8,16):
            tree=(binary,leaf,leaf,leaf)
            profile=[rank,2]
            initial=verifier.model(tree,profile,k)[2]
            path=producer.normalize(initial,tree,k,profile)
            verifier.path_check(tree,k,profile,path,initial,initial)
            n,length=test_boundaries(path,tree,k)
            assert n==1 and length==len(path)-1
            rows.append(dict(rank=rank,k=k,closed_excursion_edits=length))
    return rows


def census():
    counts=Counter()
    # One four-child root, no nested four-child lift. Every frame is from an untouched stock call.
    for tree in ((binary,leaf,leaf,leaf),(leaf,binary,leaf,leaf)):
        children=producer.layout(tree)[0]
        receiver=next(u for u in children if producer.layout(tree)[u])
        tips=producer.layout(tree)[receiver]
        peers=[u for u in children if u!=receiver]
        for exterior in product(range(1,16),repeat=3):
            masks={0:15,receiver:9,tips[0]:1,tips[1]:8,**dict(zip(peers,exterior))}
            initial=[sum(1<<v for v,m in masks.items() if m>>j&1) for j in range(4)]
            profile=verifier.profile_check(tree,4,initial)
            if profile[0] not in (1,2):
                continue
            family='rank_'+str(profile[0])
            path=producer.normalize(initial,tree,4,profile)
            verifier.path_check(tree,4,profile,path,initial,verifier.model(tree,profile,4)[2])
            returns,_=test_boundaries(path,tree,4)
            counts[family+'_paths']+=1
            counts[family+'_repeated_boundary_pairs']+=returns
            counts[family+'_paths_with_return']+=bool(returns)
    return dict(sorted(counts.items()))


if __name__=='__main__':
    print(json.dumps(dict(stock=census(),canonical=canonical_returns(),silent_neighbor=silent_neighbor(),prepared_controls=control()),indent=2))
