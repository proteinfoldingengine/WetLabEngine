"""Python 3.10+. No random choice or numerical address used for inference."""
from pathlib import Path
from collections import Counter
from itertools import combinations
import runpy,random,sys,hashlib,json
if not __debug__:raise ValueError("Run without -O")
base=Path(__file__).resolve().parent.parent/'kl_leaf_access'
if len(sys.argv)>1:base=Path(sys.argv.pop(1))
for name,sha in json.loads((base/'pins.json').read_text()).items():
 raw=(base/'stock'/name).read_bytes()
 assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==sha
o=runpy.run_path(str(base/'classes.py'))
cols=o['cols']; arms=o['arms']; leaf=o['leaf']; canon=o['canon']
sys.path.insert(0,str(base/'stock'))
import atomic
def bits(x):
 while x:
  b=x&-x
  yield b.bit_length()-1
  x-=b
def build(t,a):
 world=list(cols)
 for s in t:
  for l in arms[a]:world[leaf(l,s)]^=1<<s
 return world
def transpose(world):
 r=[0]*121
 for l,c in enumerate(world):
  for i in bits(c):r[i]|=1<<l
 return r
def work(x,y):return 4*(x^y).bit_count()
def analyze(world,check=False):
 # Input is only the present holder sets. No history, axis, arm or source indices.
 full={c for c in world if c.bit_count()==25}
 short=[c for c in world if c.bit_count()==24]
 assert len(full)==484 and len(short)==12
 pairs=[]
 for c in short:
  matches=[c|1<<j for j in bits(((1<<121)-1)^c) if c|1<<j in full]
  assert len(matches)==1
  h,=matches
  i,=bits(h^c)
  pairs.append((i,h))
 t=set(i for i,h in pairs)
 assert len(t)==3 and all(sum(i==s for i,h in pairs)==4 for s in t)
 r=transpose(world)
 assert t=={j for j,x in enumerate(r) if x.bit_count()==196}
 counts=Counter(world)
 profiles=set()
 for i,h in pairs:
  assert counts[h]==1
  # Each candidate removal is globally legal. Measure incident work changes.
  prof=[]
  for j in bits(h^(1<<i)):
   prof.append((r[j].bit_count(),work(r[i],r[j]),tuple(sorted(work(r[s],r[j]) for s in t if s!=i))))
  profiles.add(tuple(sorted(prof)))
  if check:
   l=world.index(h)
   assert r[i]>>l&1 and h.bit_count()==25
   y=r[i]^(1<<l)
   assert set(bits(h))-{i}=={j for j in range(121) if i!=j and work(y,r[j])-work(r[i],r[j])==4}
 assert len(profiles)==12
 a,b,c=(r[i] for i in t)
 degree=sum((x&(y|z)).bit_count() for x,y,z in [(a,b,c),(b,c,a),(c,a,b)])
 return profiles,degree,r,t
def reflect(i):return (-i)%11+11*(i//11)
def transform(c,f):return sum(1<<f(i) for i in bits(c))
assert Counter(transform(c,reflect) for c in cols)==Counter(cols)
assert {transform(c,reflect) for c in o['edits'](0,0)}==o['edits'](0,1)
def atomic_check(r,t):
 p=(-1,)+(0,)*968
 views=[[0]+[j+1 for j in bits(r[i])] for i in sorted(t)]
 n=0
 for k,y in enumerate(views):
  for x in y[1:]:
   try:atomic.atomic(p,views,k,x)
   except ValueError as e:
    if str(e)!='same union':raise
   else:n+=1
 return n
hist=Counter(); degrees=Counter();example=None
rng=random.Random(284)
for ix,t in enumerate(o['classes']):
 a=build(t,0);b=build(t,1)
 A,d,r,s=analyze(a,ix%100==0);B,e,q,u=analyze(b,ix%100==0)
 assert s==u==set(t)
 assert all(work(r[i],r[j])==work(q[i],q[j]) for i in s for j in range(121))
 equal=canon(tuple(map(reflect,t)))==t
 assert (A==B)==equal
 if equal:
  g,= [g for g in range(121) if {o['add'](reflect(i),g) for i in t}==s]
  assert Counter(transform(c,lambda i:o['add'](reflect(i),g)) for c in a)==Counter(b)
 hist[len(A&B)]+=1
 degrees[d-e]+=1
 if d!=e and example is None:
  assert atomic_check(r,s)==d and atomic_check(q,u)==e
  example=t,d,e
 if ix%100==0:
  f=list(range(121));rng.shuffle(f)
  w=[transform(c,f.__getitem__) for c in a];rng.shuffle(w)
  assert analyze(w)[:2]==(A,d)
print('12 distinct mate profiles per input in both arms across',len(o['classes']),'classes')
print('Shared profiles per class',sorted(hist.items()))
print('Three-source restricted legal withdrawal count A minus B',sorted(degrees.items()))
print('Original atomic replay on source subfamily',example)
print('Isomorphic by explicit reflection and translation',hist[12])
print('PASS')
