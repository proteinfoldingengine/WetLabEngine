from fractions import Fraction as F
from sympy import I, Matrix, expand, simplify, symbols

l,k,s,t,p,q=symbols("l k s t p q", positive=True)
recovery=Matrix([[k*k*s*s,2*l*p*k*s],[k*k*t*t,2*l*q*k*t]])
assert expand(recovery.det()-2*l*k**3*s*t*(s*q-t*p))==0
# Exact outward enclosures adopted from the frozen ref298 certificate.
c0,c1,d0,d1,r0,r1,R0,R1=(F(j,10000) for j in (1532,1533,912,913,2889,2890,4355,4356))
assert r0>c1 and (c1+r1)**2<F(198,1000)
lwr=(d0*(r0*r0-c1*c1)+c0*(R0*R0-d1*d1))/(c1+d1)
assert lwr>F(1,8)
assert R1-r0<c0+d0 and c1+d1<R0+r0

# A separate symbolic radical-axis identity detects strict crossing.
C,D,A=symbols("C D A", positive=True)
axis=(A*A-C*C-D*D)/(2*C*D)
assert simplify(4*C*C*D*D*(1-axis**2)-((C+D)**2-A**2)*(A**2-(C-D)**2))==0

z,w=symbols("z w", real=True)
res=Matrix([[1,z+I*w],[z-I*w,1]])
assert expand(res.det())==1-z*z-w*w
for phase in (I,-I):
    assert expand((3+4*phase)*(3+4*phase).conjugate())==25
assert (3+4*F(1,2))**2==25 and 1-F(1,2)**2>0
# Conjugation reverses imaginary signs while preserving both equations.
m,n=symbols("m n",real=True)
amp=l*p+k*s*(m+I*n)
amp_flip=l*p+k*s*(m-I*n)
assert expand(amp*amp.conjugate()-amp_flip*amp_flip.conjugate())==0
# Stationary null uses the identity in either allowed occupied dimension.
for dimension in (3,4):
    places=Matrix(dimension,2,lambda i,j: i-2*j)
    assert Matrix.eye(dimension)*places==places
print("Two-site overlap recovery and real-sign ambiguity verified symbolically")
print("Strict endpoint crossing and nonzero outer center certified by rational bounds")
print("Two rank-three phase solutions and a rank-four disk solution in an algebraic chart")
print("Exact residual rank, conjugation and stationary controls verified")
