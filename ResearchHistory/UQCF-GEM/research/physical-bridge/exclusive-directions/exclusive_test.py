"""Exclusive-direction test. Python 3 and SymPy. Assertions enabled."""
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
# Isolate a common six-dimensional reducing space by real rotation generators.
def generator(i,j):
 g=zeros(3);g[i,j]=1;g[j,i]=-1
 return sum((kron(eye(3**k),g,eye(3**(3-k))) for k in range(4)),zeros(81))
generators=[generator(i,j) for i,j in combinations(range(3),2)]
C=-sum((g*g for g in generators),zeros(81))
p=eye(81)
for c in [0,6,12,20]:p=p*(C-c*eye(81))/(2-c)
p=p*(eye(81)+generators[0]**2)
assert p==p.T==p*p and p.rank()==6
P=dm(p)
assert all(zero(P*f-f*P) for f in fs)
parts=[P*f for f in fs]
assert all(m.rank()==1 and tr(m)==8991 for m in parts)
print('Common reducing block rank 6, each restriction rank 1 with scaled trace 8991.')
G2=Matrix(6,6,lambda i,j:tr(parts[i]*parts[j])/8991**2)
assert all(x>0 and x<=1 for x in G2)
print('Squared overlap matrix',G2)
from math import isqrt
# Certify entrywise square root is strictly positive definite via exact rational lower bound.
n=10**10
B=G2.applyfunc(lambda x:Q(isqrt(int(x*n*n)),n))
assert B==B.T
lo=B-6*eye(6)/n
assert all(lo[:j,:j].det()>0 for j in range(1,7))
print('Absolute Gram matrix positive definite: rational lower certificate passed.')
def ranks(indices):
 A=add(indices)
 t=A.rank()
 b=(P*A).rank()
 assert (A-P*A).rank()==t-b
 return t,b,t-b+len(indices)
full=list(range(6))
for ixs in [full,left,right,[0,1]]+[full[:j]+full[j+1:] for j in full]:
 print(ixs,ranks(ixs))
assert ranks(full)==(65,3,68)
assert ranks(left)==ranks(right)==(65,3,66)
for j in full:assert ranks(full[:j]+full[j+1:])==(65,3,67)
# Each alternative belongs to a three-member dependency of its own sign.
for ids in ([0,2,4],[1,3,5]):
 assert ranks(ids)==(57,2,58)
 assert all(ranks(list(pair))==(57,2,57) for pair in combinations(ids,2))
 a,b,c=[fs[j] for j in ids]
 assert zero((c-a)*(c-a)*QQ_I(5)-(b-a)*(b-a)*QQ_I(2))
 print('Same-sign triple',ids,'old 57, new 58, each pair 57. Original squared ratio 2/5.')
# Positive lower bound for mass in an exclusive direction via inverse order.
Ilo=lo.inv()
w=Q(8991,87480)
lower=[w/Ilo[j,j] for j in full]
print('Certified lower bounds times 1e9 rounded down:',[int(x*10**9) for x in lower])
assert min(lower)>Q(1,10**8)
print('PASS')
