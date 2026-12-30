"""Check the UQCF Science Agent's normalized-state strengthening of §4.33."""
import contextlib, io
import sympy as s
if not __debug__:
    raise RuntimeError('Enable assertions')
with contextlib.redirect_stdout(io.StringIO()):
    from paired_endpoints import U, f, g, A, c, r
B=16*s.sqrt(5)/(69*r)
F=s.Rational(1,4)
assert s.simplify(A**2+B**2)==1
assert s.simplify(U.H*U)==s.eye(2) and s.simplify(U**2)==s.eye(2)
for j in (0,1):
    fj,gj,other=U**j*f,U**j*g,U**(1-j)*f
    u=s.simplify(abs((fj.H*other)[0]))
    v=s.simplify(abs((gj.H*other)[0]))
    assert u**2==s.Rational(242,265) and v**2==s.Rational(23,265)
    low=s.simplify(F*((1-u)/v)**2)
    high=s.simplify((A*c+B*s.sqrt(1-F-c**2))**2)
    assert s.simplify(low-(507-22*s.sqrt(530))/92)==0
    # Exact separation by rational bounds on the two radicals
    assert s.sqrt(530)<s.Rational(23022,1000)
    assert (507-22*s.Rational(23022,1000))/92>s.Rational(5,1000)
    assert A*c<s.Rational(55,10000) and B<s.Rational(57,1000)
    assert s.sqrt(1-F-c**2)<s.Rational(867,1000)
    assert (s.Rational(55,10000)+s.Rational(57,1000)*s.Rational(867,1000))**2<s.Rational(31,10000)
    print("Orientation",j,"endpoint upper",s.N(high,12),"required lower",s.N(low,12))
print("Both orientations, arbitrary common unit residual orthogonal to the plane PASS")
