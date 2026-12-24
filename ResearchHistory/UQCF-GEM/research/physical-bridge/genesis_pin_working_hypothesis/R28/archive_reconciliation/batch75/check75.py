"""Run with Python 3.8+ and adjacent batch74/events.txt. Do not use -O."""
from itertools import combinations
from pathlib import Path
from collections import Counter
events=[tuple(map(int,s.split())) for s in (Path(__file__).resolve().parents[1]/'batch74/events.txt').read_text().splitlines()]
I=range(380)
assert len(events)==380 and all(len(p)==4 for p in events)
P=[(x,y) for t,x,y,z in events]
assert len(set(P))==380
r2=min((x-u)**2+(y-v)**2 for (x,y),(u,v) in combinations(P,2))
# f(p) = sum z_i max(0,1 - 9 ||p-P_i||^2 / r2)
# At each sample all off-diagonal numerators are nonpositive.
def height(p):
    x,y=p
    h=sum(z*max(0,r2-9*((x-u)**2+(y-v)**2)) for t,u,v,z in events)
    assert h%r2==0
    return h//r2
H=list(map(height,P))
assert H==[p[3] for p in events]
C=set()
for i,j in combinations(I,2):
    t,x,y,z=events[i]
    s,u,v,w=events[j]
    assert s>t
    a=4*(s-t)**2
    b=(x-u)**2+(y-v)**2+(z-w)**2
    assert a!=b and b==(x-u)**2+(y-v)**2+(H[i]-H[j])**2
    if a>b:C.add((i,j))
assert len(C)==34825
print('380 distinct projections, 72010 exact chord matches, 34825 relations, no ties')
certs=[
([286,273,260,256,229],[192,149,140,111,180,212,189,204,171,200]),
([266,282,307,323,332],[161,238,172,195,182,126,147,170,210,152])]
def check(T,W):
    S=set(T+W)
    E={(w,t) for w,pair in zip(W,combinations(T,2)) for t in pair}
    assert len(S)==15 and len(E)==20
    assert {(i,j) for i in S for j in S if (i,j) in C}==E
    return S
A,B=[check(*c) for c in certs]
assert A.isdisjoint(B)
hist=Counter()
for i in I:
    survivors=[check(*c) for c in certs if i not in set(c[0]+c[1])]
    assert survivors and all(i not in s for s in survivors)
    hist[len(survivors)]+=1
assert hist=={1:30,2:350}
print('380/380 deletions certified, 30 retain one listed pattern, 350 retain both')
# In the relaxed model requiring only positive relations, put x=i,t=i,c=2.
assert all(j-i<2*(j-i) for i,j in C)
print('positive-only line adds',72010-len(C),'relations')
