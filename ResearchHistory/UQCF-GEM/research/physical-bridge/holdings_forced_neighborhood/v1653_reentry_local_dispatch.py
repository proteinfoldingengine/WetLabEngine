"""Stock re-entry computes replacement/no-replacement from receiver holdings."""
import hashlib,json,sys
from itertools import permutations
from pathlib import Path
root=next(x for x in Path(__file__).resolve().parents if (x/"ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary").is_dir())
arch=root/"ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary"
for n,h in dict(producer="0501a1b32c0a660646ff95ecbb8a37a8f2e04b80",cover="7680cbacb22eac984f5377ad0b679e95b4632785",feasibility="9e995e21c9a477034a2fd4be615e28a2551b0bf9",verifier="54e23706c170d0bb82c1b78161290145b6b99af7",coverage="e90576a0285357f62ca2f9d9cac872b2a226e823").items():
    b=(arch/(n+".py")).read_bytes()
    assert hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==h
sys.path.insert(0,str(arch))
import producer as p,verifier as v

L=(); B=(L,L); R=(B,L,L); T=(L,B,R,L); Q=[3,2,2,1]; P=set(range(4))
N,RANK,W=p.data(T,Q); RID=N[0][2]; VS=p.vertices(N,RID); M=sum(1<<i for i in VS)
def initial(z):
    s=[1]*4
    def fill(i,labels):
        for x in labels:s[x]|=1<<i
        if N[i]:
            for c,A in zip(N[i],p.palettes(labels,[W[j] for j in N[i]],RANK[i])):fill(c,A)
    for c,omit in zip(N[0],[{0,2,3},set(z),{1,2},{0,1,3}]):fill(c,sorted(P-omit))
    return s
def stock(s,P0):
    calls=[];active=None
    def hook(f,e,val):
        nonlocal active
        b=f.f_back
        if f.f_code is p.normalize.__code__ and b and b.f_code.co_name=="child_call" and b.f_back.f_code is p.normalize_four.__code__ and b.f_back.f_locals.get("t")==T and b.f_locals["c"]==RID:
            if e=="call":
                d=f.f_locals;assert d["order"] is None and d["t"]==R and d["q"]==[2,1]
                focus=dict(frame=b.f_locals["current"][:],labels=b.f_locals["labels"][:],raw=d["state"][:],replacements=[])
                calls.append(focus); active=focus
            else:
                if e=="return":active["steps"]=val;active=None
        if active is not None and e=="call" and f.f_code is p.replace_role.__code__ and b and b.f_code is p.transport_child.__code__:
            d=f.f_locals
            assert b.f_back.f_code is p._normalize.__code__
            assert b.f_back.f_locals["t"]==R
            active["replacements"].append([d["child"],d["x"],d["y"]])
        if active is not None and e=="call" and f.f_code is p.transport_child.__code__:
            d=f.f_locals
            assert d["roles"]==[j for j in d["P"] if d["state"][j]>>d["child"]&1]
            if "anchor" not in active:
                active["anchor"]=[list(b.f_locals["chosen"]),b.f_locals["anchor"]]
        return hook
    sys.settrace(hook)
    try:path=p.normalize(s,T,4,Q,list(P0))
    finally:sys.settrace(None)
    assert path==p.normalize(s,T,4,Q,list(P0))
    assert len(calls)==2
    end=p.canonical(T,4,Q,list(P0))
    assert v.path_check(T,4,Q,path,s,end)==1
    f=calls[1]; seq=[]
    for step in f["steps"]:
        g=[t&~M for t in f["frame"]]
        for j,t in zip(f["labels"],step):
            for i,x in enumerate(VS):
                if t>>i&1:g[j]|=1<<x
        seq.append(g)
    assert any(path[i:i+len(seq)]==seq for i in range(len(path)-len(seq)+1))
    assert len(f["replacements"]) in (0,3)
    assert len(f["steps"])-1 in (0,10)
    return f,end
def run():
    A=initial((1,2));B0=initial((0,2))
    assert A==[1517,3,2049,565] and B0==[1505,15,2049,565]
    mask=sum(1<<i for i in p.vertices(N,N[0][1]))
    assert all((a^b)&~mask==0 for a,b in zip(A,B0))
    seen=[]; rows=[]
    for order in permutations(range(4)):
        (a,e),(b,f)=stock(A,order),stock(B0,order)
        assert e==f and a["labels"]==b["labels"]
        assert [z&~M for z in a["frame"]]==[z&~M for z in b["frame"]]
        for x in (a,b):
            assert x["anchor"][0]==[0,2]
            assert x["raw"] in ([47,17],[17,47])
            bit=x["raw"].index(47)
            assert x["anchor"][1]==bit
            assert len(x["replacements"])==3*bit and len(x["steps"])-1==10*bit
        if a["raw"]!=b["raw"]:
            assert a["raw"]==[47,17] and b["raw"]==[17,47]
            seen.append(order)
        rows.append(dict(priority=order,arms=[a,b],terminal=e))
    assert seen==[(0,1,2,3),(3,1,2,0)]
    return dict(starts=[A,B0],contrasts=seen,results=rows)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True))
