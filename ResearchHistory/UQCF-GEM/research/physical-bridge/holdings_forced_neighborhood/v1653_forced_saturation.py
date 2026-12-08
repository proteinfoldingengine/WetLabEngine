"""Replay the exact stock construction; certificate for the two stated preparations."""
from collections import Counter
from itertools import permutations
import json,sys
from v1653_anchor_overlap import T,Q,N,R,W,P,init,holds,p,v,cover

C=[({0,3},{1,3},{2,3},{0,1,2}),({0,2,3},{1,3},{2,3},{0,1,2})]
A,B=map(init,C)
assert A==[493,675,23,1025] and B==[493,675,21,1025]
assert [a^b for a,b in zip(A,B)]==[0,0,2,0]
CAP=[3,2,2,3]
assert CAP==[4-W[c] for c in N[0]]
V=5

def stock(s,order):
    calls=[]
    def hook(f,e,_):
        if e=="call" and f.f_code==p.clear_role.__code__ and f.f_locals["child"]==V:
            d=f.f_locals; x=d["x"]; y=d["y"]
            calls.append([x,y,[j for j in p.vertices(N,V)[1:] if d["state"][x]>>j&1]])
        return hook
    sys.settrace(hook)
    try:
        path=p.normalize(s,T,4,Q,order)
    finally:
        sys.settrace(None)
    assert path==p.normalize(s,T,4,Q,order)
    assert v.path_check(T,4,Q,path,s,p.canonical(T,4,Q,order))==1
    peak=max(len(holds(row,V)) for row in path)
    return calls,path,peak

def ownership(order,C0):
    goal_roots=p.palettes(list(order),[W[i] for i in N[0]],3)
    target=[P-set(s) for s in goal_roots]
    a,b,c,d=order
    assert target==[{b,c,d},{c,d},{a,d},{a,b,c}]
    owner={j:next(i for i,S in enumerate(C0) if j in S) for j in P}
    goals={j:next(i for i,S in enumerate(target) if j in S) for j in P}
    return owner,goals,target

def run():
    summary=Counter(); runs=[]
    for order in permutations(range(4)):
        sa,sb=stock(A,order),stock(B,order)
        assert sa[-1]==3 and sb[-1]==4
        assert sa[1][-1]==sb[1][-1]
        assert p.coordinate(A,N[0])==p.coordinate(B,N[0])==3
        oA,g,t=ownership(order,C[0]); oB,_,_=ownership(order,C[1])
        assert [oA[j] for j in range(4)]==[0,1,2,0]
        assert [oB[j] for j in range(4)]==[0,1,0,0]
        a=order[0]
        assert g[a]==2 and all(g[x]==0 for x in P-{a})
        ca,cb=[cover.reconfigure(c,t,CAP,order) for c in C]
        dedupA=[set(i for i in P if oA[i]==j) for j in range(4)]
        dedupB=[set(i for i in P if oB[i]==j) for j in range(4)]
        assert ca[sum(map(len,C[0]))-4]==dedupA
        assert cb[sum(map(len,C[1]))-4]==dedupB
        assert all(f[2] for f in ca)
        assert any(not f[2] for f in cb)
        if a!=2:
            i=sum(map(len,C[0]))-4
            assert ca[i+1][2]=={a,2}
        sig=(len(sa[0]),len(sb[0]));summary[str(sig)]+=1
        if order==(0,1,2,3):
            assert sa[0]==[[0,3,[6,7,8]],[3,2,[6,7,8]]]
            assert sb[0]==[[0,2,[6,7,8]]]
        runs.append(dict(priority=order,peaks=[3,4],clearances=[sa[0],sb[0]],terminal=sa[1][-1]))
    assert dict(summary)=={"(1, 1)":12,"(2, 1)":4,"(2, 2)":4,"(0, 0)":4}
    return dict(preparations=[A,B],clearance_counts=dict(summary),replays=runs)
if __name__=="__main__": print(json.dumps(run(),sort_keys=True))
