"""Stock receive-and-repair from the original 17 holdings, with causal controls."""
from collections import Counter
from itertools import permutations
import json
from m4_balanced_terminal_shape import m,K,pin,cover,geometry,freeze
pin("m4_balanced_terminal_shape.py","155df0a2bc5f406f1ac9f27048ee5b80a6b3c0b9")

def call(h,N,L,family,ops):
    q=cover(h.values())
    cmd=[L[i] for i in ops] if family=="M1" else {"operations":[[L[i] for i in op] for op in ops]}
    c=m.case(family,"packet" if family=="M1" else "clone_sequence",
        14,[1]*len(N),q,[sorted(L[i] for i in h[n]) for n in N],cmd)
    r=m.produce(c)
    inv={v:i for i,v in enumerate(L)}
    R=[{n:frozenset(inv[i] for i in row) for n,row in zip(N,t)} for t in r["path"]]
    assert [cover(p.values()) for p in R]==r["tau"]
    return r,R,m.verify_record(c,r)
def good(*args):
    r,R,e=call(*args)
    assert r["status"]=="PASS" and not e
    return r,R
def g(h):
    return geometry(freeze(h))
def different(a,b):
    return {n for n in a if a[n]!=b[n]}
def run():
    runs=0; table={}
    for w in (10,11):
      l=21-w; S="U" if w==10 else "V"
      for order in permutations(("W","Z",S)):
       for L in (K,tuple((3+5*i)%14 for i in K),tuple(reversed(K))):
        results={}; paths={}
        for z in (2,5):
            h=m.preparation(z); N=tuple(n for n in h if n not in order)+order
            a,R=good(h,N,L,"M4",[(8,9),(9,w)])
            assert a["tau"]==[8]*7 and a["facts"]["layers"]==[]
            A=R[-1]
            assert g(A)["trees"]==6 and len(g(A)["codes"])==2 and A["Y"]=={8,z}
            avoid,B,err=call(A,N,L,"M4",[(9,1)])
            assert avoid["status"]=="REFUSED" and len(B)==1 and err==["unjustified sufficient-condition refusal"]
            a,R=good(A,N,L,"M1",[9,w]); T=R[-1]
            assert set(a["tau"])=={7,8} and a["tau"][-1]==7 and different(A,T)=={"X",S}
            assert T["X"]=={0,1,9,10,11} and T[S]=={9,w}
            a,R=good(T,N,L,"M4",[(9,1)]); pre=R[-1]
            assert set(a["tau"])=={6,7} and a["tau"][-1]==6
            f,=a["facts"]["clones"]; assert not f["safe"] and not f["exact"]
            assert g(pre)["trees"]==1 and g(pre)["signature"]=={2:[1,1],5:[0,2]}[z]
            for x in (1,l):
                _,no=good(pre,N,L,"M1",[x,w]); assert no==[pre]
            a,R=good(pre,N,L,"M4",[(w,8)])
            f,=a["facts"]["clones"]; assert [N[i] for i in f["slots"]]==["X"]
            assert f["demands"]==[sorted((L[w],L[z]))]
            assert R[1]["X"]==pre["X"]|{z} and R[-1]["X"]=={w,z}
            assert different(pre,R[-1])=={"X"} and set(a["tau"])=={6} and f["exact"]
            recv=R[-1]
            assert g(recv)["trees"]==0
            Sx={}
            for x in (1,l):
                a,B=good(recv,N,L,"M1",[x,w]); assert len(B)==2 and set(a["tau"])=={6}
                assert different(recv,B[-1])=={"X"} and B[-1]["X"]=={w,z,x}
                assert g(B[-1])["trees"]==0
                Sx[x]=B[-1]
            after=[]
            for x,y in ((1,l),(l,1)):
                a,B=good(Sx[x],N,L,"M1",[y,w]); assert len(B)==2 and set(a["tau"])=={6}
                final=B[-1]
                assert different(recv,final)=={"X"} and final["X"]=={1,w,l,z}
                assert g(final)["trees"]==1 and g(final)["signature"]=={2:[0,2],5:[1,1]}[z]
                after.append(final)
            assert after[0]==after[1]
            e,=m.infer(pre,4); t,=m.infer(after[0],4)
            assert dict(e)["X"]=={2:"B",5:"A"}[z] and dict(t)["X"]=={2:"A",5:"B"}[z]
            results[z]=(A,pre,recv,after[0])
            paths[z]=R
            runs+=1
        assert g(results[2][0])["codes"]==g(results[5][0])["codes"]
        assert different(results[2][0],results[5][0])=={"Y"}
        assert different(results[2][1],results[5][1])=={"Y"}
        assert different(results[2][3],results[5][3])=={"X","Y"}
        for z in (2,5):
            other=7-z
            nominal,pre,recv,done=results[z]
            synthetic=pre|{"Y":frozenset({8,other})}
            assert synthetic==results[other][1]
            _,B=good(synthetic,N,L,"M4",[(w,8)])
            assert B==paths[other]
            for x in (1,l):
                _,B=good(B[-1],N,L,"M1",[x,w])
            assert B[-1]==results[other][3]
        if order==("W","Z",S) and L==K:
          table[str(w)]={str(z):[g(t)["signature"] for t in results[z][1:]] for z in (2,5)}
    return dict(matched_panels=runs//2,stock_paths=runs,initial_sites=17,cover_at_boundaries=[8,8,7,6,6,6,6],
                precondition_refusal=True,matched_Y_intervention=True,early_repairs_noop=True,
                single_repair_alone_no_tree=True,both_orders_repair=True,reference=table)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True))
