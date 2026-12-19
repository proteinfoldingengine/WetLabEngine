"""Exact algebraic certificates for R27 phase floors. SymPy, assertions on."""
import sympy as s
from itertools import combinations,product
if not __debug__: raise RuntimeError("Enable assertions")
R=s.Rational
a,b,c=s.sqrt(4770),s.Integer(62),s.sqrt(3490)
n=s.Integer(72)
W=s.Matrix([[n,b,a,c],[b,n,c,a],[a,c,n,b],[c,a,b,n]])
P=a*b*c
A=8*n*P
m=b**2*c**2
C=s.radsimp((b*b+c*c-(n-a)**2)/(2*b*c))
D0=s.expand(W.det())
assert A>8*m and 0<C<1
assert s.simplify(D0-A*(1-C)+4*m*(1-C**2))==0
# Laurent polynomial determinant. U,V,T are exp(i times the first three oriented faces).
U,V,T=s.symbols('U V T',nonzero=True)
H=W.copy()
for i,j,f in [(1,2,U),(1,3,1/V),(2,3,T)]:
    H[i,j]*=f
    H[j,i]/=f
cos=lambda f:(f+1/f)/2
avg=sum(cos(z) for z in (U,V,T,1/(U*V*T)))/4
terms=[(a*a*c*c,U*V),(b*b*c*c,U*T),(a*a*b*b,V*T)]
assert s.expand(H.det(method="berkowitz")-D0+A*(1-avg)-sum(2*d*(1-cos(z)) for d,z in terms))==0
X,Y,Z=s.symbols('X Y Z',nonzero=True)
assert s.expand(avg.subs({U:X*Y*Z,V:X/(Y*Z),T:Y/(X*Z)},simultaneous=True)-cos(X)*cos(Y)*cos(Z))==0
# Attainment in relabelled order. Mixed block coordinates.
h=n-a
x=s.radsimp((-h-(b*b-c*c)/h)/2)
y=s.expand(-h-x)
t2=s.expand(b*b-x*x)
assert t2>0 and s.expand(y*y+t2-c*c)==0
assert s.expand((n+a)**2-(x-y)**2-4*t2)==5240
assert s.simplify(t2-x*y-b*c*C)==0
print("Sharp cosine ceiling",C,s.N(C,14))
print("Sharp peak angle in radians",s.N(s.acos(C),14))
print("Sharp peak original projector imaginary part",s.N(P*s.sqrt(1-C*C)/n**3,14))
print("Sharp total real deficit",s.N(4*P*(1-C)/n**3,14))
# Network inequalities
for u,v in product((-1,1),repeat=2):
    f=s.Matrix([1,u,v,u*v])
    lam=(W*f)[0]
    assert s.expand(W*f-lam*f)==s.zeros(4,1)
    if (u,v)==(-1,-1): assert R(11,1000)<lam<R(12,1000)
    else: assert lam>R(585,100)
for k in range(1,4):
    assert s.expand((W[:k,:k]-2*s.eye(k)).det())>0
assert (n*(a*a+b*b+c*c)-n**3)/(2*P)>1-R(18,100)**2/2+R(18,100)**4/24
M=R(1,5)
ang=R(14,100)
assert 2*M/(R(1,20)*59)<ang-ang**3/6
theta=R(46,100)
assert 1-theta**2/2>R(89,100)
assert (theta/2)/(1-theta**2/8)<R(24,100)
assert n*(3*R(1,20))**2+6*M*R(24,100)<2*(1-3*R(1,20)**2)
def step(energy,perp,lower):
    assert energy<R(585,100)*perp**2
    assert s.sqrt(1-perp**2)/2-s.sqrt(3)*perp/2>lower
step(12*M*R(24,100),R(315,1000),R(1,5))
def bound(r,pairs):
    return 2*pairs*M**2/(59*r*r*R(189,100))
step(bound(R(1,5),6),R(137,1000),R(37,100))
assert bound(R(37,100),2)<R(11,1000)
print("Final contradiction upper bound",bound(R(37,100),2))
L=(n**2-a**2)*M/n**3
print("Intersection projector lower bounds: peak",L,s.N(L,12),"sum",3*L,s.N(3*L,12))
# Fixed topology, changing overlaps: x=-69, y=59, 0<t<=3.
assert (72+62)**2-128**2-4*9==1536
assert 72-62-69+59==0
assert all(2*(72+x)>0 for x in (-62,-69,59))
print("Varying-overlap control: difference block determinant >= 1536")
print("PASS")
