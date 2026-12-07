"""Prepare one balancing incidence using a stock packet, then use it in the relay."""
from collections import Counter
from itertools import permutations
import json
from m4_balanced_terminal_shape import m,P,K,pin,cover,geometry,freeze

pin("m4_balanced_terminal_shape.py","155df0a2bc5f406f1ac9f27048ee5b80a6b3c0b9")

def case_run(h,ns,L,family,kind,cmd):
    c=m.case(family,kind,14,[1]*len(ns),7,
       [sorted(L[i] for i in h[n]) for n in ns],cmd)
    t=m.produce(c)
    inv={v:k for k,v in enumerate(L)}
    S=[{n:frozenset(inv[i] for i in r) for n,r in zip(ns,table)} for table in t["path"]]
    assert all(cover(r.values())==7 for r in S)
    return c,t,S

def run():
    tabs={}; nrun=0
    for s,w,l in (("U",11,10),("V",10,11)):
      for order in permutations(("W","X","Z")):
       for L in (K,tuple((3+5*i)%14 for i in K)):
        for s_first in (False,True):
         endpoints={}; sigs={}
         for z in (2,5):
            h=m.preparation(z)|{s:frozenset({8,9,l})}
            ns=tuple(n for n in h if n not in order+("Y",s))+order+((s,"Y") if s_first else ("Y",s))
            I,t,path=case_run(h,ns,L,"M1","packet",[L[w],L[l]])
            assert t["status"]=="PASS" and not m.verify_record(I,t)
            assert len(path)==2 and [n for n in ns if path[0][n]!=path[-1][n]]==[s]
            assert path[-1]==h|{s:P}
            cmd={"operations":[[L[x] for x in a] for a in ((8,9),(9,w),(0,8),(8,1))]}
            I,t,Q=case_run(path[-1],ns,L,"M4","clone_sequence",cmd)
            assert t["status"]=="PASS" and not m.verify_record(I,t) and t["facts"]["layers"]==[]
            F=t["facts"]["clones"]
            assert all(f["safe"] and f["exact"] and len(f["slots"])==len(f["demands"]) for f in F)
            f=[v["end"] for v in F]
            g=[geometry(freeze(Q[i])) for i in f[1:]]
            assert [(v["trees"],len(v["codes"])) for v in g]==[(3,2),(2,1),(1,1)]
            assert g[1]["codes"]==g[2]["codes"] and g[2]["signature"]=={2:[1,1],5:[0,2]}[z]
            endpoints[z]=[Q[f[i]] for i in (1,2,3)]; sigs[z]=g
            I,b,R=case_run(h,ns,L,"M4","clone_sequence",cmd)
            assert b["status"]=="REFUSED" and set(m.verify_record(I,b))=={"unjustified sufficient-condition refusal","refusal changed state"}
            assert [len(f["slots"])-len(f["demands"]) for f in b["facts"]["clones"]]==[0,1,1]
            assert sum(r==frozenset(K) for r in R[-1].values())==3
            nrun+=1
         assert [n for n in ns if endpoints[2][0][n]!=endpoints[5][0][n]]==["Y"]
         rr,=(n for n in ns if endpoints[2][-1][n]!=endpoints[5][-1][n])
         assert endpoints[2][-1][rr]=={0,2} and endpoints[5][-1][rr]=={0,5}
         assert sigs[2][0]["codes"]==sigs[5][0]["codes"]
         assert set(sigs[2][-1]["codes"]).isdisjoint(sigs[5][-1]["codes"])
         if order==("W","X","Z") and not s_first and L==K:
            tabs[s]=dict(wash=w,receiver=rr,boundary_signatures={z:sigs[z][-1]["signature"] for z in (2,5)})
    return dict(stock_packet_paths=nrun,successful_stock_relay_paths=nrun,
                failed_packet_omission_controls=nrun,site_count=17,rank=7,
                references=tabs)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True))
