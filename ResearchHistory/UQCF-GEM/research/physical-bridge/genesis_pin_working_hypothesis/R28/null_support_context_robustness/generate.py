import json, sympy as s
from itertools import product
I=s.eye(5); r,w,h=I[:,0],I[:,3],I[:,4]
R=s.diag(1,1,1,0,0); H=I-R; K=r*r.T+H
def P(v): return v*v.conjugate().T
def hs(M): return s.simplify(s.trace(M.conjugate().T*M))
def op2(M): return max(M.conjugate().T.__mul__(M).eigenvals(),key=lambda x:float(x))
def C(A,B): return A*B-B*A
def pos(A): return min(A.eigenvals(),key=lambda x:float(x))>=0 and max(A.eigenvals(),key=lambda x:float(x))<=1
def frac(x): return str(s.factor(x))
rows=[]
for d,c,t in product([s.Rational(9,25),s.Rational(16,25),s.Rational(25,169)],[s.S.One,s.Rational(9,25),s.Rational(25,169)],[s.S.Zero,s.Rational(1,2),s.S.One]):
 u=s.sqrt(d)*r+s.sqrt(1-d)*w; v=s.sqrt(1-d)*r-s.sqrt(d)*w
 b=s.Rational(3,5)*v+s.Rational(4,5)*h; z=s.Rational(3,5)*v-s.Rational(4,5)*h
 E=P(u)+d*(R-P(r)); a=s.sqrt(c)*r+s.sqrt(1-c)*I[:,1]; A=P(a)
 q=(r.T*b)[0]**2; g=(b.T*z)[0]; assert 0<q<1 and 1-g*g>0 and (1-q)**2>(g-q)**2
 assert pos(E) and E*b==s.zeros(5,1) and E*z==s.zeros(5,1) and E*u==u
 for x in (b,z):
  rho=P(x); sig=R*rho*R+H*rho*H
  assert s.trace(E*sig)==2*q*d
  assert s.trace((E/2)*sig)==q*d
  assert s.trace(I*rho)==1
 exact=C(A,E); assert hs(exact)==2*c*d*(1-d); assert op2(exact)==c*d*(1-d)
 # permutation, conjugation and opposite flag controls
 B=I.copy(); B[:,1],B[:,2]=I[:,2],I[:,1]
 assert hs(C(B*A*B.T,B*E*B.T))==hs(exact)
 assert hs(C(A.conjugate(),E.conjugate()))==hs(exact)
 assert hs(C(A,I-E))==hs(exact)
 assert hs(C(A,E/2))==hs(exact)/4
 # K-only context reduction; interpolation between calibrated compression and its pinch
 M=c*P(r); U=P(u); pin=U*M*U+(K-U)*M*(K-U); approx=(1-t)*M+t*pin
 assert pos(approx)
 err=op2(approx-M); comm=op2(C(approx,E))
 assert err==t*t*c*c*d*(1-d) and comm==(1-t)**2*c*c*d*(1-d)
 rows.append([frac(x) for x in (d,c,t,q,g,2*q*d,hs(exact),op2(exact),err,comm)])
for d in (s.S.Zero,s.S.One):
 u=s.sqrt(d)*r+s.sqrt(1-d)*w; E=P(u)+d*(R-P(r)); assert hs(C(P(r),E))==0
print(json.dumps(rows,separators=(',',':')))
