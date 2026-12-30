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
def distances(N,s):
 d={s:0};q=[s]
 for x in q:
  for y in N[x]:
   if y not in d:d[y]=d[x]+1;q.append(y)
 return d
# The test itself takes H alone. G and S are used to score it.
C=candidates(H)
M={(x,y) for x in S for y in G[x]&S if x<y}
check(len(V)==2976 and len(S)==192 and len(C)==96 and C==M)
check(len({v for e in C for v in e})==192)
check(not candidates(G))
print("vertices, H edges, H nonedges",len(V),sum(map(len,H.values()))//2,len(V)*(len(V)-1)//2-sum(map(len,H.values()))//2)
print("candidates in H, G",len(C),len(candidates(G)))
# Independent check of the combined effect for all unordered pairs.
delta=Counter()
for s in V:
 d=distances(H,s);e=distances(G,s)
 check(len(d)==len(e)==len(V))
 for t in V:
  if s<t:
   if (s,t) in C:check((d[t],e[t])==(3,1))
   else:check(d[t]==e[t])
   delta[d[t]-e[t]]+=1
print("unordered distances by decrease",sorted(delta.items()))
print("subsets",2**len(C))
