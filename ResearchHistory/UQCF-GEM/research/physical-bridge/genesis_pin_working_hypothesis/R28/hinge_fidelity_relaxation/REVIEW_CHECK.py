"""Interval corroboration of the reviewer's complex wrong-edge obstruction."""
from mpmath import iv

iv.dps=75
one=iv.mpf(1)
l,k=one/3,iv.sqrt(8)/3
p,q=one/12+2*iv.sqrt(2)/9,one/4
s,t=iv.sqrt(1-p*p),iv.sqrt(1-q*q)
c,d,r,R=l*p/(k*s),l*q/(k*t),q/(k*s),p/(k*t)
ell=c*c+d*d
f=(ell+r*r-R*R)/(2*ell)
g=iv.sqrt(r*r/ell-f*f)
alpha=iv.mpc(-c+f*c+g*d,f*d-g*c)
beta=iv.mpc(-alpha.imag,alpha.real)
conj=lambda v:iv.mpc(v.real,-v.imag)
ya,yb=p*l+s*k*alpha,p*l+s*k*beta
za,zb=q*l+t*k*alpha,q*l+t*k*beta
B=l*l+conj(yb)*ya+conj(zb)*za
u=iv.sqrt(65)*conj(B)/abs(B)
d=u.real-1
slope=(8-u.imag)/d
x=abs(alpha)**2
rho=1-8*x*slope
detY=1-iv.mpf(65)/81-abs(ya)**2-abs(yb)**2+2*(u*conj(yb)*ya).real/9
assert detY>0 and d>0 and rho>0
sigma=s*s*k**4*d*rho/(32*detY)
radius=(t*p/s-q)*sigma
K=p*(p*q+s*t)+l*(za+zb)
E=(iv.mpf(2)/3)*(B*(u-(1+8*iv.j))).real
assert radius>0 and 2*q+K.real>0
lower=E-6*abs(K.imag)*radius
assert iv.mpf(96)/1000 < lower < iv.mpf(98)/1000
print("PASS complex wrong-edge residual bound lies in (0.096, 0.098) at the arc peak")
