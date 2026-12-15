"""History controls. Leaf numbers and chart numbers are used only to specify and check inputs."""
from envdata import *
def counterfactual(which):
 state=rows.copy()
 c=cols.copy()
 groups=[(0,(1,12)),(2,((1,496),(485,12))[which])]
 order=[]
 for i,ls in groups:
  for l in ls:
   assert state[i]>>(l-1)&1
   # Verify the deletion via v16.26 with a remaining holder.
   j=next(j for j in bits(c[l-1]) if j not in (0,2))
   d=atomic.atomic(p.PARENTS,[p.view(1|(state[k]<<1)) for k in (i,j)],0,l)
   state[i]=sum(1<<(x-1) for x in d['after'][0] if x)
   c[l-1]^=1<<i
   order.append(state.copy())
 assert state==redraw(c)
 failures=sorted((i,l+1,'held' if v>>i&1 else 'absent') for l,v in enumerate(c) for i in bad(v))
 print('World',which,'strict violations',failures)
 initial=c.copy()
 withdrawn=0
 act={0,2}
 while True:
  moves=[(i,l) for l,v in enumerate(c) for i in bad(v) if v>>i&1]
  if not moves:break
  for i,l in moves:
   assert c[l].bit_count()>1
   c[l]^=1<<i
   act.add(i)
   withdrawn+=1
 unresolved=[(i,l+1) for l,v in enumerate(c) for i in bad(v)]
 print('Strict withdrawal closure',withdrawn,'further removals, unresolved',unresolved)
 assert len(act)<=10
 return order,initial,len(failures),withdrawn,unresolved
def swaprow(w):
 r=w.copy()
 for a,b in [(1,485),(12,496)]:
  if (r[2]>>(a-1)^r[2]>>(b-1))&1:r[2]^=1<<(a-1)|1<<(b-1)
 return r
assert cols[0]==cols[484] and cols[11]==cols[495]
A,a,f,d,un=counterfactual(0)
B,b,g,e,v=counterfactual(1)
assert (f,d,un)==(7,13,[]) and (g,e,v)==(3,2,[(0,1)])
assert swaprow(rows)==rows and all(swaprow(x)==y for x,y in zip(A,B))
assert Counter(c.bit_count() for c in a)==Counter(c.bit_count() for c in b)=={25:965,24:2,23:1}
assert all(x.bit_count()==y.bit_count() for x,y in zip(A[-1],B[-1]))
assert p.work(A[-1])==p.work(B[-1]) and p.work(A[2])!=p.work(B[2])
print('All 7260 endpoint work values agree. Work differs at the third withdrawal.')
# Additional small control using one leaf removed at one chart.
for l in (2,3):
 w=rows.copy(); w[0]^=1<<(l-1)
 work=p.work(w)
 links=[e for e,k in zip(combinations(V,2),work) if k==min(work)]
 violations=bad(cols[l-1]^1)
 print('Single removal',l,'minimum',min(work),links,'violations',violations)
 assert links==[(0,111),(0,120)] and violations==((12,21) if l==2 else ())
print('PASS')
