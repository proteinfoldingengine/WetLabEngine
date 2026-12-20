"""Exact shared strongest-pair checks. Python, SymPy and assertions required."""
from itertools import product
import contextlib
import io
import sympy as s
if not __debug__:
    raise RuntimeError("Enable assertions")
with contextlib.redirect_stdout(io.StringIO()):
    from overlap_geometry import t,G,W,M
I=s.I
def zero(B):
    return all(s.simplify(x)==0 for x in B)
C=M.inv()*s.eye(3).row_join(-s.ones(3,1))
assert zero(C.T*W*C-G)
p=(1+t**2)/48
d2=(4761+9*t**2)/72**2
for i,j in ((0,2),(1,3)):
    assert s.expand(abs(G[i,j])**2/72**2-d2)==0
    assert zero((C[:,i]+C[:,j])*(-1)**i-s.Matrix([0,1,0]))
    for k in (i,j):
        assert s.expand(abs((W*C)[1,k])**2/(6*72)-p)==0
D=s.factor((2*p-1)**2/d2)
assert s.factor(1-D-t**2*(47-t**2)/(529+t**2))==0
assert D.subs(t,1)==s.Rational(242,265) and D.subs(t,0)==1
print("Intersection squared overlap",D,"archive",D.subs(t,1))
print("Archive angle in degrees",s.N(180*s.acos(s.sqrt(D.subs(t,1)))/s.pi,12))
# In basis f,g,n the first two coordinates span the shared pair plane.
# Both full quartets occupy this same 3-space.
a=s.sqrt(20)
b=s.Integer(16)
w4=s.Matrix([0,20,-a*b])/s.sqrt(276)
w5=s.Matrix([s.sqrt(6),0,0])
w6=s.Matrix([I*s.sqrt(6),256/s.sqrt(276),a*b/s.sqrt(276)])
B=s.Matrix.hstack(w4,w5,w6)
V=B*C
assert zero(B.H*B-W.subs(t,1)) and zero(V.H*V-G.subs(t,1))
F=V[:2,[0,2]]
g=(F.H*F)[0,1].expand()
U=s.simplify(F*s.Matrix([[0,g],[g.conjugate(),0]])*F.inv()/abs(g))
assert zero(U.H*U-s.eye(2))
T=s.diag(U,I)
J=T*V
assert zero(J.H*J-V.H*V)
def proj(v):
    return s.simplify(v*v.H/(v.H*v)[0])
for i in (0,2):
    assert zero(proj(J[:,i])-proj(V[:,2-i]))
for i in (1,3):
    assert all(not zero(proj(J[:,i])-proj(V[:,j])) for j in range(4))
def meet(A):
    assert zero(A[:,0]+A[:,2]+A[:,1]+A[:,3])
    assert A[:,:3].rank()==3
    return proj(A[:,0]+A[:,2])
assert s.simplify((meet(V)*meet(J)).trace())==s.Rational(242,265)
print("Same-span counterexample: two common originals, two different intersections PASS")
for n in range(2,11):
    counts=[sum(k*(k-1)//2 for k in (sum(sig),n-sum(sig))) for sig in product((0,1),repeat=n)]
    assert min(counts)==(n-1)**2//4
print("Binary assignments through n=10 checked")
lam=20/(282-6*t**2)
assert s.factor(s.Rational(5,69)-lam-5*(1-t**2)/(69*(47-t**2)))==0
bound=(1-3*lam)/2
assert bound.subs(t,1)==s.Rational(9,23)
print("Three-direction lower bound",s.factor(bound),"archive",bound.subs(t,1))
# At least two directions use the same f, hence also the same in-plane g.
l,m=s.symbols('l m',real=True)
strong=(1-3*l+l*l)/(2-l)
assert s.factor(1-2*m-l-l*(1+m)/(1-l)-(2-l)*(strong-m)/(1-l))==0
assert s.factor(strong-(1-3*l)/2-l*(1-l)/(2*(2-l)))==0
assert s.factor(s.diff(strong,l)+1+1/(2-l)**2)==0
val=strong.subs(l,lam.subs(t,1))
assert val==s.Rational(3751,9177)
print("Refined uniform lower bound",val,s.N(val,12))
print("PASS")
