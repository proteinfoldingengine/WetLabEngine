"""Complete rank-three exterior census for the fixed seven-site receiver in the report."""
import json
from collections import Counter, defaultdict
from itertools import combinations, product

from v1653_live_frame import origin_states
from v1653_stock_arrival_pair import binary, leaf, producer, verifier, edit_stream

TREE = (leaf,binary,leaf,leaf)
PROFILE = [3,2]
R = 2
SITES = {2,3,4}
COLLISION = (79,117,97,101)
GAIN, LOSS = (R,2,True), (R,3,False)
BIT_EVENT = (R,2,False)


def rank(supports):
    return next(size for size in range(1,5) for subset in combinations(range(4),size)
                if all(any(mask >> j & 1 for j in subset) for mask in supports))


def initial_state(exterior):
    a,b,c = exterior
    by_site = (15,a,3,1,2,b,c)
    return [sum(((m>>j)&1)<<v for v,m in enumerate(by_site)) for j in range(4)]


def main():
    by_state=defaultdict(set)
    interior=defaultdict(set)
    with_bit=defaultdict(set)
    local_with_bit=defaultdict(set)
    first_action=Counter()
    visited=Counter()
    admissions=frames=interior_frames=0
    end = verifier.model(TREE,PROFILE,4)[2]
    for ext in product(range(1,16),repeat=3):
        h = initial_state(ext)
        expected = rank([ext[0],3,*ext[1:]])
        assert verifier.profile_check(TREE,4,h)==[expected,2]
        if expected!=3:
            continue
        admissions+=1
        path=producer.normalize(h,TREE,4,PROFILE)
        assert verifier.path_check(TREE,4,PROFILE,path,h,end)<=1
        edits=edit_stream(path)
        hits=[]
        has_lost_2=False
        next_local=None
        local_future=[None]*len(path)
        for i in reversed(range(len(edits))):
            if edits[i][0] in SITES:
                next_local=edits[i]
            local_future[i]=next_local
        for i,raw in enumerate(path):
            state=tuple(raw)
            action=edits[i] if i<len(edits) else None
            frames+=1
            by_state[state].add(action)
            with_bit[state,has_lost_2].add(action)
            local_with_bit[state,has_lost_2].add(local_future[i])
            if 0<i<len(edits):
                interior_frames+=1
                interior[state].add(action)
            if state==COLLISION:
                hits.append(i)
                assert action == (LOSS if has_lost_2 else GAIN)
            has_lost_2 |= action==BIT_EVENT
        assert len(hits) in (1,2)
        first=edits[hits[0]]
        assert (first==GAIN)==(bool(ext[0]&4) and not bool(ext[0]&8))
        first_action[first]+=1
        visited[len(hits)]+=1
        if len(hits)==2:
            i,j=hits
            assert j==i+2 and edits[i:j]==[GAIN,BIT_EVENT]
            tagged=origin_states(TREE,path[:j+1])
            assert tagged[i]==tagged[j]
            assert verifier.path_check(TREE,4,PROFILE,path[:i+1]+path[j+1:],h,end)<=1
    assert (admissions,frames,interior_frames)==(138,2434,2158)
    assert (len(by_state),len(interior))==(554,417)
    ambiguous={s for s,actions in by_state.items() if len(actions)>1}
    assert ambiguous=={COLLISION,(15,53,65,1),(15,53,65,65)}
    assert {s for s,actions in interior.items() if len(actions)>1}=={COLLISION}
    assert all(len(s)==1 for s in with_bit.values()) and all(len(s)==1 for s in local_with_bit.values())
    assert first_action=={GAIN:51,LOSS:87} and visited=={1:87,2:51}
    print(json.dumps(dict(exterior_assignments=15**3, admitted=admissions, frames=frames,
           distinct_tables=len(by_state), interior_frames=interior_frames,distinct_interior_tables=len(interior),
           ambiguous_interior_table=COLLISION, ambiguous_tables_including_start_and_stop=sorted(ambiguous),
           first_visit_next_actions={'gain_role_2':first_action[GAIN],'lose_role_3':first_action[LOSS]},
           runs_with_original_preserving_return=visited[2], ambiguous_table_and_bit_pairs=0),indent=2))


if __name__=='__main__':
    main()
