"""Minimal participation. Exact R27 reconstruction from PR 401. Python 3 and SymPy."""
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
def minimal(patterns):
 return {m for m in patterns if not any(n!=m and n&m==n for n in patterns)}
def from_cover(ranks):
 full=ranks[63]
 return {63-s for s in range(63) if ranks[s]<full and all(ranks[s|1<<j]==full for j in range(6) if not s>>j&1)}
assert minimal(old)==from_cover(a) and len(minimal(old))==11
# Use half of common mass in a concrete replay. Scale by 14 to clear denominators.
# 87480/(90*56) = 243/14.
shift=B*QQ_I(243)-P*QQ_I(1512)
out=[m*QQ_I(14)+shift for m in fs]
assert tr(shift)==0 and zero(B*B-B) and zero(B*P)
for i,j in combinations(range(6),2):
 assert not zero(fs[i]-fs[j]) and zero(out[i]-out[j]-(fs[i]-fs[j])*QQ_I(14))
assert all(m.rank()==65 and zero(m*K) for m in out)
# Positive sums have the same support whenever all summands have that support.
b={0:0,**{s:65 for s in range(1,64)}}
assert from_cover(b)=={63} and not from_cover(b)&minimal(old)
print('Old minimal patterns by size',sorted(Counter(x.bit_count() for x in minimal(old)).items()))
print('New minimal patterns by size',[(6,1)],'original minimal patterns retained',0)
print('Cover status changed for',sum((a[s]==65)!=(b[s]==65) for s in range(64)),'subsets')
print('All 15 operator differences fixed.')
# Independent classical control: conditional rows indexed by binary strings of fixed parity.
for n in range(3,10):
 full=(1<<n)-1
 even,odd=([v for v in range(full+1) if v.bit_count()%2==p] for p in (0,1))
 assert all(sum(v>>i&1 for v in vs)==2**(n-2) for i in range(n) for vs in (even,odd))
 for j in range(n):
  assert {v^(1<<j) for v in even}==set(odd)
  assert all((v&~(1<<j))==((v^(1<<j))&~(1<<j)) for v in even)
 assert minimal(set(odd))=={1<<j for j in range(n)}
 assert minimal(set(even)-{0})=={v for v in even if v.bit_count()==2}
 print('Parity control',n,'labels, minimal counts',n,n*(n-1)//2)
print('PASS')
