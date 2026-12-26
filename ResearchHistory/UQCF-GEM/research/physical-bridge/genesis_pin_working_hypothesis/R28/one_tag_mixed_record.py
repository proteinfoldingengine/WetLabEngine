"""Exact conditional one-tag mixed-record theorem checks.
No numerical campaign; named exact matrices in independent coefficient coordinates.
Source Gram follows N(X)=7X/8+Tr(X)I/24 and <n|z>=1/sqrt(3).
Coefficient covariance equality is equivalent to physical RO equality because V has full column rank.
"""
import sympy as s
q=s.Rational
I=s.eye(3); z,x,u=I.columnspace()
G0=I/24+q(7,8)*x*x.H; G1=I/24+q(7,8)*u*u.H
G01=q(7,8)/s.sqrt(3)*x*u.H
G=G0.row_join(G01).col_join(G01.H.row_join(G1))
h=q(17,108)
F0=h*G0
F=F0.row_join(s.zeros(3)).col_join(s.zeros(3,6))
g=(z+u)/s.sqrt(2); L=(I+g*g.H)/s.sqrt(2)
r0=L*x; r1=L*u
H=(r0*r0.H).row_join(r0*r1.H/s.sqrt(3)).col_join((r1*r0.H/s.sqrt(3)).row_join(r1*r1.H))
K=(h*r0*r0.H).row_join(s.zeros(3)).col_join(s.zeros(3,6))
def simp(M): return M.applyfunc(s.simplify)
def eq(A,B): return simp(A-B)==s.zeros(*A.shape)
def gram(M,G):
 N=simp(M.H*G*M)
 return s.Matrix(2,2,lambda i,j:s.simplify(s.trace(N[3*i:3*i+3,3*j:3*j+3])))
def pair(M,G,P=z):
 N=simp(M.H*G*M)
 return s.Matrix(2,2,lambda i,j:s.simplify((P.H*N[3*i:3*i+3,3*j:3*j+3]*P)[0]))
def v(B,M): return s.simplify(s.trace(B*M))
def matrix(A,D,C):return A.row_join(C).col_join(s.zeros(3).row_join(D))
def cov(M,B): return simp(M*s.kronecker_product(B,I)*M.H)
def unit(U):return eq(U.H*U,I)
checks=0
def ck(test):
 global checks
 assert bool(test); checks+=1
def analyze(B,A,D,require_isometry=True,quiet=False):
 a,b,c=B[0,0],B[1,1],B[0,1]
 ck(B.det()>0); ck(unit(A));ck(unit(D))
 C=simp(c/b*(D-A));M=matrix(A,D,C)
 ck(eq(cov(M,B),s.kronecker_product(B,I)))
 ck(eq(M[3:6,:3],s.zeros(3))) # first pure old n tag
 if require_isometry:ck(eq(gram(M,G),s.eye(2)))
 f=a-s.Abs(c)**2/b;g=s.Abs(c)**2/b
 t=s.simplify(f*s.Abs((x.H*A*z)[0])**2+g*s.Abs((x.H*D*z)[0])**2)
 J=v(B,pair(M,F));S=v(B,pair(M,K));d=v(B,gram(M,H))
 ck(J==s.simplify(h*(a/24+q(7,8)*t)));ck(S==s.simplify(h*t/2))
 ck(d==q(1,2)+q(3,4)*(1-a));ck(J==a*h/24+q(7,4)*S)
 ck(J>=a*h/24);ck(J<=a*h*q(11,12))
 if quiet:ck(S==0);ck(J==a*h/24)
 return M,J,S,d
ck(G.det()>0) # six source components independent
B0=s.Matrix([[q(9,14),-s.sqrt(3)/7],[-s.sqrt(3)/7,q(5,14)]])
B1=s.Matrix([[q(9,14),-q(3,7)],[-q(3,7),q(5,14)]])
B2=s.eye(2)/2
B3=s.Matrix([[q(1,3),s.I/5],[-s.I/5,q(2,3)]])
swap=s.Matrix([[0,1,0],[1,0,0],[0,0,1]])
U=s.Matrix([[q(3,5),0,4*s.I/5],[0,1,0],[4*s.I/5,0,q(3,5)]])
for B in [B0,B1,B2,B3]:
 for A in [I,swap,U]: analyze(B,A,A,quiet=(A!=swap))
# Explicit coherent-prior construction; D_{ux}=sin(theta), A=I.
# Orthogonality condition beta*(tr(G0 D)-1)+tr(G01 D)=0.
beta=B0[0,1]/B0[1,1]
t=s.simplify(q(7,8)/s.sqrt(3)/(beta*q(23,24)))
ck(t==-q(35,46))
cs=s.simplify((1-t*t)/(1+t*t));sn=s.simplify(2*t/(1+t*t))
D=s.Matrix([[1,0,0],[0,cs,-sn],[0,sn,cs]])
M,J,S,d=analyze(B0,I,D,quiet=True)
ck(cs==q(891,3341));ck(sn==-q(3220,3341))
ck(not eq(M[:3,3:],s.zeros(3))) # second old tag not separately retained
ck(not eq(cov(M,s.eye(2)/2),s.eye(6)/2)) # full channel differs
ck(J==q(17,4032));ck(d==q(43,56))
# Equal B0 and pure first old tag, different full channel; global recovery via isometry.
# Named diagonal-prior independent column gauges, full channel difference only cross terms.
Md,Jd,Sd,dd=analyze(B2,I,-I,quiet=True)
ck(not eq(cov(Md,s.ones(2)/2),s.kronecker_product(s.ones(2)/2,I)))
# The same coherent alternate fails the other archived prior equality: not a common certificate across inputs.
ck(not eq(cov(M,B1),s.kronecker_product(B1,I)))
# Drop first tag: [254] exact silent control, full mixed equality remains.
P=s.eye(6)[:,[3,1,2,4,0,5]]
ck(eq(cov(P,B2),s.eye(6)/2));ck(eq(gram(P,G),s.eye(2)))
ck(not eq(P[3:6,:3],s.zeros(3)));ck(v(B2,pair(P,F))==0)
ck(v(B2,pair(P,K))==0);ck(v(B2,gram(P,H))==q(7,8))
# Co-permutation output slots and paired pointer selector preserves all scalar values.
Q=s.diag(swap,swap); Mp=M*Q
ck(eq(cov(Mp,B0),cov(M,B0)));ck(eq(gram(Mp,G),s.eye(2)))
ck(v(B0,pair(Mp,F,swap*z))==J)
ck(v(B0,pair(Mp,K,swap*z))==S)
print("coherent original_raw: one pure tag, same full RO, unequal channel, second tag changed")
print("cos(theta)",cs,"sin(theta)",sn,"J",J,"selected mass",S,"density",d)
print("diagonal and complex controls, same-input bound, dropped tag silent, co-permutation")
print("PASS",checks,"exact assertions")
