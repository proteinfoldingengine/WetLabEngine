"""Run python3 check.py in this directory. Optional path to kl_leaf_access."""
import runpy,sys,hashlib,json
from pathlib import Path
from collections import Counter
from itertools import combinations
if not __debug__:raise RuntimeError('enable assertions')
base=Path(sys.argv.pop(1)) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/'kl_leaf_access'
for name,sha in json.loads((base/'pins.json').read_text()).items():
 raw=(base/'stock'/name).read_bytes()
 assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==sha
sys.path.insert(0,str(base/'stock'))
import atomic
o=runpy.run_path(str(base/"classes.py"))
T=o['classes']; cols=o['cols'];leaf=o['leaf'];arms=o['arms']
rows=[sum(1<<j for j,c in enumerate(cols) if c>>i&1) for i in range(121)]
def world(t,a):
 w=rows.copy()
 for s in t:w[s]^=sum(1<<leaf(l,s) for l in arms[a])
 return w
def changed(t,S):
 mask=sum(1<<i for i in S)
 diff=Counter()
 for s in set(t)&S:
  for a in (0,1):
   for l in arms[a]:
    v=mask&cols[leaf(l,s)]
    diff[v]+=1-2*a
    diff[v^(1<<s)]-=1-2*a
 return any(diff.values())
def components(ns):
 todo=set(ns)
 while todo:
  u={todo.pop()}
  while (new:=set.union(*(ns[i] for i in u))-u):
   u.update(new);todo-=new
  yield u
def code(t,S,a):
 m=sum(1<<i for i in S)
 return {s:sorted(c&m for c in o['edits'](s,a)) for s in S.intersection(t)}
def shape(X):return sorted(sorted(v.bit_count() for v in vs) for vs in X.values())
def full(t,S,a,before):
 w=world(t,a)
 def mask(v,l):return sum(1<<j for j in S if v[j]>>l&1)
 return Counter((mask(rows,l) if before else 0,mask(w,l)) for l in range(968))
def replay(t,S,a):
 p=(-1,)+(0,)*968
 # The witness uses full atlas legality via a two-row certificate per edit.
 w=rows.copy()
 for s in t:
  for x in arms[a]:
   l=leaf(x,s)
   j=next(k for k,r in enumerate(w) if k!=s and r>>l&1)
   pair=[[0]+[q+1 for q in range(968) if w[k]>>q&1] for k in (s,j)]
   r=atomic.atomic(p,pair,0,l+1)
   w[s]=sum(1<<(q-1) for q in r['after'][0] if q)
 assert w==world(t,a)
 return [((rows[s]^w[s]) & rows[13] & rows[0] & rows[66]).bit_count() for s in (0,66)]
assert min((a^b).bit_count() for a,b in combinations(rows,2))==176
size=Counter();pool=Counter();isolates=0
for t in o['classes']:
 a,b=world(t,0),world(t,1)
 ns={}
 for i in t:
  for j in range(121):
   if i==j:continue
   d=(a[i]^a[j]).bit_count()
   assert d==(b[i]^b[j]).bit_count() and d>=172
   if d==172:ns.setdefault(i,set()).add(j);ns.setdefault(j,set()).add(i)
 assert ns
 for S in components(ns):
  assert code(t,S,0)==code(t,S,1) and not changed(t,S)
  size[len(S)]+=1
 isolates+=121-len(ns)
 S=set(ns)
 A,B=code(t,S,0),code(t,S,1)
 pool[changed(t,S),A!=B,shape(A)!=shape(B)]+=1
 if t==(0,1,66):
  print('Witness edges',sorted((i,j) for i in S for j in ns[i] if i<j))
  assert full(t,S,0,False)==full(t,S,1,False)
  assert full(t,S,0,True)!=full(t,S,1,True)
  print('Lost-leaf multiplicities',shape(A),shape(B))
  print('Lost at 0 and 66 among original triple holders',replay(t,S,0),replay(t,S,1))
  assert all(code(t,set(u),0)==code(t,set(u),1) for u in combinations(S,2))
print('Components by size',sorted(size.items()),'isolates',isolates)
print('Pooled (present differs, history differs, anonymous multiplicities differ)',sorted(pool.items()))
assert sum(size.values())==7021 and sum(size[k]*k for k in size)+isolates==121*2380
assert sum(n for (c,h,m),n in pool.items() if not c and h)==60
print('PASS')
