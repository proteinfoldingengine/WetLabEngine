"""Coordinator checks of signed Grok review 8019523379; exact finite algebra, no search."""
import sympy as s
q=s.Rational; eta=1/s.sqrt(3); a,b=q(9,14),q(5,14)
P=s.diag(1,1,0); D=s.diag(a,b); I=s.I
J=s.Matrix([[1,1],[1,-1]])/s.sqrt(2)
tau=2*eta*s.sqrt(a*b)
def sm(x): return x.applyfunc(s.simplify) if isinstance(x,s.MatrixBase) else s.simplify(x)
def norm(x): return sm(s.trace(x.H*x))
def eq(x,y): assert sm(x-y)==(s.zeros(*x.shape) if isinstance(x,s.MatrixBase) else 0),(x,y)
R=s.Matrix([[s.sqrt(a-q(1,20)),I*s.sqrt(q(1,20))],[0,0],[0,0]])
S=s.Matrix([[0,0],[0,0],[I*s.sqrt(q(1,15)),s.sqrt(b-q(1,15))]])
C=P*(R+eta*S); E=S+eta*R; A=C.H*C; B=E.H*E
H=s.Matrix([[-A[0,1]/(A[0,0]+B[0,0]),0],[1,0]])
Hp=J.H*H*J
for j in range(2):eq(norm((C*J*Hp)[:,j])+norm((E*J*Hp.H)[:,j]),q(4699,33600))
# A single-target saturating lift after dropping the zero diagonal.
F=norm(C[:,1])+norm(E[:,0]); U=s.zeros(3,2); V=s.zeros(3,2)
U[:,0]=tau*C[:,1]/F; V[:,1]=tau*E[:,0]/F
M=sm(C.H*U+V.H*E)
eq(M[1,0],tau);eq(norm(U)+norm(V),q(75,77));eq(M[0,0],I*s.sqrt(8715)/308)
# Releasing the plane passes this probe only (not proof of feasibility).
cost=sm(norm((R+eta*S)*H)+norm(E*H.H))
eq(cost,s.sqrt(10126)/5400+q(244571,648000)); assert (cost-tau**2).is_positive
Afull=(R+eta*S).H*(R+eta*S)
Hfull=s.Matrix([[-Afull[0,1]/(Afull[0,0]+B[0,0]),0],[1,0]])
refit=sm(norm((R+eta*S)*Hfull)+norm(E*Hfull.H))
eq(refit,s.sqrt(10126)/5540+q(8309,22160)); assert (refit-tau**2).is_positive
# Exact Schur reduction over the three zero target entries; H_ux=1.
T=[s.Matrix(2,2,lambda i,j: int(2*i+j==e)) for e in range(4)]
Q=s.Matrix(4,4,lambda i,j:sm(s.trace(T[i].H*(A*T[j]+T[j]*B))))
idx=[0,1,3]; block=Q.extract(idx,idx); v=Q.extract(idx,[2])
g=sm(Q[2,2]-(v.H*block.inv()*v)[0])
eq(g,q(24609241829,121431079350)+32863898*s.sqrt(10126)/60715539675)
assert (q(4699,16800)-g).is_positive
# M0 forward signed scalar obstruction.
M0=s.eye(6)[:,[4,1,0,5,2,3]]*s.diag(1,1,1,(1+I*s.sqrt(2))/s.sqrt(3),(1-I*s.sqrt(2))/s.sqrt(3),1)
Dh=s.diag(s.sqrt(a),s.sqrt(b))
R0,X,R2,R3,R4,S0=[s.Matrix.hstack(M0[j,:3].T,M0[j,3:].T)*Dh for j in range(6)]
PP=s.diag(0,1,1); C0=PP*(X+eta*S0);E0=S0+eta*X
eq(norm(C0[:,1])+norm(E0[:,0]),q(3,14));eq(tau**2-q(3,14),q(9,98))
print("Prior split: 4699/33600 each; dropped zero-diagonal lift norm 75/77, nonzero K_xx; plane removal passes this probe only.")
print("All-zero-entry Schur cost:",g,"; strict decrease.")
print("M0 forward scalar cap 3/14, deficit 9/98; exact checks passed.")
