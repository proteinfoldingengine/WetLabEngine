"""Signed recurrence and near-return checks. Python + SymPy, run with -B."""
from local import x,y,p,a0,G,H,r,t,U,cs,sn,check,eye,sqrt,I,R
from sympy import Matrix, trace, symbols, simplify, factor, diag
def norm(m):
    return m.applyfunc(lambda e:e.together().expand().cancel())
def dot(u,v):
    return (u.H*G*v)[0]
def delta(m):
    return norm(m*(x*x.H-y*y.H)*m.H*G)
D=delta(eye(3))
score=trace(D*delta(U))/trace(D*D)
check('phase alignment',factor(score),(1536*cs+5*(2*cs**2-1))/1541)
M=eye(3)-2*H**2/r**2
check('half signed',trace(D*delta(M))/trace(D*D),R(-1531,1541))
check('two halves',M**2,eye(3))
p0=R(80,621)
prod=R(6170881,592344576)
for v in [x,y]:
    z=M*v
    shifts=diag(*[G[i,i]*(z[i]*z[i].conjugate()-1) for i in range(3)])
    check('sector shifts',shifts,diag(-1,0,1)*R(9440,42849))
    check('half distance squared',1-abs(dot(v,z))**2,R(173120,385641))
    check('zero mode',dot(v,(eye(3)-H**2/r**2)*v),p0)
    weights=[dot(v,(H**2/r**2+k*H/r)*v/2) for k in (1,-1)]
    check('product',weights[0]*weights[1],prod)
    amp=dot(v,U*v)
    check('distance',factor(1-amp*amp.conjugate()),
          2*(1-cs)*(p0*(1-p0)+2*prod*(1+cs)))
# D_state^2/(1-score) is increasing in q=2(1+cos theta).
check('sharp coefficient',2*1541*(p0*(1-p0)+4*prod)/1556,R(66389429,217790208))
assert 1536*prod>5*p0*(1-p0)
# For general real a,b, n is the shared dark vector.
a,b=symbols('a b',real=True)
n=Matrix([5,0,-64])
e=Matrix([1,1,1])
K=a*p-b*a0
check('dark',K*n,0*n)
check('bridge',D*n,2*I*G[0,0]*5*e)
check('span',Matrix.hstack(n,e,K*e).det(),69*b)
check('polynomial',K**3-(a-b)*K**2-a*b*r**2*K,0*K)
print('PASS signed restoration, partial reset, sharp near-return and unequal couplings')
