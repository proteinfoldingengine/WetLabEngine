"""Stock v16.53 reads different receiver footprints at identical replacement args."""
from collections import Counter
from itertools import permutations
import hashlib,json,sys
from pathlib import Path
root=next(x for x in Path(__file__).resolve().parents if (x/"ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary").is_dir())
arch=root/"ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary"
for n,h in dict(producer="0501a1b32c0a660646ff95ecbb8a37a8f2e04b80",cover="7680cbacb22eac984f5377ad0b679e95b4632785",feasibility="9e995e21c9a477034a2fd4be615e28a2551b0bf9",verifier="54e23706c170d0bb82c1b78161290145b6b99af7",coverage="e90576a0285357f62ca2f9d9cac872b2a226e823").items():
    b=(arch/(n+".py")).read_bytes()
    assert hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==h
sys.path.insert(0,str(arch))
import producer as p,verifier as v

L=(); T=(L,(L,(L,(L,L))),(L,L,L)); Q=[2,2,1,2,3]; K=6
N,R,W=p.data(T,Q)
SUB=p.vertices(N,2); M=sum(1<<j for j in SUB)

def initial(a):
    s=[1]*K
    def fill(c,labels):
        for j in labels:s[j]|=1<<c
        if N[c]:
            for d,ls in zip(N[c],p.palettes(labels,[W[x] for x in N[c]],R[c])):fill(d,ls)
    for c,ls in zip(N[0],[[a],[0,1,2],[3,4,5]]):fill(c,ls)
    return s

def holdings(s,c):return [j for j,t in enumerate(s) if t>>c&1]

def stock(s,P,a):
    calls=[]; tr=[]
    def spy(f,e,_):
        if f.f_code is p.replace_role.__code__ and f.f_locals.get("child")==2 and f.f_back.f_code is p.transport_child.__code__:
            d=f.f_locals
            if e=="call":
                state=d["current"][:]; x,y=d["x"],d["y"]
                calls.append(dict(xy=[x,y],root=holdings(state,2),used=[j for j in SUB if state[x]>>j&1],
                    before=state,base=len(d["path"])))
            elif e=="return":
                c=calls[-1]
                c["after"]=d["current"][:]
                c["steps"]=d["path"][c.pop("base"):]
        return spy
    sys.settrace(spy)
    try:path=p.normalize(s,T,K,Q,list(P),tr)
    finally:sys.settrace(None)
    assert tr[0]==dict(kind="anchor",pair=[0,1],label=a,end=0)
    end=p.canonical(T,K,Q,list(P))
    assert v.path_check(T,K,Q,path,s,end) in (0,1)
    if calls:
        c=calls[0]; seq=[c["before"],*c["steps"]]
        assert any(path[i:i+len(seq)]==seq for i in range(len(path)-len(seq)+1))
        assert c["after"]==c["steps"][-1]
        assert len(c["steps"])==2*len(c["used"])
    return calls,end

def run():
    A=initial(0); B=initial(2)
    assert A==[15,245,341,1537,2561,4609] and B==[13,245,343,1537,2561,4609]
    assert [a^b for a,b in zip(A,B)]==[2,0,2,0,0,0]
    assert SUB==[2,3,4,5,6,7,8]
    c=Counter(); example=None
    for P in permutations(range(K)):
        ra,Ea=stock(A,P,0); rb,Eb=stock(B,P,2)
        assert Ea==Eb
        same=bool(ra and rb and all(ra[0][k]==rb[0][k] for k in ("xy","root")))
        assert same==(P[1]==1)
        if not same:
            c["different_first_arguments_or_absent"]+=1
            continue
        x,y=ra[0],rb[0]
        assert [t&~M for t in x["before"]]==[t&~M for t in y["before"]]
        assert holdings(x["before"],1)==holdings(y["before"],1)==[P[0]]
        assert x["xy"]==y["xy"]==[1,next(j for j in P if j not in (0,1,2))]
        assert x["root"]==y["root"]==[0,1,2]
        different=x["used"]!=y["used"]
        assert different==(P[0] in (0,2))
        if different:
            assert {tuple(x["used"]),tuple(y["used"])}=={(2,4,5,6,7),(2,4,6,8)}
            assert (x["xy"][1] in holdings(x["after"],5)) != (y["xy"][1] in holdings(y["after"],5))
            c["same_first_arguments_different_footprint"]+=1
        else:
            c["same_first_arguments_same_footprint"]+=1
        if P==tuple(range(K)):
            assert different and x["before"]==A and y["before"]==[247,341,13,1537,2561,4609]
            assert x["used"]==[2,4,5,6,7] and y["used"]==[2,4,6,8]
            example=[x,y]
    assert dict(c)=={"different_first_arguments_or_absent":600,"same_first_arguments_same_footprint":72,"same_first_arguments_different_footprint":48}
    return dict(initial=[A,B],counts=dict(c),matched_example=example)

if __name__=="__main__": print(json.dumps(run(),sort_keys=True))
