"""Deterministic exact two-visible-state controls for R28, not empirical physics."""
import sympy as s
q=s.Rational; I=s.eye(3); z,x,u=I.columnspace()
a,b,h=q(9,14),q(5,14),q(17,108)
B0=s.Matrix([[a,-s.sqrt(3)/7],[-s.sqrt(3)/7,b]])
B1=s.Matrix([[a,-q(3,7)],[-q(3,7),b]])
Bp=s.Matrix([[a,s.sqrt(a*b)],[s.sqrt(a*b),b]])
Bm=s.Matrix([[a,-s.sqrt(a*b)],[-s.sqrt(a*b),b]])
Bs=[B0,B1,(B0+B1)/2,Bp,Bm]
G0=I/24+q(7,8)*x*x.H; G1=I/24+q(7,8)*u*u.H
G01=q(7,8)/s.sqrt(3)*x*u.H
G=G0.row_join(G01).col_join(G01.H.row_join(G1))
F=s.diag(h*G0,s.zeros(3)); K=s.diag(h*x*x.H/2,s.zeros(3))
g=(z+u)/s.sqrt(2); L=(I+g*g.H)/s.sqrt(2)
r0=L*x; r1=L*u
H=(r0*r0.H).row_join(r0*r1.H/s.sqrt(3)).col_join((r1*r0.H/s.sqrt(3)).row_join(r1*r1.H))
def simp(M): return M.applyfunc(s.simplify)
def eq(A,B): return simp(A-B)==s.zeros(*A.shape)
def pt(N): return s.Matrix(2,2,lambda i,j:s.simplify(s.trace(N[3*i:3*i+3,3*j:3*j+3])))
def cov(M,B,Q=I): return simp(M*s.kronecker_product(B,Q)*M.H)
def iso(M): return eq(pt(M.H*G*M),s.eye(2))
def val(N,F): return s.simplify(s.trace(N*F))
n=0
def ck(v):
 global n
 assert bool(v); n+=1
Sx=s.Matrix([[0,1,0],[1,0,0],[0,0,1]])
Su=s.Matrix([[0,0,1],[0,1,0],[1,0,0]])
D=s.diag(s.sqrt(a),s.sqrt(b)); H2=s.Matrix([[1,1],[1,-1]])/s.sqrt(2)
W=s.kronecker_product(D*H2,I)
def gauge(U,V): return simp(W*s.diag(U,V)*W.inv())
ck(G.det()>0); ck(B0.det()>0); ck(B1.det()>0)
# Independently construct nonorthogonal spectral projectors from B1 B0^-1.
Lr=simp(B1*B0.inv())
lam=list(Lr.eigenvals())
ck(len(lam)==2); P=simp((Lr-lam[1]*s.eye(2))/(lam[0]-lam[1])); R=s.eye(2)-P
ck(eq(P*P,P)); ck(eq(P+R,s.eye(2))); ck(eq(P*R,s.zeros(2)))
for B in Bs: ck(eq(P*B*R.H,s.zeros(2))); ck(eq(P*B*P.H+R*B*R.H,B))
for U,V in [(I,I),(Sx,Sx),(Su,Su),(I,Sx)]:
 M=gauge(U,V); ck(eq(cov(M,B0),s.kronecker_product(B0,I))); ck(eq(cov(M,B1),s.kronecker_product(B1,I)))
 # Explicit full covariance checks independent of analytical trace proof.
 physical=iso(M)
 ck(physical if U==V else not physical)
 for B in Bs:
  N=cov(M,B,z*z.H); ck(eq(pt(N),B))
  j,sel=val(N,F),val(N,K)
  ck(j==a*h/24+q(7,4)*sel); ck(j>=a*h/24); ck(j<=a*h*q(11,12))
  ck(val(cov(M,B),H)==q(1,2)+q(3,4)*(1-a))
  # simultaneous relabel pointer slots and selector
  Q=s.diag(Su,Su); ck(eq(cov(M*Q,B,Su*z*(Su*z).H),N))
  if U==V: ck(j==(h*a*q(11,12) if U==Sx else h*a/24))
 print("relative gauge", "common" if U==V else "different", "isometry",physical,"J at first prior",val(cov(M,B0,z*z.H),F))
# A one-prior silent permutation: globally isometric at I/2; fails inherited pair.
M=s.eye(6)[:,[3,1,2,4,0,5]]
ck(iso(M)); ck(eq(cov(M,s.eye(2)/2),s.eye(6)/2))
ck(val(cov(M,s.eye(2)/2,z*z.H),F)==0)
ck(not eq(cov(M,B0),s.kronecker_product(B0,I))); ck(not eq(cov(M,B1),s.kronecker_product(B1,I)))
# Repeated identical prior does not remove this silence.
ck(eq(cov(M,s.eye(2)/2),s.eye(6)/2))
print("one/repeated prior silent control; inherited pair rejects")
print("floor",a*h/24,"upper",h*a*q(11,12))
print("PASS",n,"exact assertions")
