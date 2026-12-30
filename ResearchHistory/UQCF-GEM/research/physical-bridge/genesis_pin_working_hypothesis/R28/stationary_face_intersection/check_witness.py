# Independent exact phase-potential verification, using Gaussian rational rays.
from itertools import product, permutations, combinations
from fractions import Fraction as F
import sympy as S
I=S.I; V=tuple(range(4)); T=tuple(combinations(V,3)); B=tuple(product(range(2),repeat=2)); O=(F(1),F(0))
def ph(a,b):
 a,b=F(a),F(b); d=abs(a) or abs(b); assert d; return a/d,b/d
def zph(z):return ph(*map(str,S.expand(z).as_real_imag()))
def mul(a,b):return ph(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def inv(a):return a[0],-a[1]
def div(a,b):return mul(a,inv(b))
def prod(a):
 x=O
 for v in a:x=mul(x,v)
 return x
def frame(z):return S.Matrix([[1,z],[-S.conjugate(z),1]])
Z=(0,1+I,1-I,2*I); W=(0,2,-1+I,1+I); A=list(map(frame,Z)); D=list(map(frame,W)); colors=((0,1),(1,1),(1,0),(0,0))
C={}
for e,h in B:
 for i,j in permutations(V,2):
  X=A[j]*A[i].H;Y=D[j]*D[i].H
  C[e,h,i,j]=tuple(tuple(div(inv(zph(Y[r,s])) if h else zph(Y[r,s]),inv(zph(X[r,s])) if e else zph(X[r,s])) for s in range(2)) for r in range(2))
# Construct explicit table using face flux and incident ratios.
c={}; flux={}
for i in V:
 j,*rest=[v for v in V if v!=i];c[i,j]=O
 for k in rest:
  b=colors[T.index(tuple(sorted((i,j,k))))];u=C[b+(i,j)];v=C[b+(i,k)]
  c[i,k]=div(div(v[0][1],v[0][0]),div(u[0][1],u[0][0]))
for t,b in zip(T,colors):flux[t]=prod(C[b+(i,j)][0][0] for i,j in zip(t,t[1:]+t[:1]))
R={}
for i,j in combinations(V,2):
 t=O if i==0 else flux[0,i,j]
 R[i,j]=tuple(tuple(prod((t,inv(c[j,i]) if r else O,c[i,j] if s else O)) for s in range(2)) for r in range(2));R[j,i]=tuple(tuple(inv(R[i,j][s][r]) for s in range(2)) for r in range(2))
 def unit(z):
  x,y=z;return (S.Rational(x)+I*S.Rational(y))/S.sqrt(S.Rational(x*x+y*y))
 X=A[j]*A[i].H;Y=D[j]*D[i].H
 X=X/S.sqrt(S.expand((X.H*X)[0,0]));Y=Y/S.sqrt(S.expand((Y.H*Y)[0,0]))
 Ynew=S.Matrix(2,2,lambda r,s:S.simplify(X[r,s]*unit(R[i,j][r][s])*S.sqrt(S.simplify(Y[r,s]*S.conjugate(Y[r,s])/(X[r,s]*S.conjugate(X[r,s]))))))
 assert (Ynew.H*Ynew-S.eye(2)).applyfunc(S.simplify)==S.zeros(2)
 print('edge',i,j,'t,c_i,c_j',*[tuple(map(str,z)) for z in (t,c[i,j],c[j,i])])
def passes(C,R,roles,b):
 nodes=list(product(roles,range(2)));f={nodes[0]:O}
 while len(f)<len(nodes):
  old=len(f)
  for i,s in list(f):
   for j,r in nodes:
    if i!=j and (j,r) not in f:f[j,r]=mul(div(R[i,j][r][s],C[b+(i,j)][r][s]),f[i,s])
  assert len(f)>old
 return all(div(R[i,j][r][s],C[b+(i,j)][r][s])==mul(f[j,r],inv(f[i,s])) for i,s in nodes for j,r in nodes if i!=j)
def allowed(C,R,t):return tuple(b for b in B if passes(C,R,t,b))
for t,b in zip(T,colors):
 assert allowed(C,R,t)==(b,);print('face',t,'orientations',allowed(C,R,t))
assert not allowed(C,R,V);print('whole orientations',allowed(C,R,V))
for pi in permutations(V):
 CC={b+(i,j):C[b+(pi[i],pi[j])] for b in B for i,j in permutations(V,2)};RR={(i,j):R[pi[i],pi[j]] for i,j in permutations(V,2)}
 assert all(allowed(CC,RR,t)==(colors[T.index(tuple(sorted(pi[i] for i in t)))],) for t in T)
 assert not allowed(CC,RR,V)
print('24 actual relabelings pass')
RR={(i,j):C[0,0,i,j] for i,j in permutations(V,2)};assert all(passes(C,RR,t,(0,0)) for t in (*T,V))
RR=dict(R);RR[0,1]=tuple(tuple(mul((0,1),x) for x in row) for row in R[0,1]);RR[1,0]=tuple(tuple(inv(RR[0,1][s][r]) for s in range(2)) for r in range(2));assert not passes(C,RR,T[0],colors[0]);print('uniform and reverse-consistent edge mutation controls pass')
for L in (Z,W):
 G=S.Matrix(4,4,lambda i,j:S.simplify(2*(1+L[j]*S.conjugate(L[i]))*(1+L[i]*S.conjugate(L[j]))/((1+L[i]*S.conjugate(L[i]))*(1+L[j]*S.conjugate(L[j])))-1));assert G.rank()==3;print('Gram',G)
rho=S.diag(S.Rational(3,8),S.Rational(3,8),S.Rational(1,8),S.Rational(1,8))
def norm(a):return a/S.sqrt(S.expand((a.H*a)[0,0]))
for U in [S.diag(norm(a),norm(b)) for a,b in zip(A,D)]+[S.eye(4),S.diag(1,1,I,I)]:
 assert (U.H*U-S.eye(4)).applyfunc(S.simplify)==S.zeros(4)
 assert (U*rho*U.H-rho).applyfunc(S.simplify)==S.zeros(4)
 for i,j in product(V,repeat=2):
  M=S.zeros(4);M[i,j]=1
  assert (U.H*(U*M*U.H)*U-M).applyfunc(S.simplify)==S.zeros(4)
print('exact density and all matrix-unit inverse checks pass')
