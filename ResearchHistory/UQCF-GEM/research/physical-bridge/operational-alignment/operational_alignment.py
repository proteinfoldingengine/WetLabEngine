"""Exact checks for operational alignment. Python 3 and SymPy, assertions enabled."""
from sympy import simplify
from sympy import Poly
from sympy import I,eye,zeros,Matrix,Rational as Q,kronecker_product as kron,sqrt,trace
from itertools import product
from math import factorial
# token matrix units (ij), pointer and spectator (k,l)
def idx(i,j,k,l):return 27*i+9*j+3*k+l
M=zeros(36)
pairs=[(i,j) for i in range(3) for j in range(i,3)]
def n(i,j,k,l):return 6*pairs.index(tuple(sorted([i,k])))+pairs.index(tuple(sorted([j,l])))
for i,j,k,l in product(range(3),repeat=4):
 for a,b,c,d in product(range(3),repeat=4):
  L=[i,k,b,d];R=[j,l,a,c]
  if sorted(L)==sorted(R):
   num=1
   for t in range(3):num*=factorial(L.count(t))
   M[n(i,j,k,l),n(a,b,c,d)]=Q(num,360)
def coefficients(a,b):
 W=zeros(81,36)
 for i,j,k,l in product(range(3),repeat=4):
  for m,f in [(n(i,j,k,l),3*(a+b)),(n(i,j,l,k),3*(b-a))]:
   W[idx(i,j,k,l),m]+=6*f
  for s in range(3):
   if k==l:W[idx(i,j,k,l),n(i,j,s,s)]+=6*(8-2*b)
   if i==j:
    W[idx(i,j,k,l),n(s,s,k,l)]-=3*(a+b)
    W[idx(i,j,k,l),n(s,s,l,k)]-=3*(b-a)
    if k==l:
     for t in range(3):W[idx(i,j,k,l),n(s,s,t,t)]-=8-2*b
 return W
def state(a,b):
 W=coefficients(a,b)
 rho=(W*M*W.H/5832).applyfunc(lambda x:x.expand())
 assert trace(rho)==1
 return rho
from sympy import QQ_I, symbols, simplify, expand, factor, conjugate
from itertools import combinations
def dm(m):return m.to_DM().convert_to(QQ_I)
def adj(m):return dm(m.to_Matrix().H)
# Check affine structure and normalization on the entire two-phase domain.
a,b=symbols('a b')
r0=Q(3,5)+I*Q(4,5)
points=list(product([1,I,r0],[I,-I]))
left=[0,1,2,3];right=[0,1,4,5]
fs=[dm((state(*pt)*87480).expand()) for pt in points]
def add(indices):return sum((fs[j] for j in indices),fs[0]*QQ_I(0))
S=add([0,1]); L=add(left); R=add(right); T=add(range(6))
def ker(m):return m.nullspace(divide_last=True).transpose()
def proj(m):return m* (adj(m)*m).inv()*adj(m)
def col(m,j):return m.extract(list(range(m.shape[0])),[j])
def tr(m):return QQ_I.to_sympy(sum((m[i,i].element for i in range(81)),QQ_I(0)))
def zero(m):return m.is_zero_matrix
Id=dm(eye(81))
assert [x.rank() for x in [S,S+fs[2],S+fs[4],L,R,T]]==[62,65,65,65,65,65]
for j in [0,1]:
 A=fs[2+j]-fs[j]; B=fs[4+j]-fs[j]
 assert A.rank()==B.rank()==42
 assert zero(B*B*QQ_I(5)-A*A*QQ_I(2))
 print('Sign',j,'difference rank 42, squared differences ratio 2/5')
# Compare uniform group mixtures in both directions.
for sign in (I,-I):
 g0=coefficients(1,sign)
 for target,other,bound in [(r0,I,Q(3,5)),(I,r0,Q(3))]:
  t=simplify((target-1)/(other-1))
  assert (coefficients(target,sign)-(1-t)*g0-t*coefficients(other,sign)).expand()==zeros(81,36)
  assert simplify(abs(t)**2+abs(1-t)**2)==bound
print('Mixture domination bounds R <= (8/5)L and L <= 4R verified via amplitudes.')
# Two pure triples, same binary curves, different joint supports.
from sympy import diag, sqrt, trace, Symbol, Rational as Q
e0,e1,e2=eye(3).columnspace()
omega=(-1+I*sqrt(3))/2
families=[[e0,(e0+e1)/sqrt(2),v] for v in [(e0+omega*e1)/sqrt(2),(e0+e2)/sqrt(2)]]
for f,r in zip(families,[2,3]):
 assert Matrix.hstack(*f).rank()==r
 assert [simplify(abs((v.H*w)[0])**2) for v,w in combinations(f,2)]==[Q(1,2),Q(1,2),Q(1,4)]
 print('Pure triple span',r)
# All signed scalar combinations have identical spectra in the next examples.
def link(v,w):return v*w.H+w*v.H
X=link(e0,e1)
Y=I*(e1*e0.H-e0*e1.H)
Z=link(e0,e2)
a,b,c,x=symbols('a b c x',real=True)
t=Q(1,6)
def root_trace(m):
 return simplify(sum(n*sqrt(y) for y,n in m.eigenvals().items()))
for W,score,q in [(Y,1,2*sqrt(2)),(Z,Q(1,2),2+sqrt(2))]:
 A,B=t*X,t*W
 S=eye(3)/3
 for rho in [S,S+A,S+B]:
  assert trace(rho)==1 and rho.is_positive_definite
 pencil=a*S+b*(S+A)+c*(S+B)
 d=x-(a+b+c)/3
 assert simplify((x*eye(3)-pencil).det()-d*(d*d-t*t*(b*b+c*c)))==0
 assert simplify(trace(A**2*B**2)/sqrt(trace(A**4)*trace(B**4)))==score
 H=kron(X,A)+kron(Z,B)
 assert simplify(root_trace(H**2)-2*t*q)==0
 assert simplify(root_trace(A**2+B**2)-t*q)==0
 print('Alignment',score,'reference-assisted normalized distance',simplify(t*q/(2+sqrt(2))))
print('All real signed pencils matched. PASS')
