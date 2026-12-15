"""Control only. Use consistent imports from temporary copies. Never edit the archived modules."""
from inputs import root,stock,atlas,sys
from tempfile import TemporaryDirectory
from fractions import Fraction
from itertools import combinations
from collections import Counter,defaultdict
guards={'carriers.py':'if payload.neighbors != minimum_pairs:',
 'operational_complex.py':'if any(work[position[label]][position[neighbor]] != minimum for neighbor in row):'}
W=atlas['work']
V=atlas['charts']
exact=tuple(tuple(map(Fraction,r)) for r in W)
bins=defaultdict(list)
byshape=defaultdict(set)
for i,j in combinations(V,2):
 hist=tuple(sorted(Counter(tuple(sorted((W[i][k],W[j][k]))) for k in V).items()))
 key=W[i][j],hist
 bins[key].append((i,j))
 byshape[atlas['shape'](i,j)].add(key)
assert len(bins)==len(byshape)==20 and all(len(v)==1 for v in byshape.values())
assert Counter(map(len,bins.values()))=={242:10,484:10}
print('20 work-invariant pair classes: 10 degree-four and 10 degree-eight')
passed=[]
with TemporaryDirectory() as tmp:
 from pathlib import Path
 for name in ('carriers.py','operational_complex.py','exact_algebra.py','projection.py'):
  s=(stock/name).read_text()
  if name in guards:
   guard=guards[name]
   assert s.count(guard)==1
   s=s.replace(guard,'if False:')
  (Path(tmp)/name).write_text(s)
 sys.path.insert(0,tmp)
 from carriers import build_carrier
 from projection import Payload
 for (w,hist),es in sorted(bins.items()):
  if len(es)!=242: continue
  assert set(Counter(i for e in es for i in e).values())=={4}
  disp,={atlas['shape'](*e) for e in es}
  try:r=build_carrier(Payload(11,Fraction(1),V,exact,tuple(es),()))
  except ValueError as err:
   assert str(err)=='opposites_ambiguous'
   print(w,disp,err)
   continue
  assert r.complex.tangent_rank==2 and r.baseline.flat and r.baseline.gauge_orbit_count==1
  assert len(r.complex.cycles)==121
  print(w,disp,'pass, 121 squares, rank 2, flat, reported gauge orbit count 1')
  passed.append(disp)
assert set(passed)=={(1,1),(0,1),(0,2),(0,3),(3,3)}
print('PASS: five survive removal of the two explicit minimum requirements')
