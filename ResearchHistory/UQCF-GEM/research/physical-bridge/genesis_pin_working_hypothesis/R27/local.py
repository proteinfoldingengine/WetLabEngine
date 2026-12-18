"""Exact checks for LOCAL.md. Run python -B R27/local.py with SymPy."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'R25'))
from four_arm import make_writer, check
from sympy import (I, Matrix, Rational as R, diag, eye, expand, simplify,
                   sqrt, symbols, zeros, ones)

V,S,A,B = make_writer()
P = V*V.H
u,v,w = R(8,9),R(1,24),R(5,72)
G = diag(u,v,w)
sectors = [S*V,A*V,B*V]
# Every output has form sum_i z_i sector_i. No spectator in the dynamics.
for i,x in enumerate(sectors):
    for j,y in enumerate(sectors):
        check('Gram',x.H*y,G[i,j]*eye(3))
        check('pointer',sum((x[k:k+3,:]*y[k:k+3,:].H for k in range(0,27,3)),zeros(3)),G[i,j]*eye(3))
        if i!=j:
            check('token cross',x.reshape(9,9)*y.reshape(9,9).H,zeros(9))
    check('P action',P*x,G[i,i]*V)
    check('A action',A*x,int(i==1)*x)
p = ones(3,1)*Matrix([[u,v,w]])
a0 = diag(0,1,0)
s0 = diag(1,0,0)
q = eye(3)-p
d = q*(eye(3)-s0)*q
L = a0-v/u*s0
x = Matrix([1,1,I])
y = x.conjugate()
check('global overlap',(x.H*G*y)[0],R(31,36))
def gap(e):
    return expand((x.H*G*e*x-y.H*G*e*y)[0])
def derivs(h,e,n):
    out = []
    for _ in range(n+1):
        out.append(gap(e))
        e = (I*(h*e-e*h)).applyfunc(expand)
    return out
a,b = symbols('a b',real=True)
h = a*p-b*a0
check('metric',G*h,h.H*G)
check('A slope',derivs(h,a0,1)[1],5*a/432)
check('D slope',derivs(h,d,1)[1],-85*b/3888)
z = derivs(h,L,5)
for value in z[:3]:
    check('initial',value,0)
check('cubic',z[3],-5*a*b*(2*a+b)/432)
check('exception',z[5].subs(b,-2*a),-5*a**5/288)
print('derivatives',z)
H = p-a0
r = sqrt(1-v)
check('minimal polynomial',H**3,r**2*H)
# t=tan(r*s/2) parametrizes the circle, with the missing point by continuity.
t = symbols('t',real=True)
sn,cs = 2*t/(1+t*t),(1-t*t)/(1+t*t)
U = eye(3)-I*sn/r*H+(cs-1)/r**2*H**2
check('unitary',U.H*G*U,G)
def evolved(e):
    return ((x.H*U.H*G*e*U*x-y.H*U.H*G*e*U*y)[0]).together().expand().cancel()
check("local mirror",evolved(d),-evolved(a0+s0/24))
check('transfer',evolved(a0),evolved(p))
check('A',evolved(a0),5*sn*cs/(432*r))
check('L',evolved(L),-5*sn*(1-cs)/(432*r**3))
for proj in (p,a0):
    control = eye(3)+(cs-1-I*sn)*proj
    check('single term',gap(G.inv()*control.H*G*L*control),0)
print('quarter turn L, D',evolved(L).subs(t,1),evolved(d).subs(t,1))
print('PASS')
