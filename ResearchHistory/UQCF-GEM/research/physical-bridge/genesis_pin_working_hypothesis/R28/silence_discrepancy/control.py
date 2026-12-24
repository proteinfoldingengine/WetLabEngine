"""Genesis Pin | Does the orientation sign suffice? Exact negative control.

Run with Python 3 and SymPy (tested 1.14). All arrays are in the
unweighted coordinates of working R28 [276]. The comparison is internal
to the supplied six-slot model. No physical process or additional test is
implied. The example fails the full signed-matrix condition by design.
Model and independent source for the 27D definition of the 15 tests:
https://github.com/proteinfoldingengine/WetLabEngine/blob/5afac8a64e4063af6539c7d0b66b0ebaf7202d0e/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/silent_anchor_residual.py
"""
from itertools import combinations
import sympy as sp
if not __debug__:
    raise RuntimeError("Please enable assertions.")
q, root, im = sp.Rational, sp.sqrt, sp.I
eta = 1/root(3)
a,b = q(9,14),q(5,14)
D = sp.diag(a,b)
inv_root = sp.diag(1/root(a),1/root(b))
flip = sp.Matrix([[0,1],[1,0]])
B0,B1 = D-root(3)*flip/7, D-3*flip/7
z,x,u = sp.eye(3).columnspace()
c,s = root(q(31,42)),root(q(11,42))
v0 = sp.Matrix([2*c,im*s])/root(5)
v3 = sp.Matrix([-2*s,im*c])/root(5)
R0,R3 = u*v0.H*inv_root,u*v3.H*inv_root
R1,R5 = x*sp.Matrix([[1,0]]),z*sp.Matrix([[0,1]])
X = u*sp.Matrix([[root(122)/15,0]])
Y = z*sp.Matrix([[4*eta/5,0]]) + x*sp.Matrix([[0,q(6,5)]])
rows = (R0,R1,X,R3,Y,R5)

def same(A,B):
    d=A-B
    if isinstance(d,sp.MatrixBase):
        assert d.applyfunc(sp.simplify)==sp.zeros(*d.shape), d
    else:
        assert sp.simplify(d)==0, d

def herm(v):
    return v*v.H

def tr(A):
    return sp.simplify(sp.trace(A))

def pull(effect, rr=rows):
    # Entry (i,j) multiplies R_i^dagger R_j.
    vals = sp.zeros(2)
    for (i,j),value in effect.todok().items():
        vals += value * rr[i].H * rr[j]
    return vals.applyfunc(sp.simplify)

# The silent plane and the two null harmonics.
for r in (R0,R1,X):
    same(z.H*r, sp.zeros(1,2))
assert sp.Matrix.hstack(R0,R1,X).rank()==2
assert sp.Matrix.hstack(*rows).rank()==3
same((q(3,2)*R1+eta*R5).H*R0,sp.zeros(2))
same((q(3,2)*R5+eta*R1).H*R3,sp.zeros(2))
same(herm(v0)+herm(v3),sp.diag(q(4,5),q(1,5)))
same(R1.H*R5,sp.zeros(2))
same(X.H*Y,sp.zeros(2))
for B in (B0,B1):
    assert B.det()>0
    for r,goal in ((R0,a),(R1,a),(R3,b),(R5,b)):
        same(tr(B*r.H*r),goal)
    same(tr(B*(X.H*X+Y.H*Y)),1)

# Reconstruct the archived Gram matrix and every original probability
# by contraction on the nine Hermitian basis elements and three pointers.
eye = sp.eye(3)
F = [eye/root(3), sp.diag(1,-1,0)/root(2),sp.diag(1,1,-2)/root(6)]
rays = [z,x,u]
for p,r in combinations([z,x,u],2):
    F.extend([(p*r.H+r*p.H)/root(2),im*(p*r.H-r*p.H)/root(2)])
    rays.extend([(p+k*r)/root(2) for k in (1,-1,im,-im)])
kraus = [root(q(8,3))*F[0]]+[f/root(24) for f in F[1:]]
joint = []
for j,ptr in ((1,(z+x+u)/root(3)),(2,z)):
    for i in range(3):
        joint.append(sp.kronecker_product(sp.Matrix([k[i,j] for k in kraus]),ptr))
V = sp.Matrix.hstack(*joint)
assert V.shape==(27,6)
gram = (V.H*V).applyfunc(sp.simplify)
same(pull(gram),sp.eye(2))
baseline = tuple(sp.Matrix.hstack(sp.eye(6)[j,:3].T,sp.eye(6)[j,3:].T)
                 for j in range(6))
count=0
for ray in rays:
    t=sp.Matrix([tr(f.H*(6*herm(ray)-eye))/(3*root(3)) for f in F])
    A=sp.kronecker_product(t.H,eye)*V
    H=(18*A.H*A).applyfunc(sp.simplify)
    for B in (B0,B1):
        same(tr(B*pull(H)),tr(B*pull(H,baseline)))
        count+=1
assert count==30

# The signed contrast fails at matrix level even though all real
# symmetric expectations agree. Its antisymmetric part carries the sign.
K=(R1+eta*R5).H*X+Y.H*(R5+eta*R1)
target=2*eta*sp.Matrix([[0,0],[1,0]])
same(K,eta*sp.Matrix([[0,q(4,5)],[q(6,5),0]]))
same(K+K.T,target+target.T)
assert K!=target
comm=B0*B1-B1*B0
chi=lambda H: sp.simplify(sp.re(tr(comm.H*H)))
same(chi(target),4*(root(3)-1)/49)
same(chi(K)/chi(target),q(1,5))
print("All 30 probabilities matched. Both null harmonics and logical Gram passed.")
print("Designated z response is zero. Overall pointer support has rank three.")
print("Signed orientation ratio =",sp.simplify(chi(K)/chi(target)))
print("Full signed target FAILS as expected. The sign control alone does not settle full calibration.")

