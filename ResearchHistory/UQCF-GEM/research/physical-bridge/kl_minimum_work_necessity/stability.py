"""Exact certificates for the nonnegative fixed-weight stability bound."""
from inputs import atlas,base,runpy
from collections import Counter,defaultdict
from itertools import combinations
from fractions import Fraction
o=runpy.run_path(str(base/'classes.py'))
R=atlas['rows']; V=atlas['charts']; N=atlas['near']; W=atlas['work']
ALL=(1<<968)-1
def fails(row,neighbors):
 # Boolean majority, ties allowed. No floating point comparisons.
 a,b,c,d=neighbors
 low=(a|b)&(c|d) | (a&b) | (c&d)  # at least two
 high=((a&b)&(c|d)) | ((a|b)&(c&d)) # at least three
 return (row&~low) | (high&~row)
for i in V:
 n=sorted(N[i])
 assert len(n)==4 and not fails(R[i],[R[j] for j in n])
 groups=defaultdict(int)
 for l,c in enumerate(o['cols']):
  pair=tuple(j for j in n if c>>j&1)
  if len(pair)==2:groups[pair]|=1<<l
 assert len(groups)==6
 held=[]
 for pair,mask in groups.items():
  others=tuple(sorted(N[i]-set(pair)))
  if mask&R[i]:
   assert not mask&~R[i] and mask.bit_count()==40
   assert groups[others]&R[i]
   held.append(mask)
  else:
   assert mask.bit_count()==24 and not groups[others]&R[i]
 assert len(held)==4
 for j in V:
  if j==i or j in N[i]:continue
  hits=sorted((v&R[j]).bit_count() for v in held)
  assert hits==[0,0,0,40] or max(hits)<=16 and sum(hits)<=48
 # An equal mixture on just one opposite pair reaches the lower bound.
 opposite=next(p for p,m in groups.items() if not m&R[i])
 x,y=[R[j] for j in opposite]
 assert ((R[i]&~(x|y))|(~R[i]&x&y)).bit_count()==24
bound=Fraction(48,40)+Fraction(16,40)*Fraction(23,17)
assert bound<2
print('121 rows certified. Four held pair groups of 40 and two absent pair groups of 24 each.')
print('Off-neighbor contribution bound after up to 23 exclusions:',bound,'< 2')
print('Full four-neighbor rule has 0 strict violations. Opposite-pair alternative attains 24.')
hist=Counter();directions=Counter();examples=[]
for t in o['classes']:
 for a in (0,1):
  w=R.copy()
  edits={}
  for s in t:
   for l in o['arms'][a]:
    q=o['leaf'](l,s)
    assert q not in edits and w[s]>>q&1
    edits[q]=s; w[s]^=1<<q
  assert len(edits)==12
  candidates=set(t).union(*(N[s] for s in t))
  assert all(not (N[j]&set(t)) for j in set(V)-candidates)
  per=Counter()
  for j in candidates:
   bad=fails(w[j],[w[k] for k in N[j]])
   assert not bad&~w[j]
   if bad:per[j]=bad.bit_count()
   while bad:
    q=(bad&-bad).bit_length()-1;bad&=bad-1
    s=edits[q]
    assert j in N[s]
    cost=4*(w[j]^w[s]).bit_count()
    directions[cost]+=1
    if t==(0,1,66) and a==0 and s==0:examples.append((s,j,q+1,cost))
  assert sum(per.values())==24 and max(per.values())<=8
  hist[max(per.values())]+=1
print('Each of 4760 preparations: 12 edited columns, 24 strict violations, all held.')
print('Maximum violations on any one chart per preparation:',sorted(hist.items()))
print('Work on source-to-affected pairs, counting violations:',sorted(directions.items()))
print('Example (source, affected chart, one-based leaf, work):',sorted(examples))
assert min(directions)>688
print('PASS')
