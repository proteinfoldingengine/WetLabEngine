"""R27 rank-three isospectral family. Exact checks, then illustrative values."""
from fractions import Fraction as F
from math import asin,sqrt,cos
import sympy as s
if not __debug__:
    raise RuntimeError("Assertions required")
p,q,r=3844,4770,3490
L,M,H=p*r,q*r,p*q
d=F(1,18497)
assert L<M<H and q*r==4080**2+30**2 and d==F(30**2,q*r)
T=72**3-72*(p+q+r)
R=62*4080
assert T+2*R==7680
# Reference characteristic coefficients and determinant expansion.
V=s.Matrix([[8]*4,[s.sqrt(3),s.sqrt(3),s.I*s.sqrt(3),s.I*s.sqrt(3)],
            [s.sqrt(5),-s.sqrt(5),s.sqrt(5),-s.sqrt(5)]])
G=V.H*V
assert G.charpoly().all_coeffs()==[1,-288,6*5184-2*(p+q+r),-30720,0]
base=72**4-2*72**2*(p+q+r)+p*p+q*q+r*r
assert base+8*72*R-2*(L+M*(1-2*d)+H)==0
# Formal cycle monomials check the complete determinant.
a,b,c=s.symbols('a b c',nonzero=True)
u,v,w=a*c/b,a*b*c,a*b/c
P,Q,S=map(s.sqrt,[p,q,r])
K=s.Matrix([[72,P,Q,S],[P,72,S*u,Q*v],[Q,S/u,72,P*w],[S,Q/v,P/w,72]])
def re(z):return (z+1/z)/2
tri=[u,v,w,u*w/v]
assert s.cancel(sum(map(re,tri))-4*re(a)*re(b)*re(c))==0
expected=base+2*72*P*Q*S*sum(map(re,tri))-2*(L*re(a*a)+M*re(b*b)+H*re(c*c))
assert s.cancel(K.det(method="domain-ge")-expected)==0
for I,z in zip([(0,1,2),(0,1,3),(0,2,3),(1,2,3)],tri):
    assert s.cancel(K.extract(I,I).det()-T-2*P*Q*S*re(z))==0
# Uniform bounds for B in [0,d), A=x(d-B), C=y(d-B).
def y(x):return (M-L*x)/H
assert y(F(1,2))>F(1,2)
assert F(1,4)+y(F(1,4))<1
assert F(1,2)+y(F(1,2))-d>1/(1-d)
assert 1-L/H>d and L/(1-d)<M
assert 4*(1-F(4080,4081))<F(1,1000)
assert F(1,125)**2-F(1,125)**4/3>d
upper=4080+F(111,1000)
assert upper**2>q*r
assert F(2486,10000)*30720<T+2*62*(4*4080-3*upper)
assert T+2*62*upper<F(2505,10000)*30720
print("Exact determinant, four principal minors, uniform root and share bounds passed.")
# Numerical cross-check, no floating point step used in the proof.
import numpy as np
for t in [0,.1,.5,.9,1]:
    B=t*float(d)
    e=float(d)-B
    lo,hi=.25,.5
    for _ in range(60):
        x=(lo+hi)/2
        if x+y(x)-e*x*y(x)<1/(1-B):lo=x
        else:hi=x
    A,C=x*e,y(x)*e
    i,j,k=[asin(sqrt(h)) for h in (A,B,C)]
    angles=[i-j+k,i+j+k,i+j-k,i-j-k]
    shares=[(T+2*sqrt(p*q*r)*cos(h))/30720 for h in reversed(angles)]
    mat=np.array(K.subs(dict(zip((a,b,c),np.exp(1j*np.array([i,j,k]))))),complex)
    vals,vec=np.linalg.eigh(mat)
    assert max(abs(vals-np.linalg.eigvalsh(np.array(G,complex))))<1e-10
    assert max(abs(abs(vec[:,0])**2-shares))<1e-10
    print(t,*[f"{z:.10f}" for z in shares])
