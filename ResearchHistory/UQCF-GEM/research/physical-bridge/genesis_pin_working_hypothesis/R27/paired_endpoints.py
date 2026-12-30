"""Exact two-orientation obstruction. Run alongside intersection_branches.py."""
import sympy as s, contextlib, io
if not __debug__:
    raise RuntimeError("Enable assertions")
with contextlib.redirect_stdout(io.StringIO()):
    from intersection_branches import U
f,g=s.eye(2)[:,0],s.eye(2)[:,1]
X=f*g.H+g*f.H
a=s.Rational(59,69)
r=s.sqrt(101-20*a)
A=(10-a)/r
c=1/(20*r)
assert U.H==U and s.simplify(U*X*U+X)==s.zeros(2)
w=s.simplify(A*(g-U*g)-2*c*(f+U*f))
assert s.simplify(w-(A*X-2*c*s.eye(2))*(s.eye(2)+U)*f)==s.zeros(2,1)
h=s.Matrix([-s.conjugate(w[1]),s.conjugate(w[0])])
assert s.simplify((w.H*h)[0])==0 and s.simplify(abs(h[0])**2)>0
ratio=s.simplify((h.H*X*h)[0]/(h.H*f*f.H*h)[0])
assert s.simplify(ratio-s.Rational(1,50)).is_positive
print("Required shared contrast / F",s.Rational(1,50))
print("Simultaneous lower endpoints would imply",ratio,s.N(ratio,12))
print("Incompatibility PASS")
