"""Receipt-access check, next to kl_correction_and_reference/."""
import sys
from pathlib import Path
base=Path(sys.argv.pop(1)) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/'kl_correction_and_reference'
sys.path.insert(0,str(base))
from envdata import *
# Sources, expanded independent seed chosen per column, with one varying corner.
T=(0,1,66)
chosen={leaf(l,s)+1:s for s in T for l in arms[0]}
assert len(chosen)==12 and chosen[41]==chosen[454]==0
assert 49 not in set().union(*(Q(s) for s in T))
def row(v): return p.view(1|(v<<1))
def withdraw(w,c,l,i):
 j=49 if l==454 and i==0 else min(set(bits(c[l-1]))-Q(chosen[l]))
 d=atomic.atomic(p.PARENTS,[row(w[i]),row(w[j])],0,l)
 assert not d['trigger']
 c[l-1]^=1<<i
 w[i]^=1<<(l-1)
 assert row(w[i])==tuple(d['after'][0])
 return tuple(d['after'][0])
def later(w,h):
 try:d=atomic.atomic(p.PARENTS,[row(w[49]),h],0,41)
 except ValueError as e:
  if str(e)!='same union':raise
  return None
 assert not d['trigger']
 return len(d['after'][0])-1
def run(first,seed):
 w=rows.copy(); c=cols.copy()
 for l,s in chosen.items():
  withdraw(w,c,l,{41:seed,454:111}.get(l,s))
 assert 0 in bad(c[453])
 archive=None; log=set()
 order=([454,41] if first else [41,454])+sorted(set(chosen)-{41,454})
 n=0
 # Make each deletion only on strict violations. Select by the same chart
 # priority in both histories. These choices are supplied, not generated.
 for l in order:
  while candidates:=bad(c[l-1]):
   i=min(candidates)
   assert c[l-1]>>i&1
   h=withdraw(w,c,l,i)
   log.add((i,l))
   if i==0 and l==454:archive=h
   n+=1
 assert len(log)==36
 recovered={}
 for l,s in chosen.items():
  start,=Q(s)-{i for i,k in log if k==l}
  recovered[l]=start
 assert recovered=={**chosen,41:seed,454:111}
 assert n==36 and not any(map(bad,c)) and w==redraw(c)
 assert archive is not None and 41 in row(w[49]) and later(w,row(w[0])) is None
 answer=later(w,archive)
 assert answer==(199 if first and seed==111 else None)
 print('454 first' if first else '41 first','seed',seed,'receipt contains 41',41 in archive,'later result',answer if answer else 'same union')
 return w,archive
v=[run(first,seed) for first in [True,False] for seed in [0,111]]
assert all(w==v[0][0] for w,h in v)
assert set(v[0][1])^set(v[1][1])=={41} and v[2][1]==v[3][1]
print('Same 121 terminal rows. Current chart 0 alone never authorizes this later withdrawal.')
print('All 12 initial missing corners recoverable from the 36 unordered addressed corrective edits.')
print('PASS')
