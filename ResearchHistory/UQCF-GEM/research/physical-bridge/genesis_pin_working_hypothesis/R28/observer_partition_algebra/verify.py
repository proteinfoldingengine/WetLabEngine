from itertools import combinations
from sympy import Matrix, eye, zeros, diag, kronecker_product, Rational

def closure(gens, d):
    basis=[]; columns=[]
    def add(a):
        v=Matrix(d*d,1,list(a))
        if Matrix.hstack(*(columns+[v])).rank()>len(columns):
            columns.append(v); basis.append(a)
    add(eye(d))
    for g in gens: add(g)
    i=0
    while i<len(basis):
        for g in gens: add(basis[i]*g)
        i+=1
    return len(basis)

cases=0
for d in range(2,6):
    for k in range(1,d+1):
        e=[eye(d)[:,i] for i in range(k)]
        for mask in range(1<<(k-1)):
            rays=e+[e[i]+e[i+1] for i in range(k-1) if mask>>i&1]
            gens=[v*v.T/(v.T*v)[0] for v in rays]
            sizes=[1]
            for i in range(k-1):
                if mask>>i&1: sizes[-1]+=1
                else: sizes.append(1)
            assert closure(gens,d)==sum(s*s for s in sizes)+(k<d)
            cases+=1
Z=diag(1,-1); I=eye(2); ZZ=kronecker_product(Z,Z)
C=Matrix([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]])
def marg(a,first):
    return Matrix(2,2,lambda i,j:sum(a[2*i+k,2*j+k] if first else a[2*k+i,2*k+j] for k in range(2)))
def dist(a,b):
    return sum(abs(v)*m for v,m in (a-b).eigenvals().items())/2
rho=[(eye(4)+s*ZZ)/4 for s in (1,-1)]
assert C*C==eye(4)
assert C*ZZ*C==kronecker_product(I,Z)
for a in rho:
    b=C*a*C
    assert a.eigenvals()==b.eigenvals()=={Rational(1,2):2,0:2}
    assert marg(a,True)==marg(a,False)==I/2
    assert dist(a,eye(4)/4)==Rational(1,2)
    assert b==kronecker_product(marg(b,True),marg(b,False))
    assert C*b*C==a
    assert ZZ*a*ZZ==a
    assert eye(4)*a*eye(4)==a
assert dist(*rho)==dist(*(C*a*C for a in rho))==1
assert closure([ZZ],4)==2
print(f'exact algebra closure cases={cases}; bipartite states=2; pair distance=1; standard product distance=1/2; alternate product distance=0; failures=0')
