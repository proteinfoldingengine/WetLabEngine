"""Coordinator checks of the exact [273] signed review, not reviewer source."""
import sympy as S
I=S.I; Q=S.Rational; eta=1/S.sqrt(3); a,b=Q(9,14),Q(5,14)
z,x,u=[S.eye(3)[:,i] for i in range(3)]; Z=S.zeros(3,1); I2=S.eye(2)
def eq(A,B):
    D=A-B
    assert (D.applyfunc(S.simplify)==S.zeros(*D.shape) if isinstance(D,S.MatrixBase) else S.simplify(D)==0)
# Equality in coarse bound requires both x masses exhaustive; then g_u=0,
# contradicting lower bound. This checks the scalar constants, exact proof in receipt.
eq((22-24*b-a-22*b)/(21*a),Q(23,63))
eq(22-24*a,Q(46,7))
assert 22-24*a>0
# Arbitrary gaussian-rational rank-one rows, actual oriented K.
C=(z+I*x)*S.Matrix([[1,1+I]])
E=(x-I*u)*S.Matrix([[1-I,1]])
K=2*eta*S.Matrix([[0,0],[1,0]])
P=C.H*C*(C.H*C).pinv(); J=E.H*E*(E.H*E).pinv()
corner=(I2-P)*K*(I2-J)
eq(S.trace(corner.H*corner),Q(4,27))
eq(S.trace(C[:,0].H*C[:,0]),2)
eq(S.trace(E[:,1].H*E[:,1]),2)
assert (C.H*C).eigenvals()=={6:1,0:1}
assert (E.H*E).eigenvals()=={6:1,0:1}
# Flip oriented target -> exact completion without full inherited stocks claim.
C=S.Matrix.hstack(z,Z); E=S.Matrix.hstack(Z,x)
X=S.Matrix.hstack(Z,2*eta*z); Y=S.zeros(3,2)
eq(C.H*X+Y.H*E,K.T)
# (2,2) anchor-level only; actual Gram budget and weighted stock means.
R1=S.Matrix.hstack(z,Z); R5=S.Matrix.hstack(Z,x)
W=22*(R1.H*R1+R5.H*R5)+21*eta*(R1.H*R5+R5.H*R1)
eq(24*I2-W,2*I2)
D=S.diag(a,b); eq(S.trace(D*R1.H*R1),a); eq(S.trace(D*R5.H*R5),b)
eq(S.trace(D*(R1.H*R5+R5.H*R1)),0)
assert (R1+eta*R5).rank()==(R5+eta*R1).rank()==2
print("Conservative-bound equality cannot attain g_u>=46/7; exact constants checked.")
print("Fresh Gaussian-rational rank-one corner norm squared 4/27, spectra {0,6}, both required columns nonzero.")
print("Flipped target completes abstract rank-(1,1); anchor-only rank-(2,2) passes stocks and Gram budget, not full completion.")

