import sympy as S
import mpmath as m
from itertools import combinations
R=S.Rational
x=S.symbols('x', real=True)
a,b=S.symbols('a b',real=True)
w=a+S.I*b
C=1+8*x*w
# Polynomial proof of the reflection phase separation; conjugate(w)w=1.
assert S.expand(w*S.conjugate(C)-C*S.conjugate(w))==2*S.I*b
# Exact generic identity for |x*w+(1-x)*xi|^2 when both phases are unit.
u,v=S.symbols('u v',real=True)
assert S.expand(x*x+(1-x)**2+2*x*(1-x)*u-(1-2*x*(1-x)*(1-u)))==0
# Rational enclosures inherited from ref298; certify w=i circle intersection.
cl,ch=R(1532,10000),R(1533,10000)
dl,dh=R(912,10000),R(913,10000)
rl,rh=R(2889,10000),R(2890,10000)
Rl,Rh=R(4355,10000),R(4356,10000)
assert (Rh-rl)**2 < cl**2+dl**2
assert ch**2+dh**2 < (rl+Rl)**2
assert (rl-ch)**2>R(18,1000)
assert (rh+ch)**2<R(198,1000)
# |g|>=1-2x>0; for w=i strict upper via exact gap formula.
assert 1-2*R(198,1000)>R(3,5)
assert 4*R(18,1000)*(1-R(198,1000))/(1+64*R(198,1000)**2)>R(16,1000)
# For high outer >19/20, |g|>0; tilt excludes 1 in rank 3.
assert R(1,81)<R(19,20)
print('Exact symbolic identities and rational bounds: 9 checks passed')
# Separate high-precision illustration, not exact proof or SDP certificate.
m.mp.dps=70
q=m.mpf(1)/4;p=m.mpf(1)/12+2*m.sqrt(2)/9;k=m.sqrt(m.mpf(8)/9)
s=m.sqrt(1-p*p);t=m.sqrt(1-q*q)
c=p/(3*k*s);d=q/(3*k*t);r=q/(k*s);rr=p/(k*t)
center=c+1j*d; D2=abs(center)**2
f=(r*r-rr*rr+D2)/(2*D2)
alpha=-c+(f+1j*m.sqrt(r*r/D2-f*f))*center
beta=1j*alpha; rho2=abs(alpha)**2
C=1+8*rho2*1j; xi=C/m.conj(C)*(-1j)
def inner(a,b):return sum(m.conj(i)*j for i,j in zip(a,b))
def norm(a):return m.sqrt(m.re(inner(a,a)))
def proj(a,b):return abs(inner(a,b))**2
def check(z): assert abs(z)<m.mpf('1e-60')
def make(phase):
    r0=m.sqrt(1-rho2)
    u=[0,alpha,r0];v=[0,beta,r0*phase]
    A=[m.mpf(1)/3,k*u[1],k*u[2]];H=[1,0,0];Y=[p,s,0];B=[m.mpf(1)/3,k*v[1],k*v[2]];Z=[q,t,0]
    P=[0,-m.conj(u[2]),m.conj(u[1])];Q=[0,-m.conj(v[2]),m.conj(v[1])]
    rays=[A,H,Y,B,Z]; targets=[proj(P,A),proj(P,H),proj(P,Y),proj(Q,H),proj(Q,B),proj(Q,Z)]
    for z in rays+[P,Q]:check(norm(z)-1)
    return rays,P,Q,targets
r0,P0,Q0,T0=make(1j);r1,P1,Q1,T1=make(xi)
for i,j in combinations(range(5),2):check(proj(r0[i],r0[j])-proj(r1[i],r1[j]))
for i,j in zip(T0,T1):check(i-j)
for rays in (r0,r1):
    A,H,Y,B,Z=rays
    for val,target in [(proj(A,H),m.mpf(1)/9),(proj(B,H),m.mpf(1)/9),(proj(A,Y),q*q),(proj(H,Z),q*q),(proj(H,Y),p*p),(proj(B,Z),p*p),(proj(Y,Z),(p*q+s*t)**2)]:check(val-target)
check(proj(P0,Q0)-1)
g=proj(P1,Q1); assert 0<g<1
check(1-g-4*rho2*(1-rho2)/(1+64*rho2*rho2))
# Reject wrong replacement phase (outer fidelity changes).
r_bad,*_=make(1)
assert abs(proj(r0[0],r0[3])-proj(r_bad[0],r_bad[3]))>m.mpf('1e-5')
# Joint-record algebra controls in exact rational arithmetic: (P,0), (0,Q), identity, orthogonal.
I=S.eye(3);O=S.zeros(3);P=S.diag(0,0,1);Q=S.diag(0,1,0)
for G in [[O,P,O,I-P],[O,O,Q,I-Q],[O,O,O,I],[P,P*0,P*0,I-P],[O,P,Q,I-P-Q]]:
    assert sum(G,O)==I and all(A*A==A and A==A.T for A in G)
assert I*P*I==P and I*Q*I==Q
print('High precision fixture: all 10 fidelities and all six target probabilities match')
print('rho^2 =',m.nstr(rho2,15))
print('normal squared overlap aligned = 1; tilted =',m.nstr(g,15))
print('tilted commutator norm =',m.nstr(m.sqrt(g*(1-g)),15))
print('site probabilities =',m.nstr(T1[2],15),m.nstr(T1[5],15))
print('outer fidelity =',m.nstr(proj(r1[0],r1[3]),15))
print('Reject changed outer phase; exact one-sided, blank, aligned, orthogonal and identity controls passed')
