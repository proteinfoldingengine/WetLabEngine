"""Coordinator corroboration of Grok's review; not the reviewer's separate script."""
from itertools import combinations
from sympy import I, Matrix, Rational as R, diag, eye, kronecker_product as kron, simplify, sqrt, symbols, factor

def proj(v): return v*v.H
def center(a): return simplify(a-eye(a.rows)*a.trace()/a.rows)
def cc(a,b): return center((a-b)**2)
def hs(a,b): return simplify((a*b).trace())

# Reconstruct projector geometry directly from the pinned writer's sector weights,
# rather than calling the author verifier or forming its compressed factor.
w=[R(64,72),R(3,72),R(5,72)]
v=[Matrix([sqrt(w[0]),a*sqrt(w[1]),b*sqrt(w[2])]) for a,b in [(1,I),(1,-I),(I,I),(I,-I)]]
rho=list(map(proj,v))
squares=[cc(rho[i],rho[j]) for i,j in combinations(range(4),2)]
corr=[simplify(hs(a,b)/sqrt(hs(a,a)*hs(b,b))) for a,b in combinations(squares,2)]
want={-R(763,1541),-R(3559,19481),-R(37151,717409),R(947,1587),R(36013,56749),R(3913,4489)}
assert len(corr)==15 and set(corr)==want and all(abs(c)<1 for c in corr)
print('R27 all 15 centered-square pair-of-pair comparisons noncollinear; six values match reviewer')

# Reviewer arbitrary common factor refinement. Full rank on 0<p<1;
# sigma=I/2 at p=1/2 is the zero-centered special case in dimension two.
p=symbols('p',real=True)
sigma=diag(p,1-p)
qb=[proj(Matrix([1,0])),proj(Matrix([0,1])),proj(Matrix([1,1])/sqrt(2)),proj(Matrix([1,I])/sqrt(2))]
mix=[kron(r,sigma) for r in qb]
A=cc(mix[0],mix[1])
for i,j in [(0,2),(0,3),(2,3)]:
    assert simplify(cc(mix[i],mix[j])-A/2)==eye(4)*0
assert simplify(hs(A,A)-(2*p-1)**2)==0
assert A.subs(p,R(3,4))!=eye(4)*0
print('Full-support qubit x nonuniform mixed factor: exact nonzero shared line, squared norm (2p-1)^2')
mixed=[kron(r,sigma) for r in rho]
C,D=cc(mixed[0],mixed[1]),cc(mixed[0],mixed[2])
det=factor(hs(C,C)*hs(D,D)-hs(C,D)**2)
target=25*(2*p**4-4*p**3+6*p**2-4*p+1)*(389*p**4-778*p**3+4249*p**2-3860*p+965)/34012224
assert simplify(det-target)==0
# Partial trace gives collinearity contradiction for all sigma: check formula symbolically for this sigma.
pt=lambda a:Matrix(3,3,lambda i,j:sum(a[2*i+k,2*j+k] for k in range(2)))
assert simplify(pt(C)-sigma.trace()*hs(sigma,sigma)*squares[0])==eye(3)*0
assert simplify(pt(D)-hs(sigma,sigma)*squares[1])==eye(3)*0
print('R27 nonuniform factor: reviewed exact Gram determinant and partial-trace reduction match')
# 4D complementary planes with no common anchor can align; cross pair breaks this.
L=diag(1,1,0,0); M=diag(0,0,1,1); N=diag(1,0,1,0)
assert center(L)==-center(M) and hs(center(L),center(N))==0
print('d=4 nonanchored complementary planes versus anchored cross pair confirmed')
print('PASS — coordinator corroboration of new review scope, not independent-review result itself')
