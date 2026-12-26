"""Recheck the Gram-removal control contributed by the UQCF Science Agent.
See https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8021515810
Reconstruct all 30 probabilities as in control.py and test the identity reading.
This deliberately violates the logical Gram condition.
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

# The agent used pointer order x,u,z. Place z first in the physical arrays.
weighted=(u*sp.Matrix([[root(a),0]]),
          x*sp.Matrix([[0,root(a)]]),
          x*sp.Matrix([[2*eta*root(b),0]]),
          u*sp.Matrix([[0,root(b)]]),
          u*sp.Matrix([[0,root(q(11,21))]]),
          z*sp.Matrix([[root(b),0]]))
A,R,U,B3,V4,S=weighted
rows=tuple(w*inv_root for w in weighted)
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


for r in A,R,U:
    same(z.H*r,sp.zeros(1,2))
same((q(3,2)*R+eta*S).H*A,sp.zeros(2))
same((q(3,2)*S+eta*R).H*B3,sp.zeros(2))
same((R+eta*S).H*U+V4.H*(S+eta*R), 2*eta*root(a*b)*sp.Matrix([[0,0],[1,0]]))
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
G=24*pull(gram,weighted)
same(G,sp.diag(q(377,42),q(631,42)))
same(tr(G),24)
same(tr(G*flip),0)
assert G!=24*D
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


for B in (B0,B1):
    Z=sp.kronecker_product(B,herm(z))
    same(q(17,108)*tr(gram[:3,:3]*Z[:3,:3]),q(17,4032))
print("All 30 probabilities, signed target, null matrices, zero response and Gram traces passed.")
print("Weighted Gram diag(377/42,631/42) violates 24D. The identity reading is 17/4032 for both priors.")
