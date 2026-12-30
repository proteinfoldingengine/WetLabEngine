"""Targeted exact corroboration of review 7970547783; no sampling."""
import sympy as s
Q=s.Rational; a,b=Q(9,14),Q(5,14); r0=-2/s.sqrt(15); r1=-2/s.sqrt(5)
L=s.diag(s.sqrt(a),s.sqrt(b))*s.Matrix([[1,1],[-1,1]])/s.sqrt(2)*s.diag(s.sqrt(1-r0),s.sqrt(1+r0))
B0=s.Matrix([[a,-s.sqrt(3)/7],[-s.sqrt(3)/7,b]])
B1=s.Matrix([[a,-Q(3,7)],[-Q(3,7),b]])
lp=(1-r1)/(1-r0); lm=(1+r1)/(1+r0)
k=0
def ck(x):
 global k
 assert bool(x); k+=1
def eq(x,y):
 if isinstance(x,s.MatrixBase): ck((x-y).applyfunc(s.simplify)==s.zeros(*x.shape))
 else: ck(s.simplify(x-y)==0)
eq(L*L.T,B0);eq(L*s.diag(lp,lm)*L.T,B1)
eq(lp,(15-4*s.sqrt(3)+6*s.sqrt(5)-2*s.sqrt(15))/11)
eq(lm,(15-4*s.sqrt(3)-6*s.sqrt(5)+2*s.sqrt(15))/11)
ck(s.simplify(lp-1).is_positive);ck(s.simplify(1-lm).is_positive);ck(s.simplify(lm).is_positive)
I=s.eye(3); A=s.kronecker_product(L,I); C=s.diag(lp,lp,lp,lm,lm,lm);P=s.diag(1,1,1,0,0,0)
Z=s.kronecker_product(s.eye(2),I[:,0]*I[:,0].T); h=Q(17,108)
def rotation(co,si):
 U=s.eye(6);U[0,0]=U[4,4]=co;U[0,4]=-si;U[4,0]=si;return U
for co,si in [(Q(99,101),Q(20,101)),(0,1)]:
 U=rotation(co,si);eq(U.T*U,s.eye(6))
 eq(s.trace(P*(C-U*C*U.T)),(lp-lm)*si**2)
 eq(s.trace((U-s.eye(6)).T*(U-s.eye(6))),4*(1-co))
 N=A*U*Z*U.T*A.T
 wt=s.simplify(s.trace(N[:3,:3]));eq(wt,a-a*(-r0)*si**2)
 J=s.simplify(h*(wt/24+Q(7,8)*N[1,1]))
 if co:
  eq(wt,a-Q(240,71407)*s.sqrt(15));eq(J,Q(244817,41130432)-Q(1955,7711956)*s.sqrt(15))
  ck(s.simplify(J-h*a/24*(1-2*si)**2).is_positive)
 else: eq(wt,a-Q(3,35)*s.sqrt(15));eq(4*(1-co),4*si**2)
T=s.diag(1,1,1,Q(1,2),Q(1,2),Q(1,2))
eq(s.trace(P*(C-T*C*T.T)),0)
ck(C!=T*C*T.T);ck(T*T.T!=s.eye(6))
T2=s.diag(2,2,2,1,1,1)
eq(s.trace(P*(C-T2*C*T2.T))/(lp-lm),-9*lp/(lp-lm))
ck(s.simplify(-9*lp/(lp-lm)).is_negative)
print(f'{k} independent targeted exact checks passed: relative spectrum, cross-slot wt/J, singular polar endpoint, missing first-equality controls.')
