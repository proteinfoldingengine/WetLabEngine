"""Five complex R27 links with unknown common writer strength. Exact SymPy checks."""
import sympy as S
from sympy import I, Matrix, Rational as Q, sqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

def equal(a,b):
    assert S.cancel(a-b)==0

alpha,beta,gamma,delta = 64/sqrt(67),3/sqrt(67),sqrt(5),sqrt(Q(384,67))
v,w,t,G,H,C,D = S.symbols("v w t G H C D",real=True)
u = alpha+I*beta
A,B = sqrt(67)*v+I*gamma*w,sqrt(67)*v-I*gamma*w
X,Y = u*v+I*gamma*w+delta*(G+I*H)*(C+I*D)*t,u*v-I*gamma*w+delta*(G+I*H)*(C-I*D)*t
a,b = C*(alpha*G+beta*H)/delta, gamma*D*G/delta
c,e = delta*D*(beta*G-alpha*H)/(beta*gamma),delta*C*H/beta
def n(z):
    return z*S.conjugate(z)
f1,f2 = t*t-v*v+2*a*v*t+2*b*w*t, v*w+c*v*t+e*w*t
# The extra quadratic vanishes at G²+H²=C²+D²=1.
equal(n(X)+n(Y)-2*n(A),2*delta**2*(f1+(n(G+I*H)*n(C+I*D)-1)*t*t))
equal(n(X)-n(Y),4*beta*gamma*f2)
J = Matrix([[2*a,2*b,1],[-c,-e,0],[1,0,0]])
r = Matrix([v,w,t])
assert (t*J*r-v*r-Matrix([f1,-f2,0])).applyfunc(S.expand)==S.zeros(3,1)
equal(beta*(1+2*gamma**2/delta**2)/alpha,Q(527,4096))

# No pure w row. h=cos(d)/sqrt(L), x=cos²(d).
h,x,l,W = S.symbols("h x l W",real=True)
N = 4096**2+527**2
L = 384*N
aa = 2*(64*4096+3*527)*h
ee = 128*527*h
bb = Q(4*5*67*4096**2,L)*(1-L*h*h)
subs = {G:4096/sqrt(N),H:527/sqrt(N),C:h*sqrt(L)}
equal((2*a).subs(subs),aa)
equal(e.subs(subs),ee)
equal((4*b**2).subs(subs).subs(D**2,1-L*h*h),bb)
equal((c+2*b).subs(subs),0)
J0 = Matrix([[aa,sqrt(bb),1],[sqrt(bb),-ee,0],[1,0,0]])
K = l*S.eye(3)-J0
P = l**3+(ee-aa)*l**2-(aa*ee+bb+1)*l-ee
Qw = 72*l**2+(67*ee-5*aa)*l-5-W*P.diff(l)
equal(K.det(),P)
equal((S.diag(67,5,0)*K.adjugate()).trace()-W*P.diff(l),Qw)
F = S.Poly(S.resultant(P,Qw,l),h)
assert all(power%2==0 for (power,),_ in F.terms())
R = S.expand(sum(coef*(x/L)**(power//2) for (power,),coef in F.terms()))
Z = S.resultant(R,R.subs(W,Q(5,3)*W),W)
lo,hi=Q(29,1000),Q(3,100)
assert S.count_roots(Z,0,1)==S.count_roots(Z,lo,hi)==1
assert Z.subs(x,lo)*Z.subs(x,hi)<0
for m,sgn in [(1,-1),(2,1),(26,1),(27,-1),(44,-1),(45,1)]:
    z=R.subs(W,m)
    assert S.count_roots(z,lo,hi)==0 and sgn*z.subs(x,lo)>0
print("No-pure-row ratio test: 0.029 < x < 0.030, weights in (1,2), (26,27), (44,45)")
assert Q(2,26)<Q(3,5) and 2<24

# Pure w row, or unrestricted population ratio. Signs bracket middle eigenvalue.
s = S.symbols("s")
p,q,r0 = 134+2*n(u)-s,20-s,2*delta**2-s
det = S.expand(p*q*r0-4*delta**2*(p*5*(1-x)+q*n(u)*x))
equal(det.subs({x:1,s:20}),0)
def bracket(z,left,right):
    assert 2*delta**2 < left < right < 134
    assert det.subs({x:z,s:left})<0<det.subs({x:z,s:right})
    print("x =",z,"middle eigenvalue in",left,right)
for p0,q0,z,left in [(64,3,Q(3721,8210),24081),
                     (Q(176,3),Q(25,3),Q(136806,1128875),26418)]:
    equal(p0+q0,67)
    equal(96*(p0-q0)**2/(4105*p0*q0),z)
    assert 0<z<1
    bracket(z,Q(left,1000),Q(left+1,1000))
end = (67+sqrt(4105))/2
equal(end*(67-end),96)
equal(96*(2*end-67)**2/(4105*end*(67-end)),1)
assert 64 < end < 67 and Q(3721,8210) < Q(9,10) < 1
bracket(Q(9,10),Q(20780,1000),Q(20781,1000))
print("Five-complex-link checks passed.")
