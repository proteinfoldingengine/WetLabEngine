"""Enumerate by prefix views. Use unions of components and deletion minimality."""
from itertools import product,permutations
from collections import defaultdict,Counter
import json,math
if not __debug__:raise RuntimeError('Assertions required')
def shapes(n):
 seen=set()
 for parents in product(*(range(i) for i in range(1,n))):
  p=(-1,*parents)
  def key(v):return tuple(sorted(key(w) for w in range(1,n) if p[w]==v))
  if key(0) not in seen:
   seen.add(key(0));yield p
def graph(p,k):
 n=len(p);all_nodes=(1<<n)-1
 views=[v for v in range(1,1<<n,2) if all(not v>>i&1 or v>>p[i]&1 for i in range(1,n))]
 sym=[(0,*s) for s in permutations(range(1,n)) if all((0,*s)[p[i]]==p[s[i-1]] for i in range(1,n))]
 transforms=[{v:sum(1<<s[i] for i in range(n) if v>>i&1) for v in views} for s in sym]
 children=[sum(1<<i for i in range(1,n) if p[i]==v) for v in range(n)]
 Q={}; parent={};minima=set()
 def root(y):
  while parent[y]!=y:
   parent[y]=parent[parent[y]];y=parent[y]
  return y
 for y in product(views,repeat=k):
  union=[0]
  for v in y:union += [v|t for t in union]
  if union[-1]!=all_nodes:continue
  q=tuple(min(i.bit_count() for i,u in enumerate(union) if u&child==child) if child else 0 for child in children)
  Q[y]=q;parent[y]=y;minimal=True
  for i,v in enumerate(y):
   a=v-1
   while a:
    b=a&-a;a-=b
    z=(*y[:i],v-b,*y[i+1:])
    if Q.get(z)==q:
     parent[root(y)]=root(z);minimal=False
  if minimal:minima.add(y)
 groups=defaultdict(list)
 for y,q in Q.items():groups[q].append(y)
 out=Counter(shapes=1,states=len(Q),fibers=len(groups),minima=len(minima))
 for q,ys in groups.items():
  comps=Counter(root(y) for y in ys)
  lo=[y for y in ys if y in minima]
  orbits={min(tuple(t[v] for v in y) for t in transforms if Q[tuple(t[v] for v in y)]==q) for y in lo}
  assert bool(len(lo)>1)==(n>1 and k>1)
  out.update(nontrivial=int(len(ys)>1),disconnected=int(len(comps)>1),components=len(comps),
    multiple_minima=int(len(lo)>1),minima_orbits=len(orbits),multiple_minima_orbits=int(len(orbits)>1),
    component_pairs=math.comb(len(comps),2),endpoint_pairs=math.comb(len(ys),2)-sum(math.comb(a,2) for a in comps.values()))
 return out
def run():
 ans=[]
 for n in range(1,6):
  for k in range(1,5):
   counts=Counter()
   for p in shapes(n):counts.update(graph(p,k))
   ans.append(dict(n=n,k=k,**counts))
 return ans
if __name__=='__main__':print(json.dumps(run(),indent=2))
