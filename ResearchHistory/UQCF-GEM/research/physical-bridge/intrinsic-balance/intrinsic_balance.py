"""Exact shared-sector replay from PR 385 inputs, Python 3 + SymPy with assertions."""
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
def red(r,d):return sum((r[j::d,j::d] for j in range(d)),zeros(r.rows//d))
states=[state(a,b) for a,b in product([1,I],[I,-I])]
R=[red(s,3) for s in states]
from sympy import QQ_I, Symbol
from itertools import combinations
# Uses the normalized unread states from PR 383, independently of sector selection.
F=[(s*87480).to_DM().convert_to(QQ_I) for s in states]
x=Symbol('x')
for f in F:
 assert f.to_Matrix().is_hermitian
 poly=f.to_Matrix().charpoly()
 assert poly.all_coeffs()==Poly(x**45*(x-9720)*(x-8991)**8*(x-216)**27,x).all_coeffs()
print("All four spectra times 87480 agree: 0^45, 9720^1, 8991^8, 216^27 (multiplicities)")
Id=eye(81).to_DM().convert_to(QQ_I)
pairs4=list(combinations(range(4),2))
print('Pairs in order',pairs4)
for e,m in [(9720,1),(8991,8),(216,27)]:
 ps=[]
 for f in F:
  p=f
  for h in [9720,8991,216]:
   if h!=e:p=p*(f-Id*QQ_I(h))
  # Nonzero scalar multiple of the spectral projector
  assert p.rank()==m
  ps.append(p)
 ranks=[(p*q).rank() for p,q in combinations(ps,2)]
 print(e,'overlap ranks',ranks)
 assert ranks==([m]*6 if e!=216 else [15,27,27,27,27,15])
def adj(M):return M.to_Matrix().H.to_DM().convert_to(QQ_I)
qs=[]
for j in range(4):
 # Identify partner and eigenvalue via the only deficient overlap.
 partners=[k for k in range(4) if k!=j and (ps[j]*ps[k]).rank()<27]
 assert partners==[j^1]
 p=ps[j]
 B=p*(F[partners[0]]*p).nullspace().transpose()
 T=B.extract(list(range(81)),list(B.rref()[1]))
 q=T*(adj(T)*T).inv()*adj(T)
 assert q.rank()==12 and (F[j]*q-q*QQ_I(216)).is_zero_matrix
 assert (F[partners[0]]*q).is_zero_matrix and (q*q-q).is_zero_matrix
 qs.append(q)
P=qs[0]+qs[1]
assert (P-qs[2]-qs[3]).is_zero_matrix and P.rank()==24
assert not (F[0]+F[1]-F[2]-F[3]).is_zero_matrix
print('Two partitions have the same rank-24 sum. Full state sums differ.')
for j,q in enumerate(qs):
 assert (F[j]*P-q*QQ_I(216)).is_zero_matrix
 for k,r in enumerate(qs):
  if j//2!=k//2:
   assert (q*r*q-q*QQ_I(Q(1,2))).is_zero_matrix
   assert ((q-r)*(q-r)-P*QQ_I(Q(1,2))).is_zero_matrix
Z=qs[0]-qs[1]
X=qs[2]-qs[3]
assert (Z*X+X*Z).is_zero_matrix
print('Weight per state',Q(216*12,87480),'All four conditional cross distances squared = 1/2')
# Change which two complementary projections partition P. Static control only.
Y=Z*QQ_I(Q(3,5))+X*QQ_I(Q(4,5))
assert (Y*Y-P).is_zero_matrix
for sign,d2 in [(1,Q(1,5)),(-1,Q(4,5))]:
 H=(P+Y*QQ_I(sign))*QQ_I(Q(1,2))
 assert (H*H-H).is_zero_matrix and H.rank()==12
 assert ((H-qs[0])*(H-qs[0])-P*QQ_I(d2)).is_zero_matrix
 print('Alternative squared distance',d2)
# Common erasure to the mixed conditional state violates no equal-sum premise.
assert (P*P-P).is_zero_matrix
print('PASS')
