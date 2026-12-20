"""Exact finite certificates for R27 closure. SymPy, assertions enabled."""
from itertools import combinations,permutations,product
from collections import Counter
import contextlib,io
import sympy as s
if not __debug__:
    raise RuntimeError("Enable assertions")
with contextlib.redirect_stdout(io.StringIO()):
    from completion_overlap import W,E,V,analyze,jac,sig
R=s.Rational
assert all(W[i^h,j^h]==W[i,j] for i,j in E for h in V)
for u,v in product((-1,1),repeat=2):
    x=s.Matrix([1,u,v,u*v])
    lam=(W*x)[0]
    assert s.expand(W*x-lam*x)==s.zeros(4,1) and lam>0
    print("Positive eigenvalue",lam)
# Schur complement lower bounds on the real parts in positive star gauge.
D=W[1:,1:]-W[1:,0]*W[0,1:]/72
assert D[0,1]<0
for i,j,m in [(1,2,58),(1,3,68),(2,3,61)]:
    t=W[0,i]*W[0,j]/72
    lower=s.simplify((W[i,j]**2+t**2-D[i-1,i-1]*D[j-1,j-1])/(2*t))
    assert lower>m
    print("Strict lower certificate",i,j,lower,">",m)
assert (68-W[0,1]*W[0,3]/72)/D[0,0]>R(9,10)
assert (61-W[0,2]*W[0,3]/72)/D[1,1]>R(3,4)
assert W[1,2]+58>117 and 2*W[1,3]<140 and 2*W[2,3]==124
assert R(9,10)/124+R(3,4)/140-1/R(117)>0
print("No-isolation inequalities passed")
def arrow(t,i,j):
    return t[E.index((i,j))] if i<j else -arrow(t,j,i)
def loops(t):
    return [p for p in [(0,)+v for v in permutations((1,2,3))]
            if all(arrow(t,p[i-1],p[i])==1 for i in V)]
def local(t,p):
    # At each vertex, can the previous or the next edge be deduced?
    side=[arrow(t,p[i],p[(i+2)%4]) for i in V]
    return all(z<=0 for z in side) or all(z>=0 for z in side)
counts=Counter()
for t in product((-1,0,1),repeat=6):
    if not any(t) or analyze(t) is None:
        continue
    n=sum(map(abs,t))
    if n==3:
        assert not loops(t)
        continue
    P=loops(t)
    triangles=[p for p in permutations(V,3) if p[0]==min(p)
               and all(arrow(t,p[i-1],p[i])==1 for i in range(3))]
    assert len(P)<=1 and (P or (n==5 and len(triangles)==2))
    cycles=P+triangles
    incidence=s.Matrix([[int(i in p and p[(p.index(i)+1)%len(p)]==j) -
                         int(j in p and p[(p.index(j)+1)%len(p)]==i)
                         for p in cycles] for i,j in E])
    assert len(cycles)==incidence.rank()==n-3
    assert all(any(row[k] and sum(map(abs,row))==1 for row in incidence.tolist())
               for k in range(len(cycles)))
    covered={tuple(sorted((p[i-1],p[i]))) for p in cycles for i in range(len(p))}
    assert covered=={e for e,s in zip(E,t) if s}
    assert any(local(t,p) for p in P)==(n==4)
    for p in triangles:
        k=next(iter(set(V)-set(p)))
        assert {arrow(t,i,k) for i in p}>={-1,1}
    counts[n,len(P)]+=1
assert counts=={(4,1):6,(5,1):24,(5,0):12,(6,1):24}
print("Balanced spanning patterns by (active edges, four-cycles)",counts)
assert loops(sig)==[(0,3,1,2)] and jac.det()!=0
for a,b in product((-1,1),repeat=2):
    t=(a,*sig[1:5],b)
    assert loops(t)==loops(sig) and analyze(t)==(3,2)
print("Archive and open six-edge controls passed")
# Three rank-three positive semidefinite Gram constructions in paired ordering.
for a,b,c in [(62,s.sqrt(4770),s.sqrt(3490)),(s.sqrt(4770),62,s.sqrt(3490)),
              (s.sqrt(3490),s.sqrt(4770),62)]:
    a,b,c=map(s.sympify,(a,b,c))
    h=72-a
    x=s.radsimp((-h-(b*b-c*c)/h)/2)
    y=s.expand(-h-x)
    t2=s.expand(b*b-x*x)
    assert t2>0 and s.expand(y*y+t2-c*c)==0
    # Block on the pair differences has positive diagonal and determinant.
    det=s.expand((72+a)**2-(x-y)**2-4*t2)
    assert det==2*(72**2+a*a-b*b-c*c)>0
    Z=s.symbols("Z",real=True)
    p=x+s.I*Z
    q=y-s.I*Z
    M=s.Matrix([[72,-a,p,q],[-a,72,q,p],[s.conjugate(p),s.conjugate(q),72,-a],
                [s.conjugate(q),s.conjugate(p),-a,72]])
    U=s.Matrix([[1,0,1,0],[1,0,-1,0],[0,1,0,1],[0,1,0,-1]])
    K=s.diag(s.Matrix([[h,-h],[-h,h]]),s.Matrix([[72+a,p-q],[s.conjugate(p-q),72+a]]))
    assert s.expand(U.T*M*U/2-K)==s.zeros(4)
    assert s.expand(M*s.ones(4,1))==s.zeros(4,1)
    assert all(s.simplify(s.im(s.expand(M[i,j]*M[j,k]*M[k,i])).subs(Z,1))!=0
               for i,j,k in combinations(V,3))
    print("Omitted squared level",a*a,"t squared",t2,"difference block det",det)

# Diamond witness, Taylor bounds in radians for 0<=p<=.02, -.01<=t<=0.
a,b,c=s.sqrt(3490),s.sqrt(4770),s.Integer(62)
D=72**2-a*a
u,v=R(1,100),R(1,50)
A=72*b*c
# Both partial derivatives of F positive, F(-u,v)<0.
assert A*(1-v*v/2)>a*b*b>a*c*c
assert A*u-a*b*b*(v-v**3/6)+a*c*c*u<0
diag=72-(72*(b*b+c*c)-2*a*b*c)/D
off=a-(2*A-a*(b*b+c*c))/D
assert 4<diag-2*a*b*c*v*v/(2*D)<diag<R(4542,1000)
assert off+A*v*v/(2*D)<-4
L=v*v/2-v**4/24
assert diag-2*a*b*c*L/D<R(4483,1000)
assert off+(A*v*v/2-a*b*b*L)/D<-R(4515,1000)
assert 4542*4483<4515**2
# Schur formulas via independent symbols for exponentials.
r,z=s.symbols("r z",nonzero=True)
B=s.Matrix([[b,c*r],[c,b/z]])
BH=s.Matrix([[b,c],[c/r,b*z]])
T=s.Matrix([[72,a],[a,72]])
S=s.expand(T-B*T.inv()*BH)
assert s.simplify(S[0,1]-(a-(A*(1+r*z)-a*(b*b*z+c*c*r))/D))==0
for i,w in enumerate([r,z]):
    assert s.simplify(S[i,i]-diag+a*b*c*(2-w-1/w)/D)==0
print("Diamond endpoint determinant strictly negative, Schur formulas checked")
print("PASS")
