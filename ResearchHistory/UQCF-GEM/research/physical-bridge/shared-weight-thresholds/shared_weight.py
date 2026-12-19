"""Shared weight thresholds in R27. Exact checks. Python 3 + SymPy."""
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
# Every old partial pattern requires at least this rank gain for its loss.
def margin(mask):
 silent=63-mask
 return min(a[silent|1<<j]-a[silent] for j in range(6) if mask>>j&1)
margins=Counter((m.bit_count(),margin(m)) for m in old if m!=63)
print('Pattern size, minimum rank gain, count:',sorted((k[0],k[1],v) for k,v in margins.items()))
assert min(map(margin,old-{63}))==3
Q21=proj(ker(fs[0]))-proj(ker(fs[0]+fs[2]))
assert Q21.rank()==21 and zero(B*Q21-Q21) and zero(Q21*Q21-Q21)
assert (fs[0]+Q21).rank()==57==(fs[0]+Q21+fs[2]).rank()
print("Rank 21 targeted loss verified.")
# Intrinsic example of a rank-one destination singled out by the total.
simple=ker(T-Id*QQ_I(4536))
assert simple.shape==(81,1) and zero((Id-B)*simple)
print('Rank-one spectral destination verified.')
# A 3D subspace realizes all possible patterns using scalar affine functions.
U=dm(coefficients(0,0))
V=dm(coefficients(1,0))-U
W=dm(coefficients(0,1))-U
assert all(zero(dm(coefficients(u,v))-U-V*QQ_I.from_sympy(simplify(u))-W*QQ_I.from_sympy(simplify(v))) for u,v in points)
G=U.hstack(V,W)
N=ker(G).transpose()
parts=[N.extract(list(range(N.shape[0])),list(range(j,j+36))) for j in (0,36,72)]
h=ker(parts[0].vstack(*parts[1:]))
assert h.shape==(36,3) and dm(M).rank()==36
row=col(h,0).transpose()
links=dm(kron(eye(3),row.to_Matrix()))
assert zero(links*N.transpose())
# Explicitly lift the three rows via a square pivot minor.
def piv(m):return list(m.rref()[1])
rs=piv(G.transpose()); cs=piv(G)
assert len(rs)==len(cs)==65
F=links.extract([0,1,2],cs)*G.extract(rs,cs).inv()
lift=F*Id.extract(rs,list(range(81)))*(Id-K)
assert zero(lift*G-links) and zero(lift*P) and lift.rank()==3
D=adj(lift)
def scalar_rank(mask):
 rows=[[1,*p] for j,p in enumerate(points) if mask>>j&1]
 return Matrix(rows).rank() if rows else 0
r={s:scalar_rank(s) for s in range(64)}
feasible={63-s for s in range(63) if all(r[s|1<<j]>r[s] for j in range(6) if not s>>j&1)}
assert feasible==old
Q53=B-proj(D)
assert Q53.rank()==53 and zero(Q53*D) and zero(Q53*Q53-Q53)
print('Rank 53 destination retains all',len(feasible),'patterns via exact 3D lift.')
# Three witness patterns whose restrictions to the first three labels are singletons.
for j in range(3):
 assert any((mask&7)==1<<j for mask in old)
print('Three independent witnesses required. Every rank >=54 internal destination loses a pattern.')
# The rank three destination from PR 399.
b,new=audit([f+J*QQ_I(324)-P*QQ_I(108) for f in fs])
assert len(new)==9 and new<old
# For a generic internal target, projection to the remaining d directions
# gives each silent subset the largest possible rank simultaneously.
def survivors(r):
 d=56-r
 # Nonempty sums include P (dimension 9). Work only on B.
 s={m:min(a[m]-9,d) if m else 0 for m in range(64)}
 return 1+sum(all(s[m|1<<j]>s[m] for j in range(6) if not m>>j&1) for m in range(1,63))
for lo,hi,expected in [(0,2,18),(3,7,9),(8,28,7),(29,56,1)]:
 assert all(survivors(r)==expected for r in range(lo,hi+1))
 print('Generic count ranks',lo,'to',hi,':',expected)
# Remaining 2D plane of scalar profiles f = u + v(a+2b).
assert len(set(simplify(a+2*b) for a,b in points))==6
print('Maximum counts ranks 0..53,54,55,56: 18,7,2,1.')
print('PASS')
