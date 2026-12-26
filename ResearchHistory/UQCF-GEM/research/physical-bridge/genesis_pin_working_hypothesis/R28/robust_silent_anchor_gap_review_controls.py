import sympy as S
Q=S.Rational
z,x,u=[S.eye(3)[:,i] for i in range(3)]
eta=1/S.sqrt(3); a,b=Q(9,14),Q(5,14)
D=S.diag(a,b); I=S.eye(2); Z=S.zeros(3,1)
mk=lambda p,q:S.Matrix.hstack(p,q)
simp=lambda M:M.applyfunc(S.simplify)
def eq(lhs,rhs): assert simp(lhs-rhs)==S.zeros(*lhs.shape) if isinstance(lhs,S.MatrixBase) else S.simplify(lhs-rhs)==0
def gram(R):
    return simp((sum((r.H*r for r in R),S.zeros(2))+21*(R[1].H*R[1]+R[5].H*R[5]+eta*(R[1].H*R[5]+R[5].H*R[1])))/24)
def phases(R):
    a0,a1,a2,a3,a4,a5=R
    return (simp((Q(3,2)*a1+eta*a5).H*a0),simp((Q(3,2)*a5+eta*a1).H*a3),simp(Q(3,2)*((a1+eta*a5).H*a2+a4.H*(a5+eta*a1))))
gp=(1+S.I*S.sqrt(2))/S.sqrt(3);gm=S.conjugate(gp)
M0=S.eye(6)[:,[4,1,0,5,2,3]]*S.diag(1,1,1,gp,gm,1)
R=[mk(M0[i,:3].T,M0[i,3:].T) for i in range(6)]
eq(phases(R)[2],S.Matrix([[0,S.sqrt(3)],[0,0]]));eq(gram(R),I)
R=[mk(z,Z),mk(x,Z),mk(Q(5,7)*x,S.sqrt(Q(4,49)/b)*z),mk(Z,z),mk(Z,Q(9,7)*x),mk(Z,x)]
for j,q in [(0,a),(1,a),(3,b),(5,b)]:eq(S.trace(D*R[j].H*R[j]),q)
eq(S.trace(D*(R[2].H*R[2]+R[4].H*R[4])),1)
eq(S.trace(D*(R[1].H*R[5]+R[5].H*R[1])),0)
eq(phases(R)[0],S.zeros(2));eq(phases(R)[1],S.zeros(2));eq(phases(R)[2][1,0],S.sqrt(3))
eq(gram(R),S.Matrix([[Q(48,49),7*S.sqrt(3)/24],[7*S.sqrt(3)/24,Q(254,245)]]))
eq(S.Matrix.hstack(*R[:3]).rank(),2)
eq(S.trace((gram(R)-I).H*(gram(R)-I)),Q(17708406,5880**2))
eq(Q(4,3)-Q(103607,80000),Q(9179,240000))
print("Coordinator exact [271]: swapped orientation M0 passes full swapped signed Kxu and Gram; no-Gram rejecting control passes stated D means, nulls, oriented entry, tag0 rank2 and exact Gram deviation; strict rational gap corroborated.")
