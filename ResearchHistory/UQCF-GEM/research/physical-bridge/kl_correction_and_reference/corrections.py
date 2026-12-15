"""Exhaust all one-column choices, compose independent columns, verify cover bounds."""
from envdata import *
from functools import lru_cache,reduce
from operator import or_
from math import factorial
assert all(not bad(v) for v in set(cols))
@lru_cache(None)
def paths(c):
 moves=bad(c)
 if not moves:return Counter({c:1})
 out=Counter()
 for i in moves:
  z=c^(1<<i)
  assert z and sum((c>>j&1)!=(c>>i&1) for j in N[i])>2
  out+=paths(z)
 return out
def classify(c):
 n=Counter()
 for i in bits(c):
  h=c^(1<<i); ends=paths(h)
  if not bad(h):label='already stable'
  elif len(ends)>1:label='different endpoints'
  elif c in ends:label='restoration'
  else:
   e,=ends
   assert e&~c==0 and (e^c).bit_count()==4
   label='further losses'
  n[label]+=1
 return n
profile=classify(cols[0])
# Original 25-holder shapes are translates and signed coordinate permutations
# of one representative. Verify the result on every distinct support.
assert all(classify(c)==profile for c in set(cols))
print('Single loss by holder of each original 25-set:',sorted(profile.items()))
print('Over 24200 possible first losses:',sorted((k,v*968) for k,v in profile.items()))
def testcycle(c,q):
 d=c^mask(q)
 assert all((c&M[i]).bit_count()==(mask(q)&M[i]).bit_count()==2 for i in q)
 assert d.bit_count()==21 and not bad(d)
 for seed in q:
  start=c^(1<<seed)
  assert paths(start)=={d:4}
 # Every possible remaining path fragment, including singleton and empty.
 for n in range(4):
  for z in combinations(q,n):
   h=d|mask(z)
   assert set(bad(h))=={j for j in z if (h&M[j]).bit_count()<2}
   assert all(h>>j&1 for j in bad(h))
   if z:assert bad(h)
for s in V:
 for a in (0,1):
  for c in edits(s,a):testcycle(c,Q(s))
print('Each selected square: 4 orders of 3 further withdrawals per seed, same 21-holder terminal')
print('Three sources, 12 independent changed leaves: strict schedules',4**12*factorial(36)//6**12)
print('Expanded family of distinguishable choices of the initial missing corners',4**12)
# Verify all eleven translated covers keep the full union at the worst deletion.
lines={tuple(sorted(add(i,j) for i in p.C)) for j in V}
assert len(lines)==11
hist=Counter()
for t in classes:
 finals=[]
 for a in (0,1):
  w=rows.copy()
  targets=set()
  for s in t:
   for l in arms[a]:
    x=leaf(l,s);targets.add(cols[x])
    for i in Q(s):
     assert w[i]>>x&1
     w[i]^=1<<x
  assert len(targets)==12
  touched=[i for i in V if w[i]!=rows[i]]
  assert len(touched)<=12
  hist[len(touched)]+=1
  assert all(reduce(or_,(w[i] for i in h)).bit_count()==968 for h in lines)
  finals.append(w)
 a,b=finals
 assert all(a[i].bit_count()==b[i].bit_count() for i in V)
 assert all((a[i]^a[j]).bit_count()==(b[i]^b[j]).bit_count() for i in touched for j in V)
print('Rows touched by arm and class',sorted(hist.items()))
print('All 11 translated covers survive all 4760 terminals. Paired terminal work agrees.')
# Stock receipt for the last move under two different access assumptions.
c=cols[40];q=Q(0);assert all(c>>i&1 for i in q)
w=rows.copy()
def receive(g,i):
 return atomic.atomic(p.PARENTS,[p.view(1|(w[j]<<1)) for j in g],g.index(i),41)
for i in (0,111,120,99):
 if i:
  assert i in bad(c)
  local=[i,*sorted(N[i])]
  try:r=receive(local,i)
  except ValueError as e:
   assert i==99 and str(e)=='same union'
   print('Local family rejects last removal at 99:',str(e))
  else:assert i!=99
 j=next(j for j in bits(c) if j not in q)
 r=receive([i,j],i)
 assert not r['trigger']
 w[i]=sum(1<<(x-1) for x in r['after'][0] if x)
 c^=1<<i
 assert c==mask([j for j in V if w[j]>>40&1])
assert c.bit_count()==21 and not bad(c)
# An unrelated legal withdrawal can leave the original failure untouched.
def other_step():
 a=rows.copy()
 a[0]^=1<<40
 j=next(j for j in V if j!=1 and a[j]&a[1]&~(1<<40))
 l=next(bits(a[j]&a[1]&~(1<<40)))
 record=atomic.atomic(p.PARENTS,[p.view(1|(a[k]<<1)) for k in (1,j)],0,l+1)
 a[1]=sum(1<<(x-1) for x in record['after'][0] if x)
 assert bad(mask([k for k in V if a[k]>>40&1]))==(111,120)
 print('Unrelated legal move after loss of 41: chart 1 loses',l+1,'and both defects at 41 remain')
other_step()
print('Stock two-row certificates with surviving outside holder accepted; terminal 21 holders')
print('PASS')
