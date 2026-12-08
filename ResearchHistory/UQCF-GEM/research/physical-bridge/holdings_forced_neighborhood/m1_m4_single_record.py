from m1_m4_original_direct_receive import *
def dbl(h,N,L,pairs):
 q=cover(h.values())
 cmd=[[L[i] for i in op] for op in pairs]
 c=m.case("M1","double_packet",14,[1]*len(N),q,[sorted(L[i] for i in h[n]) for n in N],cmd)
 r=m.produce(c); inv={v:i for i,v in enumerate(L)}
 return r,[{n:frozenset(inv[i] for i in row) for n,row in zip(N,s)} for s in r["path"]],m.verify_record(c,r)

def run():
 counts=Counter()
 for w in (10,11):
  l=21-w
  for signal in (9,w):
   b=w if signal==9 else 9
   for sign in (1,-1):
    for shift in (0,1,3,5,7,9,11):
     L=tuple((shift+sign*i)%14 for i in K)
     for rev in (False,True):
      pre={}; finished={}; rece={}; codes={}; clear={}
      for z in (2,5):
       h=m.preparation(z);N=tuple(h)[::(-1 if rev else 1)]
       r,T=go(h,N,L,"M4",[(8,9),(9,w)])
       p=T[-1]
       pre[z]=p
       a,=(n for n,row in p.items() if row=={signal})
       B,=(n for n,row in p.items() if row=={0,1,signal,l})
       left,=(n for n,row in p.items() if row=={0,1,b,l})
       free,=(n for n,row in p.items() if row=={l})
       rr,S,e=dbl(p,N,L,[(8,signal),(b,0)])
       rr2,Q,e2=dbl(p,N,L,[(b,0),(8,signal)])
       assert not e and not e2 and rr["tau"]==rr2["tau"]==[8]*4
       assert S[-1]==Q[-1]==p|{a:frozenset({8,signal}),B:frozenset({0,1,8,9,w,l})}
       r,T=go(S[-1],N,L,"M4",[(l,8),(8,1)])
       A,D=r["facts"]["clones"]
       assert r["tau"]==sorted(r["tau"],reverse=True) and r["tau"][-1]==7
       assert (A["before"],A["after"],A["exact"],D["before"],D["after"],D["exact"])==(8,7,False,7,7,True)
       mid=T[A["end"]]; final=T[-1]; finished[z]=final
       assert diff(S[-1],mid)=={left,free}
       rec,=(n for n in (left,free) if mid[n]=={l,z});rece[z]=rec
       assert {N[i] for i in D["slots"]}=={"Y",a}
       assert {final["Y"],final[a]}=={frozenset({8,2}),frozenset({8,5})}
       assert final[rec]==mid[rec]
       g=gg(final); assert g["trees"]==1 and g["signature"]==({2:[1,1],5:[0,2]}[z]); codes[z]=g["codes"]
       assert gg(mid)["trees"]==4
       # Control: same writes, same final rank, but no spare parent edge.
       _,H=go(p,N,L,"M1",[8,signal])
       q,J=go(H[-1],N,L,"M4",[(l,8),(8,1)])
       assert q["tau"][-1]==7 and J[-1][rec]==final[rec] and gg(J[-1])["trees"]==0
       # Intervene on the only surviving input distinction after the source wash.
       _,W=go(S[-1]|{"Y":frozenset({8,7-z})},N,L,"M4",[(l,8),(8,1)])
       clear[z]=W[-1]
       # Erase the live record before rather than after the receiver copy.
       rr,V,ee=call(S[-1],N,L,"M4",[(8,1),(l,8)])
       assert rr["status"]=="REFUSED" and rr["facts"]["clones"]==[] and len(V)==1
       assert ee==["unjustified sufficient-condition refusal"]
       slots=[r for r in S[-1].values() if 8 in r and 1 not in r]
       demands={(r-{1})|{8} for r in S[-1].values() if 1 in r and 8 not in r}
       assert len(slots)==2 and demands=={frozenset({8,2}),frozenset({8,5}),frozenset({0,8,b,l})}
       counts["early_erase_verifier_disagreement"]+=1
       counts["early_erase_"+rr["status"]]+=1
      assert diff(pre[2],pre[5])=={"Y"}
      assert clear[2]==finished[5] and clear[5]==finished[2]
      assert set(codes[2]).isdisjoint(codes[5])
      same=rece[2]==rece[5]
      assert diff(finished[2],finished[5])=={rece[2],rece[5]}
      assert sorted(tuple(sorted(v)) for n,v in finished[2].items() if n!=rece[2])==sorted(tuple(sorted(v)) for n,v in finished[5].items() if n!=rece[5])
      counts["same_receiver" if same else "swapped_receivers"]+=1
 return dict(counts=counts,sequence="M4 pulse/wash; M1 double packet; M4 receive/erase",
             endpoint_signatures={"2":[1,1],"5":[0,2]})
if __name__=="__main__":print(json.dumps(run(),sort_keys=True))
