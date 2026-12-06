"""Rank-3 exact receipt-before-clearance stock witness and delayed-gain control."""
from pathlib import Path
from hashlib import sha1
import sys
here=Path(__file__).resolve().parent
root=next(q for q in here.parents if (q/'demos'/'v16.53-four-child-boundary').is_dir())
v53=root/'demos'/'v16.53-four-child-boundary'
for n,digest in {"producer.py":"0501a1b32c0a660646ff95ecbb8a37a8f2e04b80","verifier.py":"54e23706c170d0bb82c1b78161290145b6b99af7","coverage.py":"e90576a0285357f62ca2f9d9cac872b2a226e823","cover.py":"7680cbacb22eac984f5377ad0b679e95b4632785","feasibility.py":"9e995e21c9a477034a2fd4be615e28a2551b0bf9"}.items():
    b=(v53/n).read_bytes()
    assert sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==digest
sys.path.insert(0,str(v53))
import producer as p, verifier as v, copy,json
L=();T=((L,L),L,L,L);Q=[3,2];H=[7,81,33,11,3,49];k=len(H)
lift=p.lift_root_path
children,parents,_=v.topology(T)
def events(F):
 for i,(a,b) in enumerate(zip(F,F[1:]),1):
  j,=tuple(j for j,(x,y) in enumerate(zip(a,b)) if x!=y)
  m=a[j]^b[j];assert m.bit_count()==1
  yield i,m.bit_length()-1,j,bool(b[j]&m)
def reverse_originals(F, stop, vertex, role):
 demand=1<<vertex
 for a,b in reversed(list(zip(F[:stop],F[1:stop+1]))):
  before,after=a[role],b[role]
  demand&=~(after&~before)
  lost=before&~after
  for u,par in parents.items():
   if lost>>u&1 and demand>>par&1:demand|=1<<u
 return demand&F[0][role]
def run(delay):
 trace=[];positions=[]
 def path(s,t,q,plan,P,tr):
  j,=tuple(j for j,(a,b) in enumerate(zip(plan,plan[1:])) if b[0]-a[0]=={1})
  assert plan[j-1][1]-plan[j][1]=={1}
  assert plan[j+1][0]-plan[j+2][0]=={3}
  positions.append(j)
  if delay:
   plan=copy.deepcopy(plan)
   plan[j+1]=copy.deepcopy(plan[j])
   plan[j+1][0].remove(3)
  return lift(s,t,q,plan,P,tr)
 p.lift_root_path=path
 try:F=p.normalize(H,T,k,Q,trace=trace)
 finally:p.lift_root_path=lift
 if not delay: assert F==p.normalize(H,T,k,Q)
 _,_,end=v.model(T,Q,k);score=v.path_check(T,k,Q,F,H,end)
 es=list(events(F))
 src=next(i for i,u,j,a in es if (u,j,a)==(4,1,False))
 received=next(i for i,u,j,a in es if (u,j,a)==(1,1,True))
 candidate=next(i for i,u,j,a in es if i>src and u in (2,3) and a)
 deletion=next(i for i,u,j,a in es if (u,j,a)==(1,3,False))
 g=[[(1<<i) if b>>i&1 else 0 for i in children] for b in H]
 before=[];cargo=0
 for i,u,j,a in es:
  if i==src:cargo=g[j][u]
  if i==src+1:before=[r[1:4] for r in g]
  if i==received:assert g[1][1]==0
  if not a:g[j][parents[u]]|=g[j][u];g[j][u]=0
  if i==src:assert g[1][0]&cargo==cargo and not g[1][1]
 assert g[1][0]&cargo==cargo and cargo==16
 assert reverse_originals(F,src-1,4,1)==16
 assert reverse_originals(F,src,0,1)&16
 assert reverse_originals(F,received,1,1)==0
 return dict(delayed=delay,source=src,received=received,clearance=es[candidate-1],deletion=deletion,end=F[-1],
             source_prefix=F[:src+1],pre_clearance=F[candidate-1],receiver_after_source=[m&14 for m in F[src]],prior_tags=before,n=len(F)-1,peak=score)
if __name__=='__main__':
 a,b=run(False),run(True)
 for field in ('end','source_prefix','receiver_after_source','prior_tags','source'):
  assert a[field]==b[field]
 assert a['clearance'][1:]==(3,1,True) and b['clearance'][1:]==(3,4,True)
 assert a['peak']==b['peak']==1
 assert [x^y for x,y in zip(a['pre_clearance'],b['pre_clearance'])]==[0,2,0,0,0,0]
 assert [a['source'],a['received'],a['deletion'],a['n']]==[13,14,17,33]
 assert [b['source'],b['received'],b['deletion'],b['n']]==[13,17,16,35]
 for row in (a,b): del row['source_prefix']
 print(json.dumps([a,b],indent=2))
