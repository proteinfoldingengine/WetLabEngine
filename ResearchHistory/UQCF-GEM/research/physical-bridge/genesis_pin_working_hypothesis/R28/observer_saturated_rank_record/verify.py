"""Observer38: symbolic identities and high precision calibrated fixtures (not physical dynamics)."""
import sympy as S
import mpmath as m
r,c,c0,x=S.symbols('r c c0 x',real=True)
assert S.expand((1+64*r*r+16*c*r)-(65+16*c0) - 16*(r-1)*(4*(r+1)+c) -16*(c-c0))==0
A,B,C,D=S.symbols('A B C D',real=True)
assert S.expand((A*C-B*D)-(A*C+B*D)+2*B*D)==0
assert S.expand((1-x)**2-(r-x)**2-(1-r)*(1+r-2*x))==0
print('3 symbolic identities: PASS')
m.mp.dps=70
l=m.mpf(1)/3;k=m.sqrt(8*m.mpf(1)/9);p=m.mpf(1)/12+2*m.sqrt(2)/9;q=m.mpf(1)/4
s=m.sqrt(1-p*p);t=m.sqrt(1-q*q);cc=l*p/(k*s);dd=l*q/(k*t);rr=q/(k*s);RR=p/(k*t)
# alpha circles |alpha+c|=r, |alpha+conj(w)*d|=R
N=0
def ck(v):
 global N
 assert v
 N+=1
def close(a,b):ck(abs(a-b)<m.mpf('1e-60'))
def dot(a,b):return sum(m.conj(i)*j for i,j in zip(a,b))
def rays(a,b,z):
 X=abs(a)**2
 return [[1,0,0,0],[p,s,0,0],[q,t,0,0],[l,k*a,k*m.sqrt(1-X),0],[l,k*b,k*m.sqrt(1-X)*z,k*m.sqrt(1-X)*m.sqrt(max(0,1-abs(z)**2))]]
for w in [-1,1j]:
 w=m.mpc(w);center=-m.conj(w)*dd;v=center+cc;J=abs(v)**2;F=(J+rr*rr-RR*RR)/(2*J);G=m.sqrt(rr*rr/J-F*F)
 a=-cc+(F-1j*G)*v;b=w*a;X=abs(a)**2
 close(abs(a+cc),rr);close(abs(b+dd),RR);ck(0<X<m.mpf('.198'))
 orig=rays(a,b,w);old=[abs(dot(i,j))**2 for ni,i in enumerate(orig) for j in orig[ni+1:]]
 print('w='+str(complex(w)), 'x='+m.nstr(X,16),'alpha='+m.nstr(a,16))
 for i,aa in enumerate([a,m.conj(a)]):
  for j,bb in enumerate([b,m.conj(b)]):
   wp=m.conj(aa)*bb/X;cp=wp.real;co=w.real
   rad=(-cp+m.sqrt(cp*cp+64+16*co))/8
   close(1+64*rad**2+16*cp*rad,65+16*co)
   if i==j:close(rad,1);continue
   if rad>1+m.mpf('1e-60'):
    ck(cp<co);print(' crossed: no exact common record, r='+m.nstr(rad,16));continue
   ck(0<rad<1);zz=wp*(rad-X)/(1-X);ck(abs(zz)<1)
   R=rays(aa,bb,zz);new=[abs(dot(i,j))**2 for ni,i in enumerate(R) for j in R[ni+1:]]
   for u,vv in zip(old,new):close(u,vv)
   # explicit joint-outcome vectors (00,01,10,11,H)
   J0=X*rad;v0=[m.sqrt(J0),m.sqrt(X-J0),m.sqrt(X-J0),m.sqrt(1-2*X+J0),0]
   u0=[v0[0]/m.conj(aa),v0[1]/m.conj(aa),0,0,0];w0=[v0[0]/m.conj(bb),0,v0[2]/m.conj(bb),0,0]
   for e in [v0,u0,w0]:close(dot(e,e),1)
   close(dot(v0,u0),aa);close(dot(v0,w0),bb);close(dot(u0,w0),rad*wp)
   close(sum(abs(v0[k])**2 for k in [2,3]),1-X);close(sum(abs(v0[k])**2 for k in [1,3]),1-X)
   ck((1-rad)*(1+rad-2*X)>0)
   print(' crossed: exact construction (numeric replay), r='+m.nstr(rad,16),'B='+m.nstr(J0,16),'residual |z|='+m.nstr(abs(zz),16))
print(N,'high-precision checks: PASS')
