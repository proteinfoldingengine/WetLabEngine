"""R29 B. Python 3, SymPy. Exact self-contained regression checks."""
from sympy import Matrix, eye, zeros, I, Rational as R, diag, kronecker_product as kron, expand
from itertools import product
if not __debug__:
    raise RuntimeError('Assertions required')
E=eye(4)
def unit(i,j):
    return E[:,i]*E[:,j].T

def channel(t,a):
    return Matrix([[1,t,a,t],[t,1,t,a],[a,t,1,t],[t,a,t,1]])

def ring(z,t):
    states=[]
    for i in range(4):
        h=(z if i==3 else 1)*unit(i,(i+1)%4)
        for sign in (1,-1):
            states.append((E+sign*t*(h+h.H))/4)
    return states

def word(x,w):
    p=E
    for j in w:
        p=p*x[j]
    return expand(p.trace())

def apply(C,x):
    return C.multiply_elementwise(x)

count=0
for t in (R(0),R(1,4),R(1,2),R(3,4),R(1)):
    rings=[ring(z,t) for z in [-1,I]]
    for l in range(1,4):
        for w in product(range(8),repeat=l):
            assert word(rings[0],w)==word(rings[1],w)
            count+=1
    for z,x in zip([-1,I],rings):
        assert word(x,[0,2,4,6])==(4+z*t**4)/256
        assert word(x,[6,4,2,0])==(4+z.conjugate()*t**4)/256
    for a in sorted(set([1,2*t-1,t])):
        C=channel(t,a)
        spectrum=[1+2*t+a,1-2*t+a,1-a,1-a]
        assert min(spectrum)>=0 and C.charpoly().all_coeffs()==diag(*spectrum).charpoly().all_coeffs()
        J=sum((kron(unit(i,j),apply(C,unit(i,j))) for i,j in product(range(4),repeat=2)),zeros(16))
        assert J.rank()==C.rank()==sum(int(x!=0) for x in spectrum)
        for z,x in zip([-1,I],rings):
            assert [apply(C,y) for y in ring(z,1)]==x
        for j,target in [(1,t),(2,a)]:
            effect=(unit(0,0)+unit(j,j)+unit(0,j)+unit(j,0))/2
            assert (effect*apply(C,effect)).trace()==(1+target)*R(1,2)
        if t==R(1,2):
            print("a, rank, opposite return",a,J.rank(),(1+a)*R(1,2))
print("short-word equalities",count)
# Same adjacent outputs, but break opposite symmetry.
C=channel(R(1,2),1)
C[1,3]=C[3,1]=0
assert C.is_positive_semidefinite and C.rank()==3
assert (1+C[0,2])/2==1
print("asymmetric control rank 3 with first opposite return 1")
# A shared random sign in four uses differs from independent channels
x=ring(I,1)
y=ring(I,-1)
assert word(x,[0,2,4,6])==word(y,[0,2,4,6])
assert word(ring(I,0),[0,2,4,6])==R(4,256)
print("shared sign preserves loop, independent fair signs erase its phase")

from math import comb
for t in (R(0),R(1,4),R(1,2),R(3,4),R(1)):
    m=2*(1-t)
    low=([1-m,m,0,0,0] if m<=1 else [0,(3-m)/2,0,(m-1)/2,0])
    high=[1-m/4,0,0,0,m/4]
    for weights,goal in [(low,max(-1,4*t-3)),(high,1)]:
        law=[(s,weights[s.count(-1)]*R(1,comb(4,s.count(-1)))) for s in product([-1,1],repeat=4)]
        assert sum(p for s,p in law)==1 and min(weights)>=0
        assert all(sum(p*s[j] for s,p in law)==t for j in range(4))
        assert sum(p*s[0]*s[1]*s[2]*s[3] for s,p in law)==goal
        assert all(s[0]*s[1]*s[2]*s[3]>=sum(s)-3 for s,p in law)
print("sharp sign bounds attained for five marginal means")

# Additional controls following independent review
from sympy import sqrt
D=diag(1,-1,1,-1)
for t in (R(0),R(1,4),R(1,2),R(3,4),R(1)):
    ops=[sqrt((1+t)/2)*E,sqrt((1-t)/2)*D]
    assert sum((k.H*k for k in ops),zeros(4))==E
    for j,l in product(range(4),repeat=2):
        M=unit(j,l)
        assert sum((k*M*k.H for k in ops),zeros(4))==apply(channel(t,1),M)
    for z in [-1,I]:
        for j in range(4):
            H=4*ring(z,1)[2*j]-E
            assert (H*ring(z,t)[2*j]).trace()==t/2
    invalid=channel(t,2*t-1-R(1,10))
    y=Matrix([1,-1,1,-1])/2
    assert (y.H*invalid*y)[0]==-R(1,10)
    assert not invalid.is_positive_semidefinite
for j,p in [(0,1),(1,R(1,2))]:
    x=E[:,j]+E[:,j+2]
    P=x*x.H/2
    assert (P*apply(C,P)).trace()==p
for n in (3,4,5,6):
    assert all((-1)**j*(-1)**((j+1)%n)==-1 for j in range(n))==(n%2==0)
print("Kraus, H means, non-CP rejection, opposite probes and sign parity passed")
