"""R27 identity and dependence. Exact Python 3 + SymPy, assertions required."""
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
# Realize the common channel at epsilon=1/2 in the block formula.
# Outputs rescaled by 87480. Absolute shift is -108P + 324J.
shift=J*QQ_I(324)-P*QQ_I(108)
gs=[m+shift for m in fs]
assert all(tr(m)==87480 for m in gs)
assert all(zero(gs[j]-gs[i]-fs[j]+fs[i]) for i,j in combinations(range(6),2))
def gram(mats):
 return Matrix(6,6,lambda i,j:tr(mats[i]*mats[j]))
assert gram(fs).rank()==gram(gs).rank()==6
print('15 matrix differences fixed. Gram ranks 6 and 6.')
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
b,new=audit(gs)
assert len(old)==18 and len(new)==9 and new<old
assert all(a[1<<i]==36 and b[1<<i]==39 for i in range(6))
assert all((a[2**i+2**j],b[2**i+2**j])==((57,60) if (i-j)%2==0 else (62,65)) for i,j in combinations(range(6),2))
assert all(a[m]==b[m]==65 for m in (15,51,63))
assert a[3]==62 and b[3]==65
assert 60 in old-new
assert all((63-x).bit_count()==2 for x in old-new)
print('Lost patterns (1 means positive, order S+,S-,L+,L-,R+,R-)')
print(' '.join(format(x,'06b')[::-1] for x in sorted(old-new)))
# Unbalanced test on the shared average versus L+.
q=tr(J*fs[2])/87480
assert q>0
print('L+ input weight on missed directions',q)
print('Trace distance moved per state',tr(J*shift)/87480)
print('PASS')
