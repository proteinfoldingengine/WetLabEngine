"""R27 disagreement checks. Run with SymPy and assertions enabled."""
from itertools import combinations
import contextlib
import io
import sympy as s
if not __debug__:
    raise RuntimeError("Enable assertions")
with contextlib.redirect_stdout(io.StringIO()):
    from intersection_branches import V, U, B, zero, proj, t, d2, p, D
I=s.I
beta=s.factor((2*p-1)/d2)
assert s.factor(beta**2*d2-D)==0
E=s.diag(1,1,0)
F=proj(B[:,1])
R=s.diag(U,I)
assert zero(F+R*F*R.H-(1-beta.subs(t,1))*E-beta.subs(t,1)*(proj(V[:,0])+proj(V[:,2])))
print("Plane identity beta",beta,"archive",beta.subs(t,1))
# Six originals plus all six derived intersection rays in a joint rank-four realization.
A1=s.eye(4)[:,:3]
A2=s.Matrix.vstack(s.Matrix.hstack(U,s.zeros(2,1)),s.zeros(1,3),s.Matrix([[0,0,1]]))
W1,W2=A1*V,A2*V
assert zero(A2.H*A2-s.eye(3))
rays=[W1[:,i] for i in (0,2,1,3)]+[W2[:,i] for i in (1,3)]
rays.extend(T*B[:,j] for T in [A1,A2] for j in range(3))
def sq(a,b):
    return s.simplify(abs(s.expand((a.H*b)[0]))**2/((a.H*a)[0]*(b.H*b)[0]))
targets={s.Rational(3844,5184),s.Rational(3490,5184)}
eligible=[i for i in range(2,12) if {sq(rays[j],rays[i]) for j in [0,1]}==targets]
assert eligible==[2,3,4,5]
Q=s.Matrix.hstack(*rays[:6])
def rank(cols):
    return Q[:,list(cols)].rank()
pairs=[(i,j) for i,j in combinations(eligible,2) if rank([0,1,i,j])==3]
assert pairs==[(2,3),(4,5)] and rank(range(2,6))==4
for i in [0,1]:
    cols=[i,2,3,4,5]
    assert all(rank(c)==4 for c in combinations(cols,4))
print("Eligible partner pairs in rank-four witness",pairs,"two five-ray circuits PASS")
# Exact angular threshold for the cross-intersection score guarantee.
lam=20/(282-6*t**2)
sin2=1-D
assert s.factor(s.diff(sin2,t)-2*t*(24863-1058*t**2-t**4)/(529+t**2)**2)==0
l=lam.subs(t,1)
c2=D.subs(t,1)
qmin=s.sqrt(1-(1+s.sqrt(1-c2))/(2*(1-l)))
K=(1-beta.subs(t,1))*s.sqrt(30)/69
print("Both cross scores zero: overlap at least",s.N((1-l)*s.sqrt(c2)-l,12))
print("Orthogonal directions: one normalized cross score at least",s.N(K*qmin,12))
# Orthogonal example from the previous reversed-pair control.
k=s.sqrt(s.Rational(3246,11))
h=I*s.Matrix([1,(k+I*s.sqrt(6))/s.sqrt(276),s.sqrt(20)*(k+I*s.sqrt(6))/(16*s.sqrt(276))])
e=B[:,0]/s.sqrt(20)
assert zero(e.H*h) and zero((A1*h).H*(A2*h))
H=h*e.H+e*h.H
for j in range(7):
    v=V.row_join(B)[:,j]
    assert zero(v.H*H*v)
d=s.sqrt(s.simplify((h.H*h)[0]))
for T,S in [(A1,A2),(A2,A1)]:
    gap=s.simplify((T*H*T.H*S*F*S.H).trace())
    assert s.simplify(abs(gap)-K)==0
    assert (abs(gap)/d>K*qmin)==True
print("Orthogonal witness: normalized cross scores",s.N(K/d,12),"each")
print("PASS")
