"""Exact intrinsic participation test. Python 3 and SymPy. Inputs from PR 400."""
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
# Check the six inherited settings.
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
# P is the occupied space on which every state agrees. J is the part of
# the occupied span missed by the shared pair. Both are derived.
K=proj(ker(T))
P=proj(ker((fs[0]-fs[1]).vstack(*[fs[0]-f for f in fs[2:]])))-K
J=proj(ker(S))-K
for m,r in [(K,16),(P,9),(J,3)]:
 assert m.rank()==r and zero(m*m-m) and zero(adj(m)-m)
assert zero(P*J) and zero(T*K) and zero(S*J)
assert all(zero(m*P-P*QQ_I(216)) for m in fs)
print('Common occupied block',P.rank(),'missed by shared pair',J.rank())
from collections import Counter
def audit(ms):
 ranks={0:0}
 for bits in range(1,64):
  B=sum((f for j,f in enumerate(ms) if bits>>j&1),ms[0]*QQ_I(0))
  ranks[bits]=B.rank()
 patterns=set()
 for silent in range(63):
  if all(ranks[silent|(1<<j)]>ranks[silent] for j in range(6) if not silent>>j&1):
   patterns.add(63-silent)
 print('rank by subset size',[(n,sorted(set(r for b,r in ranks.items() if b.bit_count()==n))) for n in range(1,7)])
 print('nonempty participation counts',sorted(Counter(b.bit_count() for b in patterns).items()))
 return ranks,patterns
a,old=audit(fs)
B=Id-K-P
assert B.rank()==56
def span(m):return m.extract(list(range(m.shape[0])),list(m.rref()[1]))
def silent(s):return span(B*ker(add([j for j in range(6) if s>>j&1])))
def test(D):
 ranks={0:0}
 ms=[adj(D)*f*D for f in fs]
 for s in range(1,64):ranks[s]=sum((m for j,m in enumerate(ms) if s>>j&1),ms[0]*QQ_I(0)).rank()
 return {63-s for s in range(63) if all(ranks[s|1<<j]>ranks[s] for j in range(6) if not s>>j&1)}
ds=[silent(s) for s in range(1,64) if a[s]==max(x for x in a.values() if x<a[63])]
A=span(ds[0].hstack(*ds[1:]))
print('A',A.shape,len(ds),test(A)==old)
assert A.shape==(81,9) and len(ds)==9 and test(A)==old and len(old)==18
PA=proj(A)
Q=B-PA
assert Q.rank()==47 and zero(Q*Q-Q) and zero(Q*A)
X=ds[0]
G=adj(X)*X
def proportional(Y):
 return zero(Y-G*(Y[0,0].element/G[0,0].element))
Z=X
for f in fs:
 if Z.hstack(f*X).rank()>Z.shape[1]: Z=Z.hstack(f*X)
assert Z.shape==(81,9) and zero(Q*Z) and Z.rank()==9
def scalar_blocks(Y):
 return all(proportional(Y.extract(list(range(i,i+3)),list(range(j,j+3)))) for i in (0,3,6) for j in (0,3,6))
assert scalar_blocks(adj(Z)*Z)
for f in fs:
 assert zero((Id-PA)*f*Z)
 assert scalar_blocks(adj(Z)*f*Z)
print('Threefold multiplicity on A verified.')
opposite=test(span(Q))|{63}
assert opposite=={m for m in old if m.bit_count()!=4}
print('Target on B minus A, rank',Q.rank(), 'retains',len(test(A)), 'patterns.')
print('Target on A, rank',PA.rank(), 'retains',len(opposite), 'patterns.')
print('PASS')
# Commuting control. One coordinate per inclusion-minimal active set.
minimal=sorted(m for m in old if not any(n!=m and n&m==n for n in old))
def unions(ms):
 u={0}
 for m in ms:u|={v|m for v in u}
 return u-{0}
assert len(minimal)==11 and unions(minimal)==old
duplicate=minimal[0]
coords=minimal+[duplicate]
kernels=[{j for j,m in enumerate(coords) if m&s==0} for s in range(64)]
chosen=set().union(*(k for k in kernels if len(k)==1))
assert unions(coords)==old and unions([coords[i] for i in chosen])==old-{duplicate}
print('Commuting control, all patterns',len(unions(coords)), 'on smallest-kernel span',len(old)-1)
print('CONTROL PASS')
