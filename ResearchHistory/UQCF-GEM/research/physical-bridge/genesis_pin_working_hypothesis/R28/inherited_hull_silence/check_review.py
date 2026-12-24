import sympy as s
R=s.Rational
z,x,u=[s.eye(3)[:,i] for i in range(3)]
n=(z+x+u)/s.sqrt(3)
d=(x+u)/s.sqrt(2)
T=d.row_join(z)
N=n.row_join(z)
B=s.Matrix([[9,-s.sqrt(12)],[-s.sqrt(12),5]])/14
def mat(X): return X.applyfunc(s.simplify)
def old(E,B=B):
 A=s.matrix_multiply_elementwise(B,E.T)
 X=N*A*N.H
 return mat(X/s.trace(X))
def check(A,B): assert mat(A-B)==s.zeros(*A.shape)
center=T*T.H/2
E=s.Matrix([[R(2,3),1],[1,R(6,5)]])
assert E.det()==-R(1,5)
check(old(E),center)
print("Indefinite effect: det=-1/5; conditional center attained; positivity essential")
for t in [s.sqrt(15),4,5]:
 Bp=s.Matrix([[9,-t],[-t,5]])/14
 Ep=s.Matrix([[R(5,9),5/(s.sqrt(3)*t)],[5/(s.sqrt(3)*t),1]])
 assert Bp.is_positive_semidefinite and Ep.is_positive_semidefinite
 check(old(Ep,Bp),center)
print("k>=g: three PSD center-attaining boundary/above-boundary effects")
L=s.kronecker_product(x,n).row_join(s.kronecker_product(u,z))
raw=L*B*L.H
Q=s.eye(3)-z*z.H
P1=s.eye(3)-(z+x)*(z+x).H/2
P2=s.eye(3)-n*n.H
C=Q*P2*P1*Q
def partial(Y): return mat(sum((Y[3*i:3*i+3,3*i:3*i+3] for i in range(3)),s.zeros(3)))
q=(u+z)/s.sqrt(2);K=(s.eye(3)+q*q.H)/s.sqrt(2)
V=s.kronecker_product(K,s.eye(3));Y=mat(V*raw*V.H);rho=mat(partial(Y)/s.trace(Y))
H=s.kronecker_product(z*z.H,C)
assert s.simplify(s.trace(H*Y*H.H))==0
assert s.simplify(s.trace((T.H*rho*T-s.eye(2)/2)**2)/2)==R(649,7396)
print("Blind ray: zero closure, distance sqrt(649)/86")
U=s.Matrix([[R(3,5),R(4,5),0],[-R(4,5),R(3,5),0],[0,0,s.I]])
check(U.H*U,s.eye(3))
W=s.kronecker_product(U,s.eye(3))
check(partial(W*raw*W.H),partial(raw))
D=sum((s.kronecker_product(p*p.H,s.eye(3))*raw*s.kronecker_product(p*p.H,s.eye(3)) for p in [z,x,u]),s.zeros(9))
check(partial(D),partial(raw))
print("Pointer unitary and dephasing retain unread old marginal")
