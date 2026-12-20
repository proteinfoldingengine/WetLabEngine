"""Exact checks of §4.35. Run with SymPy and assertions enabled."""
import sympy as s
from itertools import combinations
if not __debug__:
    raise RuntimeError('Enable assertions')
I=s.I
a,b=s.Rational(59,69),16*s.sqrt(5)/69
r=s.sqrt(101-20*a)
A,B,c=(10-a)/r,b/r,1/(20*r)
u,v=s.sqrt(242*265)/265,s.sqrt(23*265)/265
U=s.eye(4)
U[:2,:2]=s.Matrix([[-u,I*v],[-I*v,u]])
f,g,n,m=[s.eye(4)[:,j] for j in range(4)]
roots=[s.Integer(1),(-1+I*s.sqrt(3))/2,(-1-I*s.sqrt(3))/2]
F=s.Rational(1,4)
x=s.Rational(1,400)
l=-a/(200*b)
h=(1-u)*l/v
d=(1+2*I)/50
Y=s.Matrix([[F,x,l+I/40,0],[x,F,I*h,0],[l-I/40,-I*h,F,d],[0,0,s.conjugate(d),F]])
assert Y==Y.H and Y.trace()==1
for j in range(4):
    assert sum(abs(Y[j,k]) for k in range(4) if j!=k)<F
def ip(p,q):
    return s.expand((p.H*Y*q)[0])
def re(t):
    return s.expand(s.re(t))
scores=[]
for j in (0,1):
    fj,gj=U**j*f,U**j*g
    assert s.simplify(ip(fj,fj)-F)==0
    assert s.simplify(re(ip(fj,gj))-(-1)**j*x)==0
    row=[]
    for w in roots:
        q=(n+s.sqrt(3)*w*m)/2
        assert s.simplify(re(ip(fj,a*gj+b*q)))==0
        e=A*gj-B*q
        assert s.simplify(2*re(ip(fj,e))-(-1)**j*c)==0
        t=(fj-(-1)**j*e)/s.sqrt(2)
        val=s.simplify(ip(t,t))
        formula=F-c/2-A*B*re(ip(gj,n))/2+s.sqrt(3)*B**2*re(w*d)/4
        assert s.simplify(val-formula)==0
        row.append(val)
    scores+=row
    print("Orientation",j,*(s.N(t,13) for t in row))
for p,q in combinations(scores,2):
    assert s.simplify((p-q)**2-s.Rational(1,10**12)).is_positive
for k in range(3):
    assert s.simplify(scores[k]-scores[k+3]-A*B*v/80)==0
print("All 15 separations exceed 1e-6 and three column offsets agree PASS")
mu,D,L=s.symbols("mu D L",positive=True)
def mat(w):
    t=s.Matrix([[1,s.sqrt(3)*w]])
    return mu*s.eye(2)+D*t.H*t
for w,z in combinations(roots,2):
    assert s.simplify((mat(w)-L*mat(z)).det()-mu*(mu+4*D)*(L-1)**2+9*D**2*L)==0
print("All three generalized characteristic polynomials PASS")
# Reuse the certified final bracket of §4.34. V and M are even in sign.
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    import collective_floor as cf
G=cf.I(cf.L,cf.R)
l=-cf.a/(200*cf.b)
h=(1-cf.u)*l/cf.v
y=cf.v*(G-cf.F)/(2*cf.u)
det=cf.F*G-y*y
V=G*(1-1/(160000*det))
M=(G*l*l+2*y*l*h+cf.F*h*h)/det
t3=cf.root((1-cf.F-G-M)/V)
D=cf.B*cf.B/4
mu=cf.A*cf.B/(2*t3)-D
T=2+9*D*D/(mu*(mu+4*D))
ratio=(T+cf.root(T*T-4))/2
print("Sharp ratio bracket in units of 1e-12",cf.bounds(ratio,12))
assert cf.Q('2.31738306124')<ratio.l<=ratio.h<cf.Q('2.31738306125')
