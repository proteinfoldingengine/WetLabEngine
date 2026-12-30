"""LIT-R28-02. Exact controls. Run with assertions enabled and SymPy."""
from fractions import Fraction as F
from itertools import permutations
import sympy as s
assert __debug__
for sign in (1,-1):
    a=F(sign,3)
    rows=[[(1-a)/3+a*(i==j) for j in range(3)] for i in range(3)]
    for x,y,z in permutations(rows):
        assert all(min(r)>=0 and sum(r)==1 for r in rows)
        h=x
        for parent,child in [(x,y),(y,z)]:
            cost=sum(abs(p-q) for p,q in zip(parent,child))/2
            old=sum(h)
            h=list(map(min,h,child))
            assert old-sum(h)<=cost==F(1,3)
        assert 1-sum(h)==(F(1,3) if sign==1 else F(2,3))
    print("Diagonal sign",sign,"C",1-sum(h),"tree",2*cost)
G,g,F0,x,k,t1,t2,t3=s.symbols("G g F x k t1 t2 t3", real=True)
def H(u):
    y=k*(u-F0)
    return s.Matrix([[F0,-y,x],[-y,u,0],[x,0,u]])
t=s.Matrix([t1,t2,t3])
v=(H(G)-H(g))*t
assert s.simplify(v[:2,:]-(G-g)*s.Matrix([-k*t2,t2-k*t1]))==s.zeros(2,1)
assert s.expand(t.dot(v)-(G-g)*(t2**2+t3**2-2*k*t1*t2))==0
print("Two fixed moments and norm slope PASS")
mu,D,r,L=s.symbols("mu D r L",positive=True)
omega=(-1+s.I*s.sqrt(3))/2
def form(z):
    u=s.Matrix([[1,s.sqrt(3)*z]])
    return mu*s.eye(2)+D*u.H*u
for a,b in permutations([1,omega,omega.conjugate()],2):
    assert s.expand((form(a)-L*form(b)).det()-mu*(mu+4*D)*(L-1)**2+9*D**2*L)==0
print("Six ordered residual pencils PASS")
# Rationalize the displacement of z on the limiting family.
h,j,q,V,c=s.symbols("h j q V c", positive=True)
delta=s.sqrt(V*(h-r))-s.sqrt(V*h)
assert s.simplify(delta*(s.sqrt(V*(h-r))+s.sqrt(V*h))+V*r)==0
R=c*delta**2
assert s.simplify(s.limit((L-1)*R/(R+j*r)/r,r,0,dir='+')-(L-1)*c*V/(4*h*j))==0
print("Linear ratio deficit on limiting family PASS")
