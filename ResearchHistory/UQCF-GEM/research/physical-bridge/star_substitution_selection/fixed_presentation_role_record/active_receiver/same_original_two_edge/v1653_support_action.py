"""Prepared factorial support/amount check; stock plans are observed, never changed."""
import v1653_release_guard as g
import json,copy
stock=g.p.lift_root_path
def run(pre,role):
 raw=pre[:];raw[0]|=1<<19
 if role is not None:
  j=g.P.index(role);assert not raw[j]&2;raw[j]|=2
 q=g.v.profile_check(g.tree,8,raw)
 handoff=[]
 def wrap(state,tree,q,root_path,order,trace):
   handoff.append((state[:],copy.deepcopy(root_path)))
   return stock(state,tree,q,root_path,order,trace)
 g.p.lift_root_path=wrap
 try:F=g.p.normalize(raw,g.tree,8,q)
 finally:g.p.lift_root_path=stock
 assert len(handoff)==1
 _,_,expected=g.v.model(g.tree,q,8)
 peak=g.v.path_check(g.tree,8,q,F,raw,expected)
 j=g.P.index(1)
 cut=next(i for i in range(1,len(F)) if F[i-1][j]&2 and not F[i][j]&2)
 seq=[]
 for a,b in zip(F[cut:cut+5],F[cut+1:cut+6]):
   (k,)=tuple(i for i,(x,y) in enumerate(zip(a,b)) if x!=y)
   u=(a[k]^b[k]).bit_length()-1
   seq.append((g.names[u],g.P[k],bool(b[k]>>u&1)))
 cargo=[[[n] if (row>>i)&1 else [] for i,n in enumerate(g.names)] for row in raw]
 for i,(a,b) in enumerate(zip(F[:cut],F[1:cut+1]),1):
   (k,)=tuple(k for k,(x,y) in enumerate(zip(a,b)) if x!=y)
   u=(a[k]^b[k]).bit_length()-1
   if i==cut:
    prior=[sorted(al[0]) for al in cargo];packet=sorted(cargo[k][u])
   if not b[k]>>u&1:
    pa=g.parents[u]
    cargo[k][pa]+=cargo[k][u];cargo[k][u]=[]
 return dict(peak=peak,q=q,cut=cut,seq=seq,prior=prior,packet=packet,rootprior=[m&((1<<0)|(1<<1)|(1<<9)|(1<<16)|(1<<19)) for m in F[cut-1]],preR2=[g.names[i] for i in range(2,9) if F[cut-1][g.P.index(2)]>>i&1],after=F[cut],end=F[-1],n=len(F)-1,plan=handoff[0][1])
def at_release(plan):
 ix,=tuple(i for i,(a,b) in enumerate(zip(plan,plan[1:])) if a[0]-b[0]=={g.P.index(1)})
 return plan[ix:]
if __name__=="__main__":
 results={(r,a):run(pre,r) for r in (None,5,7) for a,(pre,_) in enumerate(g.orig)}
 base=results[(None,0)]
 for (role,arm),x in results.items():
  assert x["peak"]==1 and x["q"]==[2,2,2,2,2,2,2,1]
  assert x["prior"]==base["prior"] and x["rootprior"]==base["rootprior"]
  assert at_release(x["plan"])==at_release(base["plan"])
  assert x["end"]==base["end"]
  assert x["packet"]==(["A","B","BX","R"] if arm==0 else ["A","B","R"])
  assert x["seq"][0]==(("R",2,False) if role==5 else ("B",6,True))
  assert x["preR2"]==([] if role==5 else ["B","BY"])
  print(json.dumps({"initial_extra_R_role":role,"arm":arm,"cut":x["cut"],"packet":x["packet"],"next":x["seq"][0],"R_descendants_holding_2":x["preR2"]}))
