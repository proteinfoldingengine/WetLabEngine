# Independent small-coordinate control; no imports from verify.py.
import sympy as S
from sympy import Matrix as M, Rational as R, sqrt, I, conjugate
def simpl(x): return S.simplify(S.expand(x))
def mm(x): return x.applyfunc(simpl)
def eq(a,b): return mm(a-b)==S.zeros(*a.shape) if isinstance(a,S.MatrixBase) else simpl(a-b)==0
# One exact singleton h context, with b,z full-pair overlap i/3.
# Its 3D model is isometric to the corresponding three-ray subspan of the full admitted W fixture.
g=I/3;q=R(1,3);x=sqrt(1-q)
h=M([1,0,0]);b=M([sqrt(q),x,0])
z2=(g-q)/x;z=M([sqrt(q),z2,sqrt(simpl(1-q-z2*conjugate(z2)))])
assert eq((b.H*z)[0],g) and eq((b.H*b)[0],1) and eq((z.H*z)[0],1)
P=h*h.H;H=S.eye(3)-P
delta=b*b.H-z*z.H
# Compute the exact FAR target operator using g and compare sign/wrong pair.
Mfar=mm(-R(1,3)*delta)
assert not eq(Mfar,R(1,3)*delta)
assert not eq(Mfar,-R(1,3)*(h*h.H-z*z.H))
K=mm(H*Mfar*H)
# Diagonalize directly using characteristic polynomial in orthonormal coordinates.
ev=K.eigenvals();lam=sqrt(S.trace(K*K)/2).simplify()
assert set(ev)=={0,lam,-lam}
E=mm((S.eye(3)+K/lam)/2)
assert eq(E*P,P*E) and eq((h.H*E*h)[0],R(1,2))
bp=H*b/x;zp=H*z/x
pb=simpl((bp.H*E*bp)[0]);pz=simpl((zp.H*E*zp)[0])
assert {pb,pz}=={(1+sqrt(R(1,2)))/2,(1-sqrt(R(1,2)))/2}
assert eq((bp.H*zp)[0],(g-q)/(1-q))
assert not eq((bp.H*zp)[0],g/(1-q))
# An unconditioned effect is not itself evidence of a history.
print("independent 3-ray coordinate control: q=1/3; common effect commute; exact eigenvalues 0,+/-norm; blind mass 1/2, complement gap sqrt(1/2); wrong sign/target/overlap rejected")
