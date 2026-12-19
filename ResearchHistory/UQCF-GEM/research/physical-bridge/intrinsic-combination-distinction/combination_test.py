"""Exact mixture geometry in the R27 six-state family. Python 3 and SymPy."""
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
# Full rank of the Hilbert-Schmidt Gram matrix for the six actual states.
scale=87480
gram=Matrix(6,6,lambda i,j:tr(fs[i]*fs[j]))
assert gram.rank()==6
print('6 independent densities. Scaled Gram determinant',gram.det())
assert [A.rank() for A in [S,L,R,T]]==[62,65,65,65]
print('Ranks shared, left, right, union: 62, 65, 65, 65')
# Flip the symmetric traceless component and average the signs.
swap=Matrix(9,9,lambda i,j:int(i==3*(j%3)+j//3))
v=eye(3).reshape(9,1)
trivial=dm(kron(eye(9),v*v.H/3))
anti=dm(kron(eye(9),(eye(9)-swap)/2))
sym=Id-trivial-anti
flip=Id-sym*QQ_I(2)
assert zero(flip*flip-Id)
for j in [0,2,4]:
 assert zero(flip*fs[j]*flip-fs[j+1])
h=QQ_I(Q(1,2))
av=[(fs[j]+fs[j+1])*h for j in [0,2,4]]
off=anti*av[0]*trivial
assert zero(off*off)
for val,m in zip([1,I,r0],av):
 t=QQ_I.from_sympy(simplify(val-1))
 assert zero(m-av[0]-off*t-adj(off*t))
D=off+adj(off)
x=symbols('x')
expected=x**63*(x*x-3499200)*(x*x-2099520)**3*(x*x-559872)**5
assert D.to_Matrix().charpoly().all_coeffs()==Poly(expected,x).all_coeffs()
k=simplify((sqrt(3499200)+3*sqrt(2099520)+5*sqrt(559872))/scale)
print('Sharp coefficient',k,'=',float(k))
print('Minimum for exclusive states only',simplify(k*abs(I-r0)),float(k*abs(I-r0)))
print('Uniform quartet distance',float(k*abs(I-r0)/2))
# Equal branch coefficient magnitudes. Alternative amplitude rule.
g=[coefficients(*p) for p in points]
def amp(indices,c):
 return sum((g[j]*z/2 for j,z in zip(indices,c)),zeros(81,36)).expand()
outs=[]
for indices in (left,right):
 assert amp(indices,[1,1,I,-I])==coefficients(1,-1)
 assert amp(indices,[1,1,1,-1])==coefficients(1,I)
 G=amp(indices,[1,1,1,1])
 X=(G*M*G.H).expand()
 outs.append((X/trace(X)).expand())
assert outs[0]!=outs[1]
print('Coherent control: common output for (1,1,i,-i), distinct normalized outputs for all plus.')
print('PASS')
