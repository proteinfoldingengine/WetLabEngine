"""Exact checks of examples. Python 3 + SymPy. General theorem in companion note."""
from sympy import Matrix, Rational as Q, eye, I, zeros
from itertools import combinations

def state(x,y,z):
    r=Matrix([[1+z,x-I*y],[x+I*y,1-z]])/2
    assert r==r.H and r.trace()==1 and r.det()>=0
    return r

def patterns(rs):
    n=len(rs)
    kernels=[v for r in rs for v in r.nullspace()]
    common=2-Matrix.hstack(*kernels).rank() if kernels else 2
    ranks={s:sum((r for j,r in enumerate(rs) if s>>j&1),zeros(2)).rank()
           for s in range(1<<n)}
    possible={frozenset(j+1 for j in range(n) if not s>>j&1)
              for s in range((1<<n)-1)
              if all(ranks[s|1<<j]>ranks[s] for j in range(n) if not s>>j&1)}
    mins={m for m in possible if not any(t<m for t in possible)}
    return common,sorted(tuple(sorted(m)) for m in mins)

def compare(a,b):
    assert len(a)==len(b)
    for i,j in combinations(range(len(a)),2):
        assert a[i]-a[j]==b[i]-b[j]!=zeros(2)
    print('common dimension and minima',patterns(a),'->',patterns(b))
    return patterns(a),patterns(b)

x,z=Q(3,5),Q(4,5)
v=[(x,0,z),(-x,0,z),(0,x,0),(0,-x,0),(x*x,x*z,0)]
a=[state(*p) for p in v]
b=[state(u,w,h-z) for u,w,h in v]
p,q=compare(a,b)
assert p==(0,[(1,3,4,5),(2,3,4,5)])
assert q==(0,[(1,2,3,4),(1,2,3,5),(1,2,4,5)])
assert not set(p[1])&set(q[1])
assert Matrix.hstack(*[Matrix(r-a[0]).reshape(4,1) for r in a[1:]]).rank()==3
# Label-sensitive three-state minimum
v3=[(x,0,z),(-z,0,x),(0,x,Q(2,5))]
p,q=compare([state(*p) for p in v3],[state(u,w,h-2*x) for u,w,h in v3])
assert p==(0,[(1,3),(2,3)]) and q==(0,[(1,2),(1,3)])
X=Matrix([[0,1],[1,0]])
def channel(ks,rs):
    assert sum((k.H*k for k in ks),zeros(2))==eye(2)
    return [sum((k*r*k.H for k in ks),zeros(2)) for r in rs]
p,q=compare(a[:2],channel([(eye(2)+X)/2,(eye(2)-X)/2],a[:2]))
assert p==(0,[(1,),(2,)]) and q==(2,[(1,2)])
p,q=compare(a[:2],channel([X],a[:2]))
assert p==q==(0,[(1,),(2,)])
# Nonunitary example with zero output intersection, singular difference span.
# Append a zero coordinate and send it to the first basis vector.
from sympy import diag
r3=[diag(r,0) for r in a[:2]]
ks=[diag(X,0),Matrix([[0,0,1],[0,0,0],[0,0,0]])]
assert sum((k.H*k for k in ks),zeros(3))==eye(3)
R=diag(1,1,0)
for k in ks:
    M=R*k*R
    for r in r3:
        s=sum((j*r*j.H for j in ks),zeros(3))
        assert k*r==s*M
print('PASS')
