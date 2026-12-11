import sympy as s
from itertools import combinations,permutations,product
from functools import reduce
I=s.eye(3); I9=s.eye(9); J=s.I
P=lambda v:s.simplify(v*v.H/(v.H*v)[0])
V=s.Matrix(9,3,lambda a,j: int(a%3==j and a//3!=j))/s.sqrt(2)
K=s.kronecker_product
S=V*V.H
Q=s.diag(*[int(i!=j) for i in range(3) for j in range(3)])
count=0
def check(t):
 global count
 assert t
 count+=1
def eq(a,b):return s.simplify(a-b)==s.zeros(*a.shape)
def trR(X):return s.Matrix(3,3,lambda j,k:sum(X[3*i+j,3*i+k] for i in range(3)))
def trC(X):return s.Matrix(3,3,lambda i,k:sum(X[3*i+j,3*k+j] for j in range(3)))
def proj_rays(B):
 # Input only arbitrary basis of 3-dimensional subspace. Solve rank-one minors projectively.
 x=s.symbols('x0:3'); A=(B*s.Matrix(x)).reshape(3,3)
 pol=[s.expand(A.extract(a,b).det()) for a in combinations(range(3),2) for b in combinations(range(3),2)]
 rays=[]
 for k in range(3):
  subs={x[i]:0 for i in range(k)};subs[x[k]]=1
  rem=x[k+1:];pp=[s.expand(p.subs(subs)) for p in pol]
  if not rem: sols=[{}] if all(p==0 for p in pp) else []
  else: sols=s.solve(pp,rem,dict=True)
  for z in sols:
   assert all(t in z for t in rem)
   v=s.simplify(B*s.Matrix([subs.get(t,z.get(t)) for t in x])); rays.append(P(v))
 return rays

def reconstruct(B):
 rays=proj_rays(B);check(len(rays)==3)
 # Recover local rays, align record representatives by positive overlap with any anchor.
 Rs=[trC(p) for p in rays];Cs=[trR(p) for p in rays];rs=[]
 for R in Rs:
  j=next(j for j in range(3) if R[j,j]!=0)
  rs.append(s.simplify(R[:,j]/s.sqrt(R[j,j])))
 for i in (1,2):
  z=s.simplify((rs[0].H*rs[i])[0]);rs[i]=s.simplify(rs[i]*s.conjugate(z)/s.sqrt(z*s.conjugate(z)))
 for i,j in combinations(range(3),2):check(s.simplify((rs[i].H*rs[j])[0])==s.Rational(1,2))
 Es=[P(sum((rs[j] for j in range(3) if j!=i),s.zeros(3,1))-rs[i]) for i in range(3)]
 check(eq(sum(Es,s.zeros(3)),I));check(eq(sum(Cs,s.zeros(3)),I))
 for i in range(3):
  check(eq(Rs[i]*Es[i],s.zeros(3)));check(eq(Es[i]*Es[i],Es[i]));check(eq(Cs[i]*Cs[i],Cs[i]))
 for i,j in combinations(range(3),2):check(eq(Es[i]*Es[j],s.zeros(3)));check(eq(Cs[i]*Cs[j],s.zeros(3)))
 pairs=[K(Es[i],Cs[j])+K(Es[j],Cs[i]) for i,j in combinations(range(3),2)]
 return Es,Cs,pairs

def rot(a,b):
 U=I.copy();U[a,a]=U[b,b]=s.Rational(3,5);U[a,b]=-s.Rational(4,5);U[b,a]=s.Rational(4,5);return U
mixes=[I,s.Matrix([[1,2,0],[0,1,1],[1,0,1]]),s.Matrix([[1,J,1],[0,1,1],[1,0,2]])]
trans=[(I,I),(rot(0,1),rot(1,2)),(s.diag(1,J,-1)*rot(0,2),rot(0,1)*s.diag(J,1,-1))]
for U,W in trans:
 L=K(U,W);B=L*V;expectedQ=L*Q*L.H;expectedS=L*S*L.H
 for M in mixes:
  E,C,F=reconstruct(B*M)
  check(eq(sum(F,s.zeros(9)),expectedQ))
  check(eq(sum((K(E[i],C[i]) for i in range(3)),s.zeros(9)),I9-expectedQ))
  for i in range(3):
   # Compare recovered correspondence to original only AFTER reconstruction.
   j=next(j for j in range(3) if eq(C[i],P(W[:,j])))
   check(eq(E[i],P(U[:,j])))
  for f in F:check(f.rank()==2);check(eq(f*f,f))
  # Derived pair pinching on all nine logical basis matrix units compared to supplied sign twirl.
  G=[s.diag(a,b,1) for a,b in product([-1,1],repeat=2)]
  for i,j in product(range(3),repeat=2):
   Y=B[:,i]*B[:,j].H
   out=sum((f*Y*f for f in F),s.zeros(9))
   expected=L*sum((K(g,g)*V[:,i]*V[:,j].H*K(g,g) for g in G),s.zeros(9))*L.H/4
   check(eq(out,expected))
  # Quiet adverse witness: original writer basis state is disturbed.
  Y=B[:,0]*B[:,0].H;out=sum((f*Y*f for f in F),s.zeros(9))
  check(s.simplify(s.trace((expectedQ-expectedS)*out))==s.Rational(1,2))
  check(not eq(out,Y))
# Direct no-go witness for each original first local coordinate-plane instrument
for a,b in permutations(range(3),2):
 p=s.zeros(9,1);p[3*a+b]=1;q=s.zeros(9,1);q[3*b+a]=1
 for side in (0,1):
  for i in range(3):
   A=(I-P(I[:,i]))/s.sqrt(2);op=K(A,I) if side==0 else K(I,A)
   probs=[s.simplify((v.H*op.H*op*v)[0]) for v in (p,q)]
   check(probs==([0,s.Rational(1,2)] if i==(a if side==0 else b) else [s.Rational(1,2),0] if i==(b if side==0 else a) else [s.Rational(1,2)]*2))
print('PASS',count,'exact assertions; 9 subspace basis cases, 81 writer-matrix-unit comparisons, 36 local outcome controls; quiet leakage 1/2')
