"""Stock carrier checks, separate interpreter from symmetry.py."""
from inputs import atlas,base,runpy
from carriers import build_carrier
from projection import Payload
from fractions import Fraction
from collections import Counter
from itertools import combinations
o=runpy.run_path(str(base/'classes.py'))
V=atlas['charts']; rows=atlas['rows']
pairs=list(combinations(V,2))
lookup={k:Fraction(k) for k in range(0,3873,4)}
def carrier(w,links=None):
 W=tuple(tuple(lookup[4*(x^y).bit_count()] for y in w) for x in w)
 if links is None:
  m=min(W[i][j] for i,j in pairs)
  links=tuple((i,j) for i,j in pairs if W[i][j]==m)
 try:return build_carrier(Payload(11,Fraction(1),V,W,links,())).receipt
 except ValueError as e:return str(e)
def world(t,a):
 w=rows.copy()
 for s in t:w[s]^=sum(1<<o['leaf'](l,s) for l in o['arms'][a])
 return w
orig=carrier(rows)
assert dict(orig)['flat']
print('Intact atlas',orig)
for d in range(1,6):
 for disp in [(0,d),(d,d)]:
  if disp==(1,1):continue
  assert carrier(rows,tuple((i,j) for i,j in pairs if atlas['shape'](i,j)==disp))=='neighbor_work_not_minimum'
print('9 of 9 alternative symmetric graphs rejected by stock minimum check')
reasons=Counter()
for t in o['classes']:
 a,b=world(t,0),world(t,1)
 assert all((a[i]^a[j]).bit_count()==(b[i]^b[j]).bit_count() for i in t for j in V)
 reasons[carrier(a)]+=1
print('Post-withdrawal work tables, checked equal for both arms',dict(reasons))
assert reasons=={'degree_not_four':2380}
