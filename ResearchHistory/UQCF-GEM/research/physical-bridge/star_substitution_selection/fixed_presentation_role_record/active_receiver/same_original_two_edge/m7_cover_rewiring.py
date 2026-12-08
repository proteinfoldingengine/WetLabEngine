"""Original M7 rank-clipping: remote matched graph and mandatory bridging guard."""
from pathlib import Path
from itertools import combinations
import json, subprocess,sys
d=Path(sys.argv[1]).resolve()
expected={'model.py':'a4a6407990c36084ab3b6e8e7da9022a4f9d63a8',
          'mechanisms.py':'ab3541cba29d5e1ebd4fe6c56128daf020c1a81f',
          'verifier.py':'e19999dfd46cd134d8191a59da7b8bf2cdb74b43'}
for n,oid in expected.items():
    assert subprocess.check_output(['git','hash-object',str(d/n)],text=True).strip()==oid
sys.path.insert(0,str(d))
from mechanisms import splitting
from verifier import item,verify_record
from model import tau,state

def edges(V):
    return [(i,j,sorted(set(V[i])&set(V[j]))) for i,j in combinations(range(len(V)),2)
            if set(V[i])&set(V[j])]
def weighted(V):
    return [[len(set(u)&set(v)) for u in V] for v in V]
def e(V):
    return sum(map(len,V))-len(set().union(*map(set,V)))

reports=[]
for s in range(5):
    q=3+s;k=8+s;pair=[]
    for a in (0,1):
        extra=[[z] for z in range(8,8+s)]
        V=[[2,3],[2,4],[0,6],[[0,5],[5,6]][a]]+extra
        c=item('M7','split_path',k,[2]*4+[1]*s,q,V,{})
        r=splitting(c);P=r['path'];L=r['facts']['left_path']
        assert not (errors:=verify_record(c,r)),errors
        assert P[:3]==L[:3] and r['tau'][:3]==[q-1,q-1,q]
        assert e(P[0])==2 and e(P[2])==1
        assert r['facts']['left_splits'][0]['choice']==([0,2,1] if a==0 else [2,0,1])
        assert edges(V)==[(0,1,[2]),(2,3,[[0],[6]][a])]
        assert all(e(v)>=len(v)-q for v in P)
        assert r['facts']['layers'][0]['peak']==q+1
        assert not edges(L[4]) and tau(state(L[4]))==q+1
        f=next(i for i,v in enumerate(P) if not set(v[0])&set(v[1]) and not set(v[2])&set(v[3]))
        U=P[f];cross=edges(U)
        assert (f,cross)==((9,[(1,2,[0])]) if a==0 else (5,[(0,2,[0])]))
        assert r['tau'][f]==q and e(U)==1
        j=cross[0][0];without=[list(v) for v in U];without[j].remove(0)
        assert not edges(without) and tau(state(without))==q+1
        pair.append(dict(initial=V,first_receiver_changes=P[0][0]!=P[2][0],
                         first_split=r['facts']['left_splits'][0],bridge_frame=f,
                         bridge=cross[0],state_at_bridge=U,cover_if_bridge_membership_removed=q+1))
    A,B=pair
    assert A['initial'][:3]==B['initial'][:3]
    assert weighted(A['initial'])==weighted(B['initial'])
    assert set().union(*map(set,A['initial']))==set().union(*map(set,B['initial']))
    assert not A['first_receiver_changes'] and B['first_receiver_changes']
    reports.append(dict(spectators=s,fixed_weighted_overlap=True,arms=pair))
print(json.dumps(reports,sort_keys=True))
