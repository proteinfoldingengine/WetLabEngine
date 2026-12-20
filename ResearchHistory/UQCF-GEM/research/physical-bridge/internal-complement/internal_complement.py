"""Run with Python 3, SymPy, assertions enabled."""
from sympy import Matrix, eye, I, Rational as Q, diag, kronecker_product as kron, zeros, trace, simplify, sqrt
from itertools import combinations,product
def clean(M): return M.applyfunc(simplify)
def col(M): return M.reshape(len(M),1)
def rank(ms): return Matrix.hstack(*(col(m) for m in ms)).rank()
def comm_dim(ms):
    E=eye(ms[0].rows)
    return E.rows**2-Matrix.vstack(*(kron(m,E)-kron(E,m.T) for m in ms)).rank()
def diffs(ms):return [a-b for a,b in combinations(ms,2)]
v=[Matrix([1,a,b]) for a,b in product([1,I,(3+4*I)/5],[I,-I])]
ds=diffs([clean(u*u.H/3) for u in v])
assert Matrix.hstack(*v).rank()==3 and comm_dim(ds)==1
print('Six projectors: support 3, difference commutant 1')
X=Matrix([[0,1],[1,0]])
Y=Matrix([[0,-I],[I,0]])
Z=diag(1,-1)
E=eye(2)
A=[X,Y,Z,-(2*X+3*Y+6*Z)/7]
weights=[2,3,6,7]
assert sum((w*a for w,a in zip(weights,A)),zeros(2))==zeros(2)
assert rank([a-A[0] for a in A[1:]])==3
assert all(clean(a*a)==E and a.H==a for a in A)
def control(p,q):
    T=diag(p,-q)
    R=[(eye(4)+kron(a,T))/4 for a in A]
    L=[(E+(p-q)*a/2)/2 for a in A]
    for r,l in zip(R,L):
        assert r.is_positive_definite and trace(r)==1
        assert Matrix(2,2,lambda i,j:sum(r[2*i+k,2*j+k] for k in range(2)))==l
        assert Matrix(2,2,lambda i,j:sum(r[2*k+i,2*k+j] for k in range(2)))==E/2
    S=[]
    for d,h,a in zip(diffs(R),diffs(L),diffs(A)):
        length=sqrt(simplify(trace(a*a)/2))
        sign=clean(kron(a/length,Z))
        assert clean(sign*sign)==eye(4)
        assert clean(sign*d)==kron(E,diag(p,q))*length/4
        assert simplify(trace(sign*d)/2-(p+q)*length/4)==0
        assert simplify(trace(a*h)/(2*length)-(p-q)*length/4)==0
        S.append(sign)
    products=[clean(a*b) for a,b in product(S,repeat=2)]
    left=[kron(a,E) for a in [E,X,Y,Z]]
    right=[kron(E,a) for a in [E,X,Y,Z]]
    assert rank(products)==rank(products+left)==comm_dim(products)==4
    assert rank([a*b for a,b in product(left,right)])==16
    for t in (p,-q,(p-q)/2):
        rows=[(E+t*a)/2 for a in A]
        H=(1-abs(t))*E/2
        effects=[w*(E-(1 if t>0 else -1)*a)/18 for w,a in zip(weights,A)]
        assert sum(effects,zeros(2))==E
        assert all(e.is_positive_semidefinite and (r-H).is_positive_semidefinite for r,e in zip(rows,effects))
        assert simplify(sum(trace(e*r) for e,r in zip(effects,rows)))==trace(H)==1-abs(t)
    print('Algebra 4, commutant 4, joint 16. C global',(p+q)/2,'local',(p-q)/2,'pair ratio',(p-q)/(p+q))
control(Q(3,4),Q(1,4))
control(Q(3,4),Q(7,10))
control(Q(3,4),Q(3,4))
print('PASS')
