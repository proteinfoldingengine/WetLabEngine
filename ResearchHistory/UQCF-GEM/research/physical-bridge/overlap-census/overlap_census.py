"""Exact extension of PR 418. Place overlap_rigidity.py beside this script."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"overlap-rigidity"))
from overlap_rigidity import rs,pairs,rigid,comps,Matrix,eye,I,trace,combinations,simplify
from collections import Counter
from itertools import product
def offset(a,b,c,d,e,f,g,h):
    return Matrix([[g+h,a+I*b,c+I*d],[a-I*b,h-g,e+I*f],[c-I*d,e-I*f,-2*h]])/10**6
def clean(A):return A.applyfunc(simplify)
H=offset(-84,95,89,6,28,45,19,-65)
J=Matrix.diag(1,1,-1)
witness={
(1,2,5,6):offset(-238,118,0,0,0,0,0,-165),
(1,4,5,6):H,
(2,3,5,6):J*H*J,
(3,4,5,6):offset(-24,72,0,0,0,0,0,-50)}
for s,h in witness.items():
    assert trace(h)==0 and h.H==h and h!=0*h
    for i in s:
        t=clean(rs[i]+h)
        assert all(t[:k,:k].det().simplify()>0 for k in [1,2,3]),(s,i,t.det().simplify())
for s,b in [((1,3,5),I),((2,4,6),-I)]:
    v=Matrix([1,0,b])
    h=(Matrix.diag(0,1,0)-v*v.H/2)/3
    assert trace(h)==0 and h.H==h and h!=0*h
    for i in s:
        t=clean(rs[i]+h)
        assert clean(t*t)==t and trace(t)==1
    witness[s]=h
def fixed(s):return any(set(t)<=set(s) for t in rigid)
for n in range(1,7):
    groups=list(combinations(rs,n))
    for s in groups:
        flex=any(set(s)<=set(t) for t in witness)
        assert fixed(s)!=flex
    print('Size',n,'fixed',sum(map(fixed,groups)),'flexible',sum(not fixed(s) for s in groups))
triples=list(combinations(rs,3))
flex=[t for t in triples if not fixed(t)]
for group in [product(rigid,flex),combinations(flex,2)]:
    print('Overlap size and rigid union:',sorted(Counter((len(set(a)&set(b)),fixed(set(a)|set(b))) for a,b in group if set(a)&set(b)).items()))
counts=Counter()
for k in range(16):
    for edges in combinations(pairs,k):
        components=comps(edges)
        if all(map(fixed,components)):
            counts[k]+=1
            if not any(sum(set(e)<=set(t) for e in edges)>=2 for t in rigid):
                counts['indirect']+=1
print('Fixed graphs by edge count:',[(k,counts[k]) for k in range(16)])
print('Fixed graphs',sum(counts[k] for k in range(16)),'of',2**len(pairs))
print('Fixed with no directly fixed two-edge triple',counts['indirect'])
from math import comb
from itertools import permutations
def graphs(n):return 2**comb(n,2)
c={}
for n in range(1,7):
    c[n]=graphs(n)-sum(comb(n-1,k-1)*c[k]*graphs(n-k) for k in range(1,n))
splits=[(a,b) for a,b in combinations(rigid,2) if set(a).isdisjoint(b)]
assert len(splits)==1
assert c[6]+len(splits)*c[3]**2==sum(counts[k] for k in range(16))==26720
assert counts['indirect']==864
print('Connected:',c[6],'Disconnected:',splits,c[3]**2)
print('Indirect path:',next(p for p in permutations(rs) if all(not fixed(p[i:i+3]) for i in range(4))))
print('PASS')
