"""First two actual stock matched relays carry the same post-reset footprint."""
import hashlib,json,sys
from pathlib import Path
root=next(x for x in Path(__file__).resolve().parents if (x/"ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary").is_dir())
arch=root/"ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary"
for n,h in dict(producer="0501a1b32c0a660646ff95ecbb8a37a8f2e04b80",cover="7680cbacb22eac984f5377ad0b679e95b4632785",feasibility="9e995e21c9a477034a2fd4be615e28a2551b0bf9",verifier="54e23706c170d0bb82c1b78161290145b6b99af7",coverage="e90576a0285357f62ca2f9d9cac872b2a226e823").items():
    b=(arch/(n+".py")).read_bytes()
    assert hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==h
sys.path.insert(0,str(arch))
import producer as p,verifier as v

def node(*xs,r=None):
    if not xs:return ((),())
    return tuple(a for a,b in xs),(len(xs) if r is None else r,)+sum((b for a,b in xs),())
L=node(); B=node(L,L); FOUR=node(L,L,L,L); THREE=node(L,L,L)
S=node(L,THREE); R=node(FOUR,node(L,B,r=1)); C=node(THREE,THREE,FOUR)
T,Q=node(S,R,C,r=2); Q=list(Q); K=19; P=list(range(K))
N,X,W=p.data(T,Q); SROOT,RS,EXT=N[0]; VS=p.vertices(N,RS); M=sum(1<<v for v in VS)
SS=2; SH=14
FOOTS=[[7,13,14,15,16],[7,13,15,17]]
def initial(a):
    s=[1]*K
    def fill(i,ls):
        for j in ls:s[j]|=1<<i
        if N[i]:
            for c,A in zip(N[i],p.palettes(ls,[W[x] for x in N[i]],X[i])):fill(c,A)
    for c,A in zip(N[0],[[a,6,7,8],list(range(6)),list(range(9,19))]):fill(c,A)
    return s
def H(s,i):return [j for j,z in enumerate(s) if z>>i&1]
def footprint(s,j):return [i for i in VS if s[j]>>i&1]
def outside(s):return [z&~M for z in s]
def actual(a):
    calls=[];tr=[]
    def hook(f,e,_):
        if f.f_code is p.replace_role.__code__ and f.f_locals.get("child")==RS and f.f_back.f_code is p.transport_child.__code__:
            d=f.f_locals
            if e=="call":
                before=d["current"][:];x,y=d["x"],d["y"]
                calls.append(dict(xy=[x,y],before=before,roles=f.f_back.f_locals["roles"][:],used=footprint(before,x),start=len(d["path"])))
            elif e=="return":
                c=calls[-1];c["after"]=d["current"][:];c["steps"]=d["path"][c.pop("start"):]
        return hook
    s=initial(a); sys.settrace(hook)
    try:path=p.normalize(s,T,K,Q,P,tr)
    finally:sys.settrace(None)
    assert path==p.normalize(s,T,K,Q,P)
    assert tr[0]==dict(kind="anchor",pair=[0,1],label=a,end=0)
    end=p.canonical(T,K,Q,P)
    assert v.path_check(T,K,Q,path,s,end)==1
    aligned=[]
    for xy in ([4,6],[6,0]):
        k=next(k for k,c in enumerate(calls) if c["xy"]==xy);c=calls[k]
        seq=[c["before"],*c["steps"]]
        assert any(path[i:i+len(seq)]==seq for i in range(len(path)-len(seq)+1))
        assert c["after"]==c["steps"][-1] and len(c["steps"])==2*len(c["used"])
        assert not footprint(c["before"],xy[1])
        assert footprint(c["after"],xy[1])==c["used"] and not footprint(c["after"],xy[0])
        aligned.append((k,c))
    k,j=[k for k,c in aligned]
    assert k==0<j
    assert all(6 not in c["xy"] for c in calls[k+1:j])
    return dict(anchor=a,start=s,first=aligned[0][1],second=aligned[1][1],
                through_second=[c["xy"] for c in calls[:j+1]],end=end)

def run():
    assert [W[c] for c in N[0]]==[4,6,10] and [SROOT,RS,EXT]==[1,7,18]
    assert N[SROOT]==[2,3] and N[RS]==[8,13] and N[13]==[14,15]
    results=[actual(a) for a in (1,5,2)]
    X,Y,Z=results
    assert [i for i in range(32) if any((a^b)>>i&1 for a,b in zip(X["start"],Y["start"]))]==[1,2]
    assert all(z["end"]==X["end"] for z in results)
    for name,R0 in (("first",list(range(6))),("second",list(range(1,7)))):
        assert all(H(z[name]["before"],RS)==R0 for z in results)
        assert all(outside(z[name]["before"])==outside(X[name]["before"]) for z in results)
        assert all(H(z[name]["before"],SS)==[0] for z in results)
        assert [z[name]["used"] for z in results]==[FOOTS[0],FOOTS[1],FOOTS[0]]
    for z in results:
        assert z["first"]["used"]==z["second"]["used"]
        assert footprint(z["first"]["after"],6)==footprint(z["second"]["before"],6)
    assert X["through_second"]==[[4,6],[1,4],[5,1],[0,5],[6,0]]
    assert Y["through_second"]==[[4,6],[5,4],[0,5],[6,0]]
    assert [len(set(H(z["second"]["after"],SS))&set(H(z["second"]["after"],SH))) for z in results]==[1,0,1]
    return results
if __name__=="__main__": print(json.dumps(run(),sort_keys=True))
