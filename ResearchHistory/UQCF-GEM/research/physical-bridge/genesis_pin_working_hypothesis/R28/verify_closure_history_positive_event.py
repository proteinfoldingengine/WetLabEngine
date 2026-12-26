"""Exact author controls for closure-only history theorem, not independent review."""
import itertools,json,sympy as s
R=s.Rational
I=s.eye(3)
z,x,u=[I[:,i] for i in range(3)]
P=lambda a:a*a.H
Q=I-P(z)
n1=z+x
n2=z+x+u
p0=Q;p1=I-P(n1)/2;p2=I-P(n2)/3
K=(I-p0,(I-p1)*p0,(I-p2)*p1*p0,(I-p0)*p2*p1*p0,p0*p2*p1*p0)
C=K[4].H*K[4]; G=K[2].H*K[2]
classes=(K[:4],K[4:])
apply=lambda ks,r:sum((k*r*k.H for k in ks),s.zeros(3))
dual=lambda ks,e:sum((k.H*e*k for k in ks),s.zeros(3))
count=0
def eq(a,b):
 global count
 d=a-b
 assert (d==s.zeros(*d.shape) if isinstance(d,s.MatrixBase) else s.simplify(d)==0),(a,b)
 count+=1
def yes(a):
 global count
 assert bool(a),a
 count+=1
eq(dual(K,I),I);eq(G,P(u)/3);eq(C[1:,1:],s.Matrix([[R(1,4),-R(1,6)],[-R(1,6),R(5,9)]]))
eq(K[1]*x,n1/2);eq(K[1]*n1,n1/2)
eq(K[4]*x,x/2);eq(K[4]*n1,x/2)
eq(K[0]*n1,z);eq(K[0]*z,z)
eq(K[4]*z,s.zeros(3,1));eq(K[1]*z,s.zeros(3,1))
A=dual(K,Q)
eq(A,s.diag(0,1,1)*A*s.diag(0,1,1))
eq(A[1:,1:],s.Matrix([[R(1,2),-R(1,6)],[-R(1,6),R(7,9)]]))
r=(23+s.sqrt(61))/36
eq(A[1:,1:].charpoly().as_expr().subs({A[1:,1:].charpoly().gen:r}),0)
yes(r<1)
# Rational independent upper bound: Q M* Q <= (7/8)Q.
B=R(7,8)*I[1:,1:]-A[1:,1:]
yes(B[0,0]>0 and B.det()>0)
# Verify all binary prefix probabilities from x via direct Schrödinger and
# backward effects, plus a single explicit Kraus path and terminal tail.
rows=[]
for n in range(9):
 probs=[]
 for w in itertools.product((0,1),repeat=n):
  rho=P(x); E=I; v=x
  for b in w:
   rho=apply(classes[b],rho)
   v=K[4 if b else 1]*v
  for b in reversed(w): E=dual(classes[b],E)
  p=s.trace(rho);eq(p,(x.H*E*x)[0])
  path=(v.H*v)[0]
  eq(path,R(1,4)**n*(2 if w and w[-1]==0 else 1))
  yes(p>=path>0)
  terminal=K[0]*K[1]*v
  # Every word followed by only zeros: two extra zeros absorb into z.
  eq(terminal,z/R(2**(n+1)))
  tail=(terminal.H*terminal)[0];eq(tail,R(1,4)**(n+1))
  yes(p>=tail)
  probs.append(p)
 eq(sum(probs),1)
 rows.append(dict(depth=n,words=len(probs),min_probability=str(min(probs)),witness_lower=str(R(1,4)**n),tail_lower=str(R(1,4)**(n+1))))
# G-resolving control and signed mass estimator from ref221.
eq((x.H*G*x)[0],0);eq((u.H*G*u)[0],R(1,3))
F=[C]
for _ in range(2):F.append(dual(K,F[-1]))
eq(R(162,89)*(F[0]-5*F[1]+6*F[2]),G)
eq((x.H*(F[1]-C/2)*x)[0],0)
eq((x.H*(C-C/2)*x)[0],R(1,8)) # identity continuation invalidates ref221 contrast
# Conjugate all K and x by fixed unitary; label exchange only recodes words.
V=s.Matrix([[0,0,s.I],[1,0,0],[0,1,0]])
eq(V.H*V,I);eq(dual(tuple(V*k*V.H for k in K),V*Q*V.H),V*A*V.H)
eq((V*x).H*(V*G*V.H)*(V*x),s.zeros(1))
# Named source witness using frozen c0 and G: original/focus/idle.
# With G zero, PSD implies u row/column zero; C gives rho_xx=4*c0.
g=0;c0=R(3,22);eq(4*c0,R(6,11))
# All code is exact, no PR365 numerical campaign rerun.
print(json.dumps(dict(checks=count,active_dual=str(A),eigenvalue=str(r),rational_bound="7/8",finite=rows,named_silent_x_population="6/11",resolved_G_x="0",resolved_G_u="1/3"),indent=2,sort_keys=True))
