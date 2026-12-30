# Coordinator corroboration of review 7968461288, no numerical sweep.
import sympy as s
R=s.Rational; K=s.kronecker_product; I=s.eye(3)
x,u,z=[I[:,j] for j in range(3)]
a,b=R(9,14),R(5,14); h=R(17,108)
G00=I/24+R(7,8)*x*x.T;G11=I/24+R(7,8)*u*u.T;G01=R(7,8)*x*u.T/s.sqrt(3)
G=G00.row_join(G01).col_join(G01.T.row_join(G11))
J=(h*G00).row_join(s.zeros(3)).col_join(s.zeros(3,6))
S=(h*x*x.T/2).row_join(s.zeros(3)).col_join(s.zeros(3,6))
count=0
def eq(a,b):
 global count
 d=a-b
 assert (all(s.simplify(v)==0 for v in d) if isinstance(d,s.MatrixBase) else s.simplify(d)==0)
 count+=1
for c,lam,det,expected in [(-s.sqrt(3)/7,R(11,14),R(33,196),R(31,21)),(-R(3,7),R(1,2)+s.sqrt(10)/7,R(9,196),R(13,7))]:
 B=s.Matrix([[a,c],[c,b]]); d=b-c*c/a; L=s.Matrix([[s.sqrt(a),0],[c/s.sqrt(a),s.sqrt(d)]]);A=K(L,I)
 eq(B.det(),det);eq(L*L.T,B)
 q=s.diag(1,0,1); Pwrong=s.diag(q,s.zeros(3)); Pright=s.diag(s.zeros(3),q)
 Nw=A*Pwrong*A.T; Nr=A*Pright*A.T
 eq(s.trace(Nw),expected);eq(s.trace(J*Nw),R(391,4032));eq(s.trace(J*Nr),0);eq(s.trace(S*Nr),0)
 P=s.Matrix([[1,0,0],[0,0,1],[0,1,0]]);U=K(s.eye(2),P)
 # Co-permute every state and effect, not merely Q.
 for N in (Nw,Nr):
  eq(s.trace(U*J*U.T*U*N*U.T),s.trace(J*N));eq(s.trace(U*S*U.T*U*N*U.T),s.trace(S*N))
 H=A.T*G*A
 v=K(L.T*s.eye(2)[:,0]/s.sqrt(a),x);w=K(L.T*s.eye(2)[:,1]/s.sqrt(b),u)
 eq((v.T*H*v)[0],R(299,504) if c==-s.sqrt(3)/7 else R(101,168))
 eq((w.T*H*w)[0],R(281,840) if c==-s.sqrt(3)/7 else R(293,840))
 eq(s.trace(H),1)
print(f'{count} exact independent corroboration checks passed: wrong tag=391/4032; full co-permutation of J and S; Ky Fan split; both priors.')
