from sympy import Matrix, eye, zeros, diag, Rational as F, I, trace
from itertools import product

def eq(a,b):
    assert a==b, (a,b)

P=diag(1,0,1,0); R=eye(4)-P
rho=diag(F(3,8),F(3,8),F(1,8),F(1,8))
X=2*P*rho*P
assert trace(X)==1
rays=[Matrix([1,0]),Matrix([0,1]),Matrix([1,1]),Matrix([1,-1]),Matrix([1,I]),Matrix([3,4]),Matrix([4,3*I])]
projs=[v*v.conjugate().T/(v.conjugate().T*v)[0] for v in rays]
pinch=lambda Z:P*Z*P+R*Z*R
n=norm=balance=0
for q1,q2 in product(projs,repeat=2):
    Q=diag(q1,q2); A=R*Q*P; C=P*Q*P
    Y=Q*X*Q; Z=(eye(4)-Q)*X*(eye(4)-Q); D=Y-Z
    eq(D,Q*X+X*Q-X); eq(R*D*R,zeros(4)); eq(R*D*P,A*X)
    eq(P*D*P,C*X+X*C-X); eq(A.conjugate().T*A,C-C*C)
    eq(pinch(Y)==pinch(Z),C==P/2); eq(Y*Z,zeros(4)); n+=1
    w=trace(Y); v=trace(Z)
    if w and v:
        eq(pinch(Y/w)==pinch(Z/v),C==P/2); norm+=1
    if C==P/2:
        H=2*(A+A.conjugate().T)
        eq(H*H,eye(4)); eq(trace(H*(Y/w-Z/v)),2); balance+=1
    U=diag(1,I,-1,1)
    eq(pinch(U*D*U.conjugate().T),U*pinch(D)*U.conjugate().T)
    eq(pinch(-D),-pinch(D))
    eq(U*rho*U.conjugate().T,rho)
print('exact block cases:',n,'normalized:',norm,'balanced:',balance)
Q=diag(projs[2],projs[3]); A=R*Q*P; H=2*(A+A.conjugate().T)
Y=Q*X*Q; Z=(eye(4)-Q)*X*(eye(4)-Q)
eq(trace(R*Y*R),F(1,4)); eq(trace(R*Y*R)/2,F(1,8)); eq(pinch(Y),pinch(Z)); eq(trace(H*(2*Y-2*Z)),2)
# Noncommuting X and C: exact general M4 test (mathematical only).
X2=Matrix([[F(1,2),0,F(1,4),0],[0,0,0,0],[F(1,4),0,F(1,2),0],[0,0,0,0]])
Q=diag(projs[2],projs[5]); C=P*Q*P; D=Q*X2*Q-(eye(4)-Q)*X2*(eye(4)-Q)
assert C*X2!=X2*C; eq(P*D*P,C*X2+X2*C-X2); assert pinch(D)!=zeros(4)
# Scalar compression exact tradeoff on paired sectors.
for j in [2,5,6]:
    Q=diag(projs[j],projs[j]); c=Q[0,0]; Y=Q*X*Q/c; Z=(eye(4)-Q)*X*(eye(4)-Q)/(1-c)
    eq(trace(P*Y),c); eq(trace(P*Z),1-c); eq(trace(R*Y),1-c); eq(trace(R*Z),c)
print('inherited witness, noncommuting probe and scalar tradeoff: PASS')
# Pointwise identity on M4, not only spectral preservation.
for i,j in product(range(4),repeat=2):
    E=zeros(4); E[i,j]=1; eq(eye(4)*E*eye(4),E)
print('identity matrix units: 16/16; PASS')
