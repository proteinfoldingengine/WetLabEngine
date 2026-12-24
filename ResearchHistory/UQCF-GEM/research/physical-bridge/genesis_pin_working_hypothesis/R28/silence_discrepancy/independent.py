"""Exact symbolic checks for the uniform signed discrepancy lower bound.

Use Python 3 with SymPy and assertions enabled. The inequalities for arbitrary
rows follow in INDEPENDENT.md. The quadratic forms below represent identities of
Hermitian matrices for any rows, because the coefficients are real and the
formal variables encode their evaluation on an arbitrary logical vector.
"""
import sympy as s

if not __debug__:
    raise RuntimeError("Enable assertions.")
Q=s.Rational
a,b=Q(9,14),Q(5,14)
eta=1/s.sqrt(3)
k=3/(2*eta)
alpha=Q(25,33)
M=22-Q(1,46)
def eq(left,right):
    assert s.simplify(left-right)==0, (left,right)

# Each row contributes a positive weighted 2-by-2 Gram form.
eq(eta*k,Q(3,2))
assert 22**2 > (21*eta)**2
def w(r,t):
    return 22*(r**2+t**2)+42*eta*r*t
# A quadratic identity on reals applies independently to real and imaginary
# parts, so tests with scalar variables check all complex entries.
r,t,f,j=s.symbols('r t f j',real=True)
c=r+eta*f
g=r-Q(3,50)*c
eq(w(r,f), M*c**2+Q(46,3)*(f-3*eta*c/46)**2)
eq(w(t,-k*t),Q(215,2)*t**2)
eq((1-eta*k)*t,-t/2)
W=w(r,f)+w(t,-k*t)+w(0,j)
E2=(f+eta*r)**2+(eta-k)**2*t**2+j**2
eq(E2,W/22-alpha*g**2+Q(3,1100)*c**2-Q(53,66)*t**2)

# Anchor estimates. n is squared norm of c and z is squared norm of t.
n,z,F=s.symbols('n z F',real=True)
eq(a-z+2*eta*k*z+F/3,a+2*z+F/3)
eq(a-z+eta*k*z,a+z/2)
nmax=24*a/M
eq(nmax,Q(1656,2359))
zmax=Q(3,100)
assert nmax<Q(702,1000)
assert (nmax-a)/2<zmax
eq(22*(a-z)+42*eta*k*z,22*a+41*z)
eq(2*a/(24*(a-b)),Q(3,16))
Y=(24*a/(M*(a+2*z))-1)/(a/b-1)
eq(Y.subs(z,0),Q(155,1348))
assert Y.subs(z,0)<Q(1,8)
assert s.sqrt((a-zmax)*Q(13,16))-3*s.sqrt(nmax)/50>Q(65,100)
assert s.sqrt(3*a/16)+3*s.sqrt(nmax)/50<Q(40,100)
assert 1+Q(40,65)**2<Q(6,5)**2
dx=24*a/22+3*n/1100+z/4
du=24*b/22+3*n/1100+z/4
g2=a-z-Q(3,25)*(a+z/2)+Q(9,2500)*n
G=Q(3,11)+Q(139,132)*z
eq(dx-alpha*g2,G)
eq(alpha*g2-du,24*(a-b)/22-G)
assert (alpha*g2-du).expand().subs(z,zmax)>0
assert (n+dx).subs({n:nmax,z:zmax})<Q(3,2)
assert 0<G.subs(z,0)<G.subs(z,zmax)<Q(3,2)
# Test vector v and support estimate.
m,y=s.symbols('m y',real=True)
eq(dx+du*m-alpha*g2*(1+m),G+(du-alpha*g2)*m)
h=1-y+2*G*y/3
eq((1-y)*G+Q(3,2)*(2*G/3)**2*y,G*h)
U=Q(38,125)
poly=(200637+2708019*z-308226940*z**2)/116770500
eq((a+2*z)*(U*h.subs(y,Y)-G),poly)
assert s.diff(poly,z,2)<0 and min(poly.subs(z,p) for p in (0,zmax))>0
tau=2*eta*s.sqrt(a*b)
eq(tau**2,Q(15,49))
# Reduce the last radical comparisons to rational inequalities.
eps=Q(7,5000)*48/35
lhs=tau**2-U-eps**2
assert lhs>0 and lhs**2>4*eps**2*U
print("Exact anchor, dual support, concavity and gap checks passed.")
print("Weighted signed Frobenius discrepancy exceeds 7/5000.")
