import itertools as it
import sympy as s
I=s.I; q=s.sqrt(2); z=s.zeros(2,1); e=s.Matrix([1,0])
v=[e,s.Matrix([0,1]),s.Matrix([1,1])/q,s.Matrix([1,I])/q]
def simp(A): return A.applyfunc(s.simplify)
def eq(A,B):
    assert simp(A-B)==s.zeros(*A.shape)
    return 1
H=s.Matrix(4,4,lambda i,j:(v[i].H*v[j])[0]); n=8
P=[s.diag(*[int(k==2*j) for k in range(n)]) for j in range(4)]
R=[s.Matrix([[a.conjugate(),b.conjugate()],[-b,a]]) for a,b in v]
def complete(w):
    a,b=w
    return s.Matrix([[a,-b.conjugate()],[b,a.conjugate()]])
U=[s.diag(*[complete(simp(r*x)) for r in R]) for x in v]
S=sum(P,s.zeros(n)); N=0
for i in range(4):
    N+=eq(U[i].H*U[i],s.eye(n));N+=eq(U[i]*P[i]*U[i].H,P[i])
    for j in range(4): N+=eq(S*U[i].H*U[j]*S,H[i,j]*S)
N+=eq(U[2]*S,(U[0]+U[1])*S/q)
N+=eq(U[3]*S,(U[0]+I*U[1])*S/q)
assert H.rank()==2 and S.rank()==4
V=s.diag(*U); N+=eq(V.H*V,s.eye(32))
def trmem(A):
    return s.Matrix(4,4,lambda i,j:s.simplify(s.trace(A[i*n:(i+1)*n,j*n:(j+1)*n])))
probs=[[s.Rational(1,4)]*4,[s.Rational(k,10) for k in (1,2,3,4)],[s.Rational(k,15) for k in (8,4,2,1)]]
for p in probs:
    sigma=sum((p[i]*P[i] for i in range(4)),s.zeros(n))
    rho=s.diag(*[p[i]*P[i] for i in range(4)])
    N+=eq(V*rho*V.H,rho);N+=eq(trmem(rho),s.diag(*p))
    assert V*s.kronecker_product(s.diag(*p),sigma)*V.H!=s.kronecker_product(s.diag(*p),sigma)
    for i,j in it.product(range(4),repeat=2):
        E=s.zeros(4);E[i,j]=1
        N+=eq(trmem(V*s.kronecker_product(E,sigma)*V.H),H[j,i]*E)
    for perm in it.permutations(range(4)):
        for i,j in it.product(perm,repeat=2):
            assert s.simplify(s.trace(sigma*U[i].H*U[j])-H[i,j])==0
            N+=1
    for i,j in it.combinations(range(4),2):
        N+=eq(P[i]*P[j],s.zeros(n));assert s.simplify(1-abs(H[i,j])**2)>0
    assert H!=s.ones(4)
    assert simp(s.Matrix(4,4,lambda i,j:s.trace(U[i].H*U[j])/n))!=H
print('Exact matrix/scalar equality checks:',N)
print('3 distributions; 72 label-permutation cases; 48 direct channel matrix units; 3 product failures; 3 wrong-marginal failures; identity rejected as target; global 32x32 inverse certified; rank(H)=2, rank(sigma)=4, dimension=8.')
