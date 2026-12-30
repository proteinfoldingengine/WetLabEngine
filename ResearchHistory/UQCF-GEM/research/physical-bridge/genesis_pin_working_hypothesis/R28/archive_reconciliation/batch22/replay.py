"""Fresh bounded coordinator diagnostics of X6-X9; not historical campaign or full inherited path conversion."""
import json
from itertools import combinations, permutations
from math import comb
def sets(P,n): return [frozenset(s) for s in combinations(sorted(P),n)]
def hit(E,K): return all(s&K for s in E)
def tau(E,P): return next(k for k in range(len(P)+1) if any(hit(E,K) for K in sets(P,k)))
def exact(E,P,q): return not any(hit(E,K) for K in sets(P,q-1)) and any(hit(E,K) for K in sets(P,q))
P=set(range(7)); T=frozenset(range(3));R=P-T;H=frozenset([0,1,3,4])
E13=[T]+sets(R,3)+[frozenset(T-{t}|{x}) for t in T for x in (3,4)]+[frozenset([0,5,6]),frozenset([1,5,6])]
assert len(E13)==13 and len(set(E13))==13 and hit(E13,H) and exact(E13,P,4)
assert tau([s for s in E13 if not s&T],R)==2
a=E13.index(frozenset(R-{3}));Q=E13[:];Q[a]|={2}
assert exact(Q,P,4) and tau([s for s in Q if not s&T],R)==1
U,V,W=set(range(3)),{3,4},{5,6}
E12=sets(U,3)+[frozenset(s|{x}) for A,B in [(U,V),(V,W),(W,U)] for s in sets(A,2) for x in sorted(B)]
assert len(E12)==12 and exact(E12,P,4)
E6=sets(set(range(6)),3)
assert len(E6)==20 and exact(E6,set(range(6)),4)
assert all(not exact(E6[:i]+E6[i+1:],set(range(6)),4) for i in range(20))
# Counting lower-bound arithmetic for all possible distributions at 7 or fewer extra slots.
f=lambda u: [6,3,1][u] if u<3 else 0
count=0
for a in range(8):
 for b in range(8-a):
  for c in range(8-a-b):
   for p in range(8-a-b-c):
    assert 2*p<sum(map(f,(a,b,c)))
    count+=1
def compact(E,P,h,q):
 H=next(K for K in sets(P,q) if hit(E,K))
 return [next(x for x in sets(s,h) if x&H) for s in E]
def guard(E,P,q,h):
 d={x:sum(x in s for s in E) for x in sorted(P)}
 x=max(d,key=d.get); idx=[i for i,s in enumerate(E) if x not in s]
 assert len(idx)<=len(E)*(len(P)-h)//len(P)
 assert not any(hit([E[i] for i in idx],K) for K in sets(P,q-2))
 return idx
def middle(A,C,P,h,q):
 A=compact(A,P,h,q);C=compact(C,P,h,q)
 assert exact(A,P,q) and exact(C,P,q)
 I=guard(A,P,q,h);J0=guard(C,P,q,h);N=len(A)*(len(P)-h)//len(P)
 outside=[j for j in range(len(A)) if j not in I]
 J=(outside+I)[:len(J0)]
 assert len(set(I)&set(J))<=1
 other=[j for j in range(len(A)) if j not in J];oldother=[j for j in range(len(A)) if j not in J0]
 Cp=[None]*len(A)
 for i,j in zip(J+other,J0+oldother):Cp[i]=C[j]
 cur=A[:]; steps=0;mx=q
 for i in [x for x in J if x not in I]+[x for x in J if x in I]+[x for x in range(len(A)) if x not in J]:
  for x in sorted(Cp[i]-cur[i]):
   cur[i]=cur[i]|{x};steps+=1;assert all(len(s)>=h for s in cur)
   v=tau(cur,P); assert q-1<=v<=len(P)-h+1;mx=max(mx,v)
  for x in sorted(cur[i]-Cp[i]):
   cur[i]=cur[i]-{x};steps+=1;assert all(len(s)>=h for s in cur)
   v=tau(cur,P); assert q-1<=v<=len(P)-h+1;mx=max(mx,v)
  assert len(cur[i])>=h
 assert cur==Cp and steps==sum(len(x^y) for x,y in zip(A,Cp))
 return dict(r=len(A),guard_sizes=[len(I),len(J)],overlap=len(set(I)&set(J)),steps=steps,preliminary_max=mx,N=N)
def relabel(E,p):return [frozenset(p[x] for x in s) for s in E]
cases=[]
for n in (12,13,15,17):
 A=E12 if n==12 else E13+[frozenset(P)]*(n-13)
 for perm in [(1,2,3,4,5,6,0),(6,5,4,3,2,1,0),(0,2,1,3,5,6,4)]:
  C=list(reversed(relabel(A,perm)))
  cases.append(middle(A,C,P,3,4))
# Strict equality-core replacement: all D subsets of a fixed H0 complement;
# by symmetry one H0 suffices for each (h,t). F uses fresh labels to fill floor.
replacements=[]
for h in (2,3,4):
 for t in (2,3,4):
  S=set(range(h+t-1));H0=set(range(t));B=comb(len(S),h);core=sets(S,h)
  checked=0
  for d in range(h):
   for D in sets(S-H0,d):
    F=frozenset(D|set(range(len(S),len(S)+h-d)));Q=S|F
    candidates=[s for s in core if D<=s]
    for U,V in combinations(candidates,2):
     guard2=[s for s in core if s not in (U,V)]+[F]
     assert len(guard2)==B-1 and not any(hit(guard2,K) for K in sets(Q,t-1))
     checked+=1
  replacements.append(dict(h=h,t=t,B=B,replacements=checked))
# Additional h=1 negative control: t singleton roots remain necessary.
assert tau([frozenset([x]) for x in range(3)],set(range(3)))==3
print(json.dumps(dict(X6=dict(six_label_roots=20,seven_label_cyclic_roots=12,qualified_roots=13,subthreshold_count_distributions=count,guard_removal_and_restore=True),X7_X8_preliminary=cases,X9_replacements=replacements,failures=0),indent=2,sort_keys=True))
