"""Exact R27 certificates. Requires SymPy and assertions enabled."""
from itertools import combinations,permutations,product
from collections import Counter
import sympy as s
if not __debug__: raise RuntimeError("Enable assertions")
I=s.I
V=range(4)
E=list(combinations(V,2))
Q=s.Matrix([[8,s.sqrt(3)*a,s.sqrt(5)*b] for a,b in product((1,I),(1,-1))]).T
v=Q*s.diag(1,-1,-1,1)
H=(v.H*v).expand()
R=H.applyfunc(s.re)
J=H.applyfunc(s.im)
assert R.eigenvals()=={0:1,6:1,20:1,262:1}
assert H*s.ones(4,1)==s.zeros(4,1)
print("Real part spectrum", sorted(R.eigenvals()))
print("Archive signed imaginary entries",tuple(J[i,j] for i,j in E))
# Coefficients in the first three independent columns; fourth is minus their sum.
C=s.eye(3).row_join(-s.ones(3,1))
C=C.row_join(s.Matrix.hstack(*[C[:,0]+C[:,j] for j in (1,2,3)]))
S=R[:3,:3]
K=J[:3,:3]
t=s.symbols("t",real=True)
G=C.T*(S+I*t*K)*C
assert G[:4,:4]==(R+I*t*J)
L=list(G.diagonal())
assert L==[72]*4+[20,6,262]
print("Seven squared lengths",L)
outer=s.Matrix.hstack(*[(C[:,j]*C[:,j].T/L[j]).reshape(9,1) for j in range(7)])
assert outer.rank()==6 and outer*s.Matrix([36]*4+[-10,-3,-131])==s.zeros(9,1)
print("Ray rank",C.rank(),"projector rank",outer.rank(),"projector relation verified")
a,b,c=s.symbols('a b c',real=True)
A=s.Matrix([[0,a,b],[-a,0,c],[-b,-c,0]])
assert s.expand((S+I*A).det()-S.det()+(s.Matrix([c,-b,a]).T*S*s.Matrix([c,-b,a]))[0])==0
ratio=s.factor((S+I*t*K).det()/S.det())
assert s.expand(ratio)==1-3*t**2/131
triples=0
for subset in combinations(range(7),3):
    base=C[:,subset].det()
    assert s.expand(G.extract(subset,subset).det()-base**2*S.det()*ratio)==0
    triples+=int(base!=0)
print("Independent triples",triples,"of 35. Determinant ratio",ratio)
for i,j in combinations(range(7),2):
    u=G[i,j]
    assert s.expand(u*u.conjugate()-s.re(u)**2-s.im(u)**2)==0
    assert s.expand(L[i]*L[j]-u*u.conjugate()).subs(t,1)>0
print("All 21 pairs remain distinct. Strict distance increases on weakening:",
      sum(1 for i,j in combinations(range(7),2) if s.im(G[i,j])!=0))
for i,j in E:
    k=4+((i^j)-1)
    signed=s.im(s.expand(G[i,j]*G[j,k]*G[k,i]))/(L[i]*L[j]*L[k])
    expected=(72**2-G[i,j]*G[j,i])*t*J[i,j]/(72**2*L[k])
    assert s.expand(signed-expected)==0
    if J[i,j]!=0:
        assert (s.diff(signed,t)*s.sign(J[i,j])).subs(t,1)>0
        print("Archive edge",i,j,s.factor(signed))
# All balanced orientations, including zeros. A sum of directed simple
# cycles supplies a positive weight on each active edge.
cycles=[p for m in (3,4) for p in permutations(V,m) if p[0]==min(p)]
counts=Counter()
for f in product((-1,0,1),repeat=6):
    D=s.zeros(4)
    for (i,j),z in zip(E,f):
        D[i,j]=z
        D[j,i]=-z
    if any(bool(1 in D.row(i))!=bool(-1 in D.row(i)) for i in V):continue
    Y=s.zeros(4)
    n=0
    for p in cycles:
        edges=list(zip(p,p[1:]+p[:1]))
        if all(D[i,j]==1 for i,j in edges):
            n+=1
            for i,j in edges:
                Y[i,j]+=1
                Y[j,i]-=1
    assert Y.applyfunc(s.sign)==D and Y*s.ones(4,1)==s.zeros(4,1)
    assert max(sum(map(abs,Y.row(i))) for i in V)<=9
    for i,j in E:
        assert 72**2-R[i,j]**2-3*Y[i,j]**2/4>0
    counts[sum(map(abs,f)),n]+=1
assert counts=={(0,0):1,(3,1):8,(4,1):6,(5,2):36,(6,3):24}
print("Patterns (edges, cycles)",sorted(counts.items()))
# The intersection basis has real metric diag(20,6,262).
M=C[:,4:7]
D=M.T*S*M
assert D==s.diag(20,6,262) and M.det()!=0
Z=M.T*A*M
delta=sum(Z[i,j]**2/(D[i,i]*D[j,j]) for i,j in combinations(range(3),2))
assert s.simplify((S+I*A).det()/S.det()+delta-1)==0
for subset in combinations(range(7),3):
    F=C[:,subset]
    assert s.expand((F.T*(S+I*A)*F).det()-F.det()**2*S.det()*(1-delta))==0
assert s.simplify(delta.subs({a:K[0,1],b:K[0,2],c:K[1,2]})-s.Rational(3,131))==0
print("Intersection overlap sum = common determinant deficit verified")
print("PASS")
