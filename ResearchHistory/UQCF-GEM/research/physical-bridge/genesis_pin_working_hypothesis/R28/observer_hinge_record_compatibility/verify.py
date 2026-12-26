import sympy as s
from itertools import combinations, product
R=s.Rational; I=s.eye(2); Z=s.diag(1,-1); X=s.Matrix([[0,1],[1,0]])
count=0
def check(x):
 global count
 assert x
 count+=1
def eq(a,b): return all(s.simplify(x)==0 for x in a-b) if isinstance(a,s.MatrixBase) else s.simplify(a-b)==0
def P(v): return v*v.T
# inherited exact two-tile completion; rotate suffix about shared x1
T=s.Matrix([[-R(1,3),-2*s.sqrt(2)/3,0],[2*s.sqrt(2)/3,-R(1,3),0],[0,0,1]])
x0=s.Matrix([1,0,0]); x1=T*x0; x2=T*x1; y0=s.Matrix([R(1,4),-R(1,3),s.sqrt(119)/12]); y1=T*y0
orig=[x0,x1,x2,y0,y1]; edges=[(0,1),(0,3),(1,3),(1,2),(1,4),(2,4)]
for c,t in [(1,0),(0,1),(R(3,5),R(4,5)),(R(4,5),R(3,5)),(R(5,13),R(12,13))]:
 K=s.Matrix([[0,-x1[2],x1[1]],[x1[2],0,-x1[0]],[-x1[1],x1[0],0]])
 U=c*s.eye(3)+(1-c)*P(x1)+t*K
 a=[x0,x1,U*x2,y0,U*y1]; check(eq(U.T*U,s.eye(3)))
 for v in a: check(eq(v.dot(v),1))
 for i,j in edges: check(eq(a[i].dot(a[j])**2,orig[i].dot(orig[j])**2))
 for i,j in combinations(range(5),2): check(not eq(a[i].dot(a[j])**2,1))
 n=s.Matrix([0,0,1]); m=U*n; check(eq(n.dot(m),c)); check(eq((P(n)*P(m)-P(m)*P(n)).norm()**2,2*c*c*t*t))
 for v in a: check(eq(s.eye(3)*v,v))
# exact unbiased joint effects on span, including abstract limiting endpoints
for c,t in [(R(1),R(0)),(R(0),R(1)),(R(3,5),R(4,5)),(R(4,5),R(3,5)),(R(5,13),R(12,13)),(R(12,13),R(5,13))]:
 A=Z; B=(2*c*c-1)*Z+2*c*t*X; crit=1/(c+t)
 for eta in sorted(set([R(0),crit/2,crit,(1+crit)/2,R(1)])):
  k=eta*(c-t)
  G={(a,b):((1+a*b*k)*I+eta*(a*A+b*B))/4 for a,b in product([-1,1],repeat=2)}
  check(eq(sum(G.values(),s.zeros(2)),I))
  check(eq(G[1,1]+G[1,-1],(I+eta*A)/2)); check(eq(G[1,1]+G[-1,1],(I+eta*B)/2))
  ok=all(g.trace()>=0 and g.det()>=0 for g in G.values()); check(ok==(eta<=crit))
  if eta>crit: check(eta*(c+t)>1)
 print('c=',c,'threshold=',crit)
print('assertions=',count,'failures=0')
