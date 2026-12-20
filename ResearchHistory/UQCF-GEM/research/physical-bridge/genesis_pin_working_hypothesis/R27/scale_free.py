"""Exact scale-free support tests for archived R27. Run with assertions and SymPy."""
import contextlib
import io
import sympy as s
from itertools import combinations
if not __debug__:
    raise RuntimeError('Enable assertions')
with contextlib.redirect_stdout(io.StringIO()):
    from private_gaps import K,a,b,S,D,L,Id,f,g,n,zero,score,roots,P
    from intersection_branches import U

T=s.diag(U,1)
assert zero(T*D*T.H+D) and U[1,0]!=0
assert zero(T*P[0]*T.H-P[2]) and zero(T*P[2]*T.H-P[0])
def block(z,j):
    A=T**j*s.diag(1,1,z)
    return s.simplify((-1)**j*A*L*A.H)
sets=[[block(z,j) for z in roots] for j in range(2)]
for j,ops in enumerate(sets):
    assert zero(sum(ops,s.zeros(3))-3*a*D)
    for z,M in zip(roots,ops):
        assert zero(M-a*D-(-1)**j*K*b*S(T**j*f,z*n))
print('Two branches with opposite endpoint orders, 3 copies per branch PASS')
# Given f and T f independent, prescribe both off-plane matrix elements.
# X has real fg element 1. Choose each branch's residual so its three
# private gaps relative to d are 3a, 0, 0 after orientation correction.
F=f.row_join(T*f)
v=F[:2,:].H.inv()*s.Matrix([2*a/b,-2*a/b])
X=S(f,g)+S(v.col_join(s.zeros(1,1)),n)
assert zero(X-X.H) and X.trace()==0
assert s.simplify((X*X).trace())<100
R=Id/3+X/40
d=score(R,D)
assert d>0
for ops in sets:
    ratios=[s.simplify(score(R,M)/d) for M in ops]
    assert ratios==[3*a,0,0]
print("Full-rank six-copy witness. Shared gap",d,"private/shared per branch",ratios)
# Use independent coordinates in the two residual blocks to
# check all subsets. This is a real change of basis on contrast space.
rows=[s.Matrix([1]+[0]*(2*j)+[s.re(z),s.im(z)]+[0]*(2-2*j)) for j in range(2) for z in roots]
def counts(indices):
    return sum(1 for i in range(2) if set(range(3*i,3*i+3))<=set(indices))
for k in range(7):
    for indices in combinations(range(6),k):
        A=s.Matrix.hstack(s.zeros(5,1),*[rows[i] for i in indices])
        assert (A.rank()==A.row_join(s.eye(5)[:,0]).rank())==bool(counts(indices))
print("All 64 subsets of the two triples PASS")
# Fixed-spectrum pure states and all-score contraction.
h,t=s.symbols('h t',real=True)
u=(f+(s.cos(h)+s.I*s.sin(h))*g)/s.sqrt(2)
rho=u*u.H
assert s.trigsimp(rho.trace())==1
assert s.simplify(score(rho,D)-K*s.cos(h))==0
for M in sum(sets,[]):
    assert s.simplify(score(rho,M)-a*K*s.cos(h))==0
    assert s.simplify(score(Id/3+t*X/40,M)-t*score(R,M))==0
print('Pure-state continuous scale and full-rank contraction controls PASS')
# Four dimensions, many distinct residuals with common real projection.
# Rank-one perturbation in the f-to-(g,n) coherence column, plus its adjoint.
J=s.eye(4)
f4,g4,n4,m4=[J[:,i] for i in range(4)]
D4=K*S(f4,g4)
X4=S(f4,g4)-2*a/b*S(f4,n4)
assert (X4**2).trace()<64
R4=J/4+X4/40
assert score(R4,D4)>0
for z in roots+[s.I,-s.I,-s.Integer(1)]:
    q=n4/2+s.sqrt(3)*z*m4/2
    assert s.simplify((q.H*q)[0])==1
    assert score(R4,a*D4+K*b*S(f4,q))==0
print('Four-dimensional control, six private ties at positive shared gap PASS')
# Keep two intersection branches, three copies per branch and even the
# same shared gap as in R, but tilt all residuals into one more dimension.
T4=s.diag(U,1,1)
Xboth=S(f4,g4)-S(v.col_join(s.zeros(2,1)),n4)
assert s.simplify((Xboth**2).trace())<100
Rboth=J/4+Xboth/40
assert s.simplify(score(Rboth,D4)-d)==0
for j in range(2):
    for z in roots:
        q=n4/2+s.sqrt(3)*z*m4/2
        assert score(Rboth,a*D4+(-1)**j*K*b*S(T4**j*f4,q))==0
print('Matched two-branch control at identical shared gap, six ties PASS')
print('PASS')
