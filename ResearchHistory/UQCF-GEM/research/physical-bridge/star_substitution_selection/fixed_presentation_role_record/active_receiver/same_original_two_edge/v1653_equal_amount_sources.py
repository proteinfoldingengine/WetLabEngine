"""Substitute equal numbers of originals at different birth depths in untouched stock calls."""
from itertools import combinations
from math import comb
import json

from v1653_live_frame import binary, leaf, producer, verifier, edit_stream, origin_states


def fixture(n, selection):
    narrow=leaf
    for _ in range(n):
        narrow=(leaf,narrow)
    inner=((binary,narrow),leaf,leaf,leaf)
    tree=(inner,leaf,leaf,leaf)
    children=producer.layout(tree)
    parent=children[0][0]
    receiver=children[parent][0]
    wide, donor=children[receiver]
    left,right=children[wide]
    # Initial role sets as bit masks indexed by physical site.
    holdings={0:15,parent:13,receiver:5,wide:5,left:1,right:4}
    for v in children[parent][1:]+children[0][1:]:
        holdings[v]=1
    src=[]; internal=[]
    u=donor
    for i in range(n):
        internal.append(u)
        holdings[u]=5
        tip,u=children[u]
        src.append(tip)
        holdings[tip]=5 if i in selection else 1
    holdings[u]=1
    initial=[sum(1<<v for v,m in holdings.items() if m>>j&1) for j in range(4)]
    profile=[2 if v==wide else 1 for v,row in enumerate(children) if row]
    return tree,profile,initial,(parent,receiver,donor),internal,src


def audit(n):
    m=n//2
    seen=set(); reference=None; refs=None
    membership_join=grade_join=0
    for selected in combinations(range(n),m):
        tree,profile,initial,(parent,r,d),internal,sources=fixture(n,selected)
        expected=sum(1<<v for v in internal)+sum(1<<sources[i] for i in selected)
        path=producer.normalize(initial,tree,4,profile)
        end=verifier.model(tree,profile,4)[2]
        assert verifier.path_check(tree,4,profile,path,initial,end)==0
        moves=edit_stream(path)
        tags=origin_states(tree,path)
        pre,repeat=[i for i,e in enumerate(moves) if e==(d,2,False)]
        onward,=[i for i,e in enumerate(moves) if e==(r,2,False)]
        assert pre+1==3*n+2-m and pre<repeat<onward
        assert moves[onward+1]==(parent,2,False)
        assert path[pre]==path[repeat]
        assert tags[pre][2][d]==expected and tags[pre][2][r]==1<<r
        assert tags[pre+1][2][r]==tags[repeat][2][r]==expected|(1<<r)
        assert tags[repeat][2][d]==0
        # Basis check directly from the initial support and first-loss nesting.
        children=producer.layout(tree)
        def subtree(u):
            return [u]+[v for c in children[u] for v in subtree(c)]
        for offset,u in ((pre,d),(onward,r),(onward+1,parent)):
            basis=sum(1<<v for v in subtree(u) if initial[2]>>v&1)
            assert tags[offset][2][u]==basis
            assert not any(e==(u,2,False) for e in moves[:offset])
        amounts=tuple(tags[i][2][u].bit_count() for i,u in ((pre,d),(onward,r),(onward+1,parent)))
        assert amounts==(n+m,n+m+3,n+m+4)
        selected_origins=sum(1<<sources[i] for i in selected)
        # Removing just the variable origins must recover the same full custody at
        # every matched frame. All variable origins must share exactly one owner.
        owners=[d]+[r]*(onward-pre)+[parent]+[0]*(len(path)-onward-2)
        assert len(owners)==len(path)-pre
        canonical=[]
        for state,owner in zip(tags[pre:],owners):
            assert state[2][owner]&selected_origins==selected_origins
            canonical.append(tuple(tuple((z & ~selected_origins) if j==2 and v==owner else z
                                         for v,z in enumerate(row)) for j,row in enumerate(state)))
        grades=[tuple(tuple(z.bit_count() if z>=0 else -1 for z in row) for row in state) for state in tags]
        own_grades=[tuple(row[r] for row in state) for state in grades]
        if reference is None:
            reference_path,reference_grades,reference_own=path,grades,own_grades
        assert len(path)==len(reference_path) and own_grades==reference_own
        membership_join=max([membership_join]+[i+1 for i,(x,y) in enumerate(zip(path,reference_path)) if x!=y])
        grade_join=max([grade_join]+[i+1 for i,(x,y) in enumerate(zip(grades,reference_grades)) if x!=y])
        receiver_word=[e for e in moves if e[0]==r]
        signature=(path[pre:],canonical,receiver_word,pre,repeat,onward)
        if reference is None:
            reference=signature
            refs=dict(first_release_edit=pre+1,return_offset=repeat,receiver_release_edit=onward+1,
                      parent_release_edit=onward+2,common_frames=len(path)-pre,
                      complete_edits=len(moves),transfer_sizes=list(amounts))
        else:
            assert signature==reference
        assert expected not in seen
        seen.add(expected)
    assert len(seen)==comb(n,m)
    return dict(eligible_depths=n,selected=m,distinct_origin_packets=len(seen), common_membership_suffix_from=membership_join,
                common_all_site_grade_suffix_from=grade_join,**refs)


if __name__=='__main__':
    print(json.dumps([audit(n) for n in range(2,9)],indent=2))
