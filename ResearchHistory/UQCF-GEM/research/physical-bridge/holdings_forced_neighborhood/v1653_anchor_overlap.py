"""Historical v16.53 source-to-anchor invariant at the actual child re-entry."""
import hashlib,json,sys
from itertools import combinations,product
from pathlib import Path
root=next(x for x in Path(__file__).resolve().parents if (x/"ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary").is_dir())
arch=root/"ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary"
for n,h in dict(producer="0501a1b32c0a660646ff95ecbb8a37a8f2e04b80",cover="7680cbacb22eac984f5377ad0b679e95b4632785",feasibility="9e995e21c9a477034a2fd4be615e28a2551b0bf9",verifier="54e23706c170d0bb82c1b78161290145b6b99af7",coverage="e90576a0285357f62ca2f9d9cac872b2a226e823").items():
    b=(arch/(n+".py")).read_bytes()
    assert hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==h
sys.path.insert(0,str(arch))
import producer as p,verifier as v,cover
T=((),((),()),((),((),())),()); Q=[3,2,1,2]; N,R,W=p.data(T,Q); P=set(range(4))
A=[15,501,673,1025]; B=[15,693,481,1025]
SUB=p.vertices(N,5); MASK=sum(1<<i for i in SUB)
def holds(S,j):return {x for x,z in enumerate(S) if z&(1<<j)}
def tau_pair(S,a,b):
    return next(n for n in (1,2) if any(all(any(x in holds(S,j) for x in z) for j in (a,b)) for z in combinations(P,n)))
def init(C):
    S=[1]*4
    def fill(i,labels):
        for x in labels:S[x]|=1<<i
        if N[i]:
            for j,roles in zip(N[i],p.palettes(sorted(labels),[W[c] for c in N[i]],R[i])):fill(j,roles)
    for j,B0 in zip(N[0],C):fill(j,P-B0)
    return S
def trace(source):
    S=init([{0,2,3},set(source),{1,2},{0,1,3}])
    parts=[]; comp=[]; clears=[]
    def spy(f,e,a):
        past=f.f_back
        if f.f_code is p.normalize.__code__ and past and past.f_code.co_name=="child_call" and past.f_back.f_code is p.normalize_four.__code__:
            d=past.f_locals
            if e=="call":parts.append(dict(site=d["c"],state=d["current"][:],labels=d["labels"][:],raw=f.f_locals["state"][:]))
            if e=="return":parts[-1]["steps"]=a
        if f.f_code is cover.reconfigure.__code__ and e=="return":
            assert past.f_code is p.normalize_four.__code__
            comp.extend([sorted(B0) for B0 in row] for row in a)
        if f.f_code is p.clear_role.__code__ and e=="call":
            d=f.f_locals
            if d["child"]==5:clears.append([d["x"],d["y"]])
        return spy
    sys.settrace(spy)
    try:path=p.normalize(S,T,4,Q)
    finally:sys.settrace(None)
    assert path==p.normalize(S,T,4,Q)
    assert v.path_check(T,4,Q,path,S,A)==1
    assert [parts[i]["site"] for i in (2,6)]==[5,5] and parts[2]["raw"]==[15,21]
    focus=parts[6];b=1 in source
    assert focus["labels"]==[1,2] and focus["state"]==(A if b else B)
    assert focus["raw"]==([15,21] if b else [21,15])
    assert focus["steps"]==([[15,21],[15,23],[15,21]] if b else [[21,15],[23,15],[23,13],[31,13],[31,5],[31,21],[15,21]])
    assert [holds(S,j) for j in SUB]==[{0,3},{0},{0,3},{0},{3}]
    assert clears==([[0,1],[3,2]] if b else [[0,2],[3,1]])
    seq=[]
    for row in comp:
        if not seq or seq[-1]!=row[2]:seq.append(row[2])
    assert seq==([[1,2],[2],[],[0],[0,3]] if b else [[1,2],[1],[0,1],[0],[0,3]])
    rebuilt=[]
    for step in focus["steps"]:
        h=[z&~MASK for z in focus["state"]]
        for x,z in zip(focus["labels"],step):
            h[x]|=sum(1<<j for i,j in enumerate(SUB) if z&(1<<i))
        rebuilt.append(h)
    i=next(i for i in range(len(path)-len(rebuilt)+1) if path[i:i+len(rebuilt)]==rebuilt)
    assert i+len(rebuilt)==len(path) and rebuilt[-1]==A
    SH,EXT=6,2
    overlap=len(holds(focus["state"],SH)&holds(focus["state"],EXT))
    assert overlap==int(b) and tau_pair(focus["state"],SH,EXT)==(1 if b else 2)
    return dict(source=source,start=S,focus=focus,actual=rebuilt,overlap=overlap,pair_rank=tau_pair(focus["state"],SH,EXT),comp=seq)
def run():
    assert N==[[1,2,5,10],[],[3,4],[],[],[6,7],[],[8,9],[],[],[]]
    out=[trace(v0) for v0 in combinations(range(4),2)]
    pair=[next(x for x in out if x["source"]==z) for z in ((1,2),(0,2))]
    assert [x["start"] for x in pair]==[[493,3,1025,693],[481,15,1025,693]]
    assert all((x^y)&~28==0 for x,y in zip(pair[0]["start"],pair[1]["start"]))
    assert [x&~MASK for x in A]==[x&~MASK for x in B]
    assert [x&MASK for x in A]==[B[i]&MASK for i in (0,2,1,3)]
    keep=~sum(1<<i for i in p.vertices(N,2))
    assert [x&keep for x in A]==[B[i]&keep for i in (0,2,1,3)]
    auto_count=0
    for flags in product((0,1),repeat=3):
        ns=list(range(11))
        for u,(a,b) in zip(flags,((1,10),(3,4),(8,9))):
            if u:ns[a],ns[b]=ns[b],ns[a]
        assert all(sorted(ns[j] for j in N[i])==sorted(N[ns[i]]) for i in range(11))
        # Sorting masks is a complete quotient by simultaneous global label permutations.
        assert sorted(sum(1<<ns[j] for j in range(11) if z&(1<<j)) for z in A)!=sorted(B)
        auto_count+=1
    return dict(family=out,tree_automorphisms_checked=auto_count)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True))
