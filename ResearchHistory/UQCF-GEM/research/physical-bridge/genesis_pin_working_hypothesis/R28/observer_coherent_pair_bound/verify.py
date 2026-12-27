import sympy as s
I=s.I
checks=0
def ck(x):
 global checks
 assert x
 checks+=1
def adj(x):return x.conjugate().T
def hs(x):return s.simplify(s.trace(adj(x)*x))
def red(x,d,e,side):
 if side==0:return s.Matrix(d,d,lambda a,b:sum(x[a*e+k,b*e+k] for k in range(e)))
 return s.Matrix(e,e,lambda a,b:sum(x[k*e+a,k*e+b] for k in range(d)))
def audit(u,v,d,e):
 ck((adj(u)*u)[0]==1);ck(s.simplify((adj(v)*v)[0])==1);ck((adj(u)*v)[0]==0)
 r=u*adj(u);q=v*adj(v);x=u*adj(v)
 for j in range(2):
  a,b=red(r,d,e,j),red(q,d,e,j);X=red(x,d,e,j)
  ck(s.simplify(a-b)==s.zeros(a.rows))
  p=s.trace(red(r,d,e,1-j)*red(q,d,e,1-j))
  ck(s.simplify(hs(X)-p)==0)
  H=X+adj(X);K=I*(X-adj(X))
  ck(s.simplify(hs(H)+hs(K)-4*p)==0)
  ck(s.simplify(max(hs(H),hs(K))-2*p)>=0)
  # Differences of normalized orthogonal coherent alternatives.
  for phase,target in [(1,H),(-I,K)]:
   w=(u+phase*v)/s.sqrt(2);z=(u-phase*v)/s.sqrt(2)
   ck(s.simplify(red(w*adj(w)-z*adj(z),d,e,j)-target)==s.zeros(a.rows))
  if d==e==2:
   ck(s.simplify(a)==s.eye(2)/2);ck(s.simplify(hs(H)+hs(K))==2)
 return [str(hs(red(x+adj(x),d,e,j))) for j in range(2)]
# Bell pairs, four relative phases, exact rational unit phases.
bell=[s.Matrix(v)/s.sqrt(2) for v in [(1,0,0,1),(1,0,0,-1),(0,1,1,0),(0,1,-1,0)]]
phases=[1,-1,I,-I,(3+4*I)/5,(5+12*I)/13]
count=0
for k,u in enumerate(bell):
 for l,v in enumerate(bell):
  if k==l:continue
  for ph in phases:
   audit(u,ph*v,2,2);count+=1
# d=3 example with a cube-root relative phase: no fixed quadrature is privileged.
w=-s.Rational(1,2)+I*s.sqrt(3)/2
u=s.zeros(9,1);v=s.zeros(9,1)
for k in range(3):u[4*k]=1/s.sqrt(3);v[4*k]=s.expand(w**k)/s.sqrt(3)
u=s.simplify(u);v=s.simplify(v)
# audit symbolic simplification of cross terms separately
X=red(u*adj(v),3,3,0)
ck(s.simplify((adj(u)*v)[0])==0);ck(s.simplify(hs(X))==s.Rational(1,3));ck(s.simplify(hs(X+adj(X))+hs(I*(X-adj(X))))==s.Rational(4,3))
# Real-coefficient negative control, both marginals silent for all rational real mixtures.
u=bell[0];v=I*bell[1]
for a,b in [(1,0),(0,1),(s.Rational(3,5),s.Rational(4,5)),(s.Rational(5,13),s.Rational(12,13))]:
 z=a*u+b*v
 for j in range(2):ck(s.simplify(red(z*adj(z),2,2,j))==s.eye(2)/2)
# A complex quadrature produces two perfectly distinguishable local pure states.
for j in range(2):
 z=(u+I*v)/s.sqrt(2);w=(u-I*v)/s.sqrt(2)
 r=red(z*adj(z),2,2,j);q=red(w*adj(w),2,2,j)
 ck(r*q==s.zeros(2));ck(s.trace(r)==s.trace(q)==1)
# Mixed predecessor: same marginals, distinct correlations.
Z=s.diag(1,-1);P=s.kronecker_product(Z,Z)
for j in range(2):ck(red((s.eye(4)+P/2)/4,2,2,j)==red((s.eye(4)-P/2)/4,2,2,j)==s.eye(2)/2)
print(f'PASS: {checks} exact assertions; {count} ordered Bell pair/phase cases; qutrit, real closure, mixed controls')
