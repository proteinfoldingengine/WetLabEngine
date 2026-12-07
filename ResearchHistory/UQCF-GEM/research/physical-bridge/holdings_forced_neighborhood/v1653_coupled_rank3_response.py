"""Unmodified v16.53 normalize_four produces and consumes a source-conditioned cut."""
from collections import Counter
from itertools import permutations
from pathlib import Path
import sys,json
root=next(x for x in Path(__file__).resolve().parents if (x/"demos").is_dir())
sys.path.insert(0,str(root/"demos"/"v16.53-four-child-boundary"))
import producer as p
import verifier as v

T=(((),()),((),()),((),()),())
Q=[3,2,2,2];K=5;I=tuple(range(K))
NODES,_,_=p.data(T,Q)
C=NODES[0];S=C[0];R=C[2]
WD,_,END=v.model(T,Q,K)
def support(a,i):return [j for j,m in enumerate(a) if m>>i&1]
def roots(a):return [support(a,c) for c in C]
def leaves(a):return [support(a,j) for j in NODES[R]]
def make(z):
    st=[1]*K
    for c,row in zip(C,[z,6,17,8]):
        for j in range(K):
            if row>>j&1:st[j]|=1<<c
    for c,ls in zip(C[:3],[(0,3),(1,2),(0,4)]):
        for d,j in zip(NODES[c],ls):st[j]|=1<<d
    return st

def run(z,order):
    before=make(z);trace=[]
    path=p.normalize(before,T,K,Q,order,trace)
    # Historical verifier's independently reconstructed canonical state in this palette.
    assert v.path_check(T,K,Q,[[a[x] for x in order] for a in path],
                        [before[x] for x in order],END)==1
    root=[i for i,e in enumerate(trace) if e['kind']=='four_root_cover']
    assert root==[4]
    calls=[e['child'] for e in trace if e['kind']=='recursive_call' and e['parent_exact']]
    assert calls==C+C
    repairs=[(e['x'],e['y']) for e in trace if e['kind']=='fixed_root_clearance' and e['child']==R]
    full_cuts=[]
    for i,(a,b) in enumerate(zip(path,path[1:])):
        rem=set(support(a,R))-set(support(b,R))
        if rem:full_cuts.append((i,sorted(rem),roots(a),leaves(a)))
    return dict(trace=trace,path=path,repairs=repairs,full_cuts=full_cuts)

def run_all():
    assert WD==4 and END==[55,395,721,1025,1]
    assert C==[1,4,7,10] and NODES[R]==[8,9]
    diff=[(j,x,y) for j,(x,y) in enumerate(zip(make(9),make(11))) if x!=y]
    assert diff==[(1,49,51)] and 49^51==1<<S
    A,B=[run(z,I) for z in (9,11)]
    assert A['repairs']==[(0,1),(4,2)] and B['repairs']==[(0,2),(4,1)]
    details=[]
    for case,z,y in [(A,9,1),(B,11,2)]:
        step,rem,rt,_=case['full_cuts'][0];path=case['path']
        assert rem==[0]
        first=step-2
        assert leaves(path[first])==[[0],[4]]
        assert leaves(path[first+1])==[[0,y],[4]]
        assert leaves(path[first+2])==[[y],[4]]
        assert roots(path[first])==roots(path[first+1])==roots(path[first+2])==rt
        assert leaves(path[step+1])==[[y],[4]]
        assert roots(path[step+1])[2]==[x for x in rt[2] if x!=0]
        assert all(leaves(a)==[[0],[4]] for a in path[:first+1])
        try:v.path_check(T,K,Q,path[:first+1]+path[first+2:],path[0],END)
        except v.InterfaceNotPreserved as e:assert str(e)=='nonprimitive move'
        else:raise AssertionError('accepted missing primitive receiver write')
        assert rt==([[0,3],[1,2,4],[0,1,2,3,4],[0,1,2,3,4]] if z==9 else
                    [[0,1,3],[1,2,4],[0,2,3,4],[0,1,2,3,4]])
        # Reconstruct why label 1 reaches row 2 only in the absence arm.
        old=roots(make(z));owner=next(i for i,a in enumerate(old) if 1 not in a)
        assert owner==(0 if z==9 else 2)
        assert (1 in rt[2])==(owner!=2)
        details.append(dict(step=step,roots=rt,owner1=owner,repair=[0,y]))
    rows=[]
    for O in permutations(I):
        u,vv=[run(z,O) for z in (9,11)]
        assert u['path'][-1]==vv['path'][-1]
        rows.append(dict(order=O,without=u['repairs'],with_bit=vv['repairs']))
    ds=[r for r in rows if r['without']!=r['with_bit']]
    assert len(ds)==16
    return dict(example=details,orders=rows,contrasts=len(ds))
if __name__=="__main__":print(json.dumps(run_all(),sort_keys=True))
