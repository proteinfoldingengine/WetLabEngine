"""Stock v16.53 source-bit to receiver re-entry, including the sibling gauge."""
import hashlib,json,sys
from itertools import combinations
from pathlib import Path
root=next(x for x in Path(__file__).resolve().parents if (x/"ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary").is_dir())
arch=root/"ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary"
for n,h in dict(producer="0501a1b32c0a660646ff95ecbb8a37a8f2e04b80",cover="7680cbacb22eac984f5377ad0b679e95b4632785",feasibility="9e995e21c9a477034a2fd4be615e28a2551b0bf9",verifier="54e23706c170d0bb82c1b78161290145b6b99af7",coverage="e90576a0285357f62ca2f9d9cac872b2a226e823").items():
    b=(arch/(n+".py")).read_bytes()
    assert hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==h
sys.path.insert(0,str(arch))
import producer as p,verifier as v,cover
T=((),((),()),((),()),()); Q=[3,2,2];N=p.layout(T); P=set(range(4))
U=[15,117,161,257];W=[15,181,97,257]
def holds(S,z):return {i for i,b in enumerate(S) if b&(1<<z)}
def init(C):
    s=[1]*4
    for i,B in zip(N[0],C):
        hold=sorted(P-set(B))
        for x in hold:s[x]|=1<<i
        for j,x in zip(N[i],hold):s[x]|=1<<j
    return s
def run_one(source):
    C=[{0,2,3},set(source),{1,2},{0,1,3}]
    S=init(C); child=[]; comp=[]; clears=[]
    def spy(f,event,arg):
        outer=f.f_back
        if f.f_code is p.normalize.__code__ and outer is not None and outer.f_code.co_name=="child_call" and outer.f_back.f_code is p.normalize_four.__code__:
            d=outer.f_locals
            if event=="call":child.append(dict(site=d["c"],raw=f.f_locals["state"][:],whole=d["current"][:],labels=d["labels"][:]))
            if event=="return":child[-1]["steps"]=arg
        if f.f_code is cover.reconfigure.__code__ and event=="return":
            comp.extend([sorted(z) for z in a] for a in arg)
        if f.f_code is p.clear_role.__code__ and event=="call":
            d=f.f_locals
            if d["child"]==5:clears.append([d["x"],d["y"],d["state"][:]])
        return spy
    sys.settrace(spy)
    try:path=p.normalize(S,T,4,Q)
    finally:sys.settrace(None)
    assert path==p.normalize(S,T,4,Q)
    assert v.path_check(T,4,Q,path,S,U)==1
    assert [holds(S,j) for j in (5,6,7)]==[{0,3},{0},{3}]
    assert [q["site"] for q in child]==[1,2,5,8]*2
    assert child[2]["raw"]==[3,5] and len(child[2]["steps"])==1
    focus=child[6];assert focus["labels"]==[1,2]
    b=1 in source
    seq=[]
    for z in comp:
        if not seq or seq[-1]!=z[2]:seq.append(z[2])
    assert seq==([[1,2],[2],[],[0],[0,3]] if b else [[1,2],[1],[0,1],[0],[0,3]])
    assert [a[:2] for a in clears]==([[0,1],[3,2]] if b else [[0,2],[3,1]])
    assert focus["whole"]==(U if b else W)
    assert focus["raw"]==([3,5] if b else [5,3])
    assert focus["steps"]==([[3,5]] if b else [[5,3],[7,3],[7,1],[7,5],[3,5]])
    # Verify actual global replay, including mapping the original recursive output
    # and keeping the rest of the program state unchanged.
    mask=224; sub=[5,6,7]; projected=[]
    for step in focus["steps"]:
        s=[a&~mask for self0,a in enumerate(focus["whole"])]
        for x,z in zip(focus["labels"],step):
            s[x]|=sum(1<<v for i,v in enumerate(sub) if z&(1<<i))
        projected.append(s)
    assert projected[0]==focus["whole"] and projected[-1]==U
    n=path.index(projected[0])
    assert path[n:n+len(projected)]==projected
    return dict(source=source,start=S,prior=child[2],focus=focus,actual_writes=projected[1:],comp_receiver=seq,clear=clears,endpoint=path[-1])
def run():
    out=[run_one(a) for a in combinations(range(4),2)]
    aa=next(x for x in out if x["source"]==(1,2));bb=next(x for x in out if x["source"]==(0,2))
    assert aa["start"]==[109,3,257,181] and bb["start"]==[97,15,257,181]
    assert all((a^b)&~28==0 for a,b in zip(aa["start"],bb["start"]))
    assert [len(o["actual_writes"]) for o in out]==[0,4,4,0,0,4]
    def swap(a):return (a&~192)|((a&64)<<1)|((a&128)>>1)
    assert list(map(swap,U))==W
    assert sum((a^b).bit_count() for a,b in zip(U,W))==4
    return out
if __name__=="__main__":print(json.dumps(run(),sort_keys=True))
