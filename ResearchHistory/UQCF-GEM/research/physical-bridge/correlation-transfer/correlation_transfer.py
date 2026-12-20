"""Exact controls. Python 3 and SymPy with assertions enabled."""
from sympy import Matrix, I, eye, zeros, ones, Rational as Q, kronecker_product as kron, simplify, diag
from itertools import product,combinations
def clean(M): return M.applyfunc(simplify)
def columns(rows): return Matrix.hstack(*(r.reshape(r.rows*r.cols,1) for r in rows))
def partials(W):
    return (Matrix(3,3,lambda i,j:sum(W[3*i+k,3*j+k] for k in range(3))),
            Matrix(3,3,lambda i,j:sum(W[3*k+i,3*k+j] for k in range(3))))
vs=[Matrix([1,a,b]) for a,b in product([1,I,(3+4*I)/5],[I,-I])]
R=[clean(v*v.H/3) for v in vs]
for t in (Q(1,2),Q(1,10),Q(1,100)):
    # Use a Cholesky factor for arbitrary rational s.
    s=t
    G=(1-s)*eye(3)+s*ones(3)
    F=G.cholesky().H
    V=Matrix.hstack(*(kron(eye(3)[:,k],F[:,k]) for k in range(3)))
    assert clean(V.H*V)==eye(3)
    tau=clean(F*F.H/3)
    outs=[]; corr=[]
    for r in R:
        W=clean(V*r*V.H)
        B,E=map(clean,partials(W))
        assert clean(E-tau)==zeros(3) and clean(B-s*r-(1-s)*eye(3)/3)==zeros(3)
        assert B.det().simplify()==(1+2*s)*(1-s)**2/27
        K=clean(W-kron(B,tau))
        assert all(clean(x)==zeros(3) for x in partials(K))
        outs.append(B); corr.append(K)
    for i,j in combinations(range(6),2):
        assert clean(outs[i]-outs[j]-s*(R[i]-R[j]))==zeros(3)
    X=columns([r-R[0] for r in R[1:]])
    Y=columns([k-corr[0] for k in corr[1:]])
    assert X.rank()==Y.rank()==5
    print('s',s,'pairs 15, common environment, input and correlation span ranks',X.rank(),Y.rank())
for i,j in combinations([0,2,4],2):
    M=Matrix.hstack(vs[i],vs[i+1],vs[j],vs[j+1])
    assert M.rank()==3 and M*Matrix([1,-1,-1,1])==zeros(3,1)
    assert all(M[:,list(T)].rank()==3 for T in combinations(range(4),3))
print('Three overlapping minimal four-ray dependencies verified')
print('PASS')
