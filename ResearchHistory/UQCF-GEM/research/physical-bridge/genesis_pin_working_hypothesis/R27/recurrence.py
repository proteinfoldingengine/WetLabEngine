"""Exact token reset identities, using the three-sector reduction in local.py."""
from local import (U,x,y,G,H,p,a0,s0,u,v,w,r,t,sn,cs,I,eye,check,sqrt,
                   symbols, R, a,b)
from sympy import factor, gcd
K=a*p-b*a0
E=H**2/r**2
omega2=(a-b)**2+4*a*b*(1-v)
J=2*K-(a-b)*E
check('bright projection',E*E,E)
check('bright support',E*K,K)
check('A support',a0*E,a0)
check('spectral splitting',J**2,omega2*E)
def prob(z,i): return G[i,i]*z[i]*z[i].conjugate()
def gap(M,i): return factor(prob(M*x,i)-prob(M*y,i))
c,d=symbols('c d',real=True)
# c=cos(Omega*s/2), d=sin(Omega*s/2)/Omega. A has no dark component.
check('A gap',gap(c*E-I*d*J,1),8*a*v*w*c*d)
# At an even-index zero of the A gap, U = I-E + qE with q=c-id a unit phase.
M=eye(3)-E+(c-I*d)*E
check('S at A reset',gap(M,0),4*u*w*d/(u+w))
check('involution',(eye(3)-2*E)**2,eye(3))
for z in (x,y):
    check('partial residual',prob((eye(3)-2*E)*z,0)-u,-R(9440,42849))
    # An individual token returns exactly only at the full balanced return.
    polys=[factor(prob(U*z,i)-G[i,i]).as_numer_denom()[0] for i in (0,1)]
    check('common roots',gcd(*polys,t,extension=sqrt(138)),t)
check('balanced S gap',gap(U,0),20*sn*(24-cs)/(81*r*23))
N=eye(3)-E+(c-I*d)*J
# Odd index: c-id is a unit phase divided by Omega.
check('odd S',gap(N,0),4*u*w*d*(a+b)/(u+w))
check('odd square',N**2,eye(3)-E+(c-I*d)**2*omega2*E)
for z in (x,y):
    check('exceptional A shift',prob(sqrt(6)*J.subs({a:1,b:-1})*z,1)-v,R(2149,2592))
print('PASS: both reset branches, exception, individual returns and bound')
