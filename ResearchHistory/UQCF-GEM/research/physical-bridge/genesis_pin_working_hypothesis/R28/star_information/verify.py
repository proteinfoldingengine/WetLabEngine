from itertools import product,combinations
from collections import Counter
V={s for s in product(range(1,16),repeat=4) if all(any(not x&h for x in s) for h in (3,5,6,9,10,12))}
G={s:{s[:i]+(s[i]^j,)+s[i+1:] for i in range(4) for j in (1,2,4,8)}&V for s in V}
def selected(N,k):
 return {x for x in N if len(N[x])==k and len(set.union(*(N[z] for z in N[x]))-N[x]-{x})==21}
S=selected(G,7)
H={x:G[x]-S if x in S else G[x].copy() for x in V}
def candidates(N):
 close={x:set.union(*(N[t] for t in N[x]))|N[x]|{x} for x in N}
 return {(x,y) for x in N for y in set.intersection(*(close[t] for t in N[x]))-N[x]-{x} if x<y and N[y]<=close[x]}

def check(t):
 if not t: raise ValueError("failed check")
from random import Random
def edges(N):
 return {frozenset((x,y)) for x in N for y in N[x] if x<y}
def shell(N):
 return {x for x in N if len(set.union(*(N[z] for z in N[x]))-N[x]-{x})==21}
def flip(N,links):
 R={x:set(t) for x,t in N.items()}
 for x,y in links:
  R[x]^={y}
  R[y]^={x}
 return R
def decode(N):
 W=shell(N)
 observed={e for e in edges(N) if e<=W}
 base=flip(N,observed)
 pairs={frozenset(p) for p in candidates(base)}
 return base,pairs,observed
def complement(N):
 return flip(N,decode(N)[1])
M=edges(G)-edges(H)
check(len(M)==96 and shell(H)==shell(G)==S and len(S)==192)
check({e for e in edges(G) if e<=S}==M)
check(decode(H)==(H,M,set()) and decode(G)==(H,M,M))
check(complement(G)==H and complement(H)==G)
print("vertices, selected, pairs, edges H/G",len(V),len(S),len(M),len(edges(H)),len(edges(G)))
rng=Random(19296)
order=sorted(M,key=lambda p:sorted(p))
rng.shuffle(order)
anon=list(range(len(V)))
rng.shuffle(anon)
perm=dict(zip(sorted(V),anon))
def rename(N):
 return {perm[x]:{perm[y] for y in N[x]} for x in N}
for k in range(97):
 A=set(order[:k])
 N=flip(H,A)
 check(decode(N)==(H,M,A))
 R=complement(N)
 check(R==flip(H,M-A))
 check(complement(R)==N)
 check(complement(rename(N))==rename(R))
print("one nested sample per size, inverse and anonymous relabeling",97)
print("same unmarked base after erasing occupied pairs",decode(G)[0]==decode(H)[0])
print("number of labelled occupancy patterns",2**96)
