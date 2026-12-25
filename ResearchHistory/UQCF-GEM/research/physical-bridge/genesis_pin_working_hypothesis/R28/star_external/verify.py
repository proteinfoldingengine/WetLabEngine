from itertools import product
from collections import Counter
V={s for s in product(range(1,16),repeat=4) if all(any(not x&h for x in s) for h in (3,5,6,9,10,12))}
N={s:{s[:i]+(s[i]^j,)+s[i+1:] for i in range(4) for j in (1,2,4,8)}&V for s in V}
def dist(s):
 d={s:0};q=[s]
 for x in q:
  for y in N[x]:
   if y not in d:d[y]=d[x]+1;q.append(y)
 return d

def require(test):
 if not test: raise ValueError("failed check")
def two(x):
 return set.union(*(N[t] for t in N[x]))-{x}-N[x]
W={x for x in V if len(N[x])==7 and len(two(x))==21}
require(len(V)==2976 and len(W)==192 and all(len(N[x]&W)==1 for x in W))
pairs={frozenset([x,*N[x]&W]) for x in W}
require(len(pairs)==96)
def shell(d,k):return sum(v==k for v in d.values())
def near(d,p):return min(d[x] for x in p)
def shape(x):return sorted(r.bit_count() for r in x)
stats=Counter()
for pair in pairs:
 a,b=sorted(pair,key=lambda x:len(two(x)&W))
 D,E=dist(a),dist(b)
 require(len(D)==len(E)==len(V))
 require(shape(a)==[1,1,1,3] and shape(b)==[1,1,1,4])
 require((shell(D,3),shell(E,3))==(48,46))
 other=pairs-{pair}
 counts=Counter((near(D,p),near(E,p)) for p in other)
 require(min(i for i,j in counts)==3 and min(j for i,j in counts)==2)
 require(counts[3,2]==3 and sum(n for (i,j),n in counts.items() if i==3)==3)
 diff=Counter(near(D,p)-near(E,p) for p in other)
 require(diff=={-1:54,1:36,0:5})
 require(all(D[x]==min(D[y]+1 for y in N[x]) for x in V-{a}))
 require(all(E[x]==min(E[y]+1 for y in N[x]) for x in V-{b}))
 stats.update(diff)
print("vertices, selected, pairs",len(V),len(W),len(pairs))
print("ordered source-target pairs by distance difference",sorted(stats.items()))
print("nearest distinct pairs at distances (3,2)",3*len(pairs))
