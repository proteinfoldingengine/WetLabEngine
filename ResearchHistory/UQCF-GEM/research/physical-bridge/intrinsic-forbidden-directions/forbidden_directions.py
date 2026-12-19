"""Intrinsic and marginal exclusions. Standalone R27 replay from PR 390, Python 3 + SymPy."""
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
# Marginal zero directions. Rows of annihilators act on all extensions.
from random import Random
rng=Random(27)
def dm(m): return m.to_DM().convert_to(QQ_I)
def form(a,i):
 # Bring omitted index to last place
 perm=[9*t+3*p+s for t in range(9) for p in range(3) for s in range(3)]
 if i==1:perm=[9*t+3*p+s for t in range(9) for s in range(3) for p in range(3)]
 U=eye(81)[perm,:]
 m=a.to_Matrix()[perm,perm]
 marg=dm(red(m,3))
 N=marg.nullspace()
 if N.shape[0]==0:return marg,None
 # If rows n satisfy marg n^T=0 then n* are annihilators.
 rows=adj(N.transpose()).to_Matrix()
 return marg,dm(kron(rows,eye(3))*U)
def basis_ann(A):
 return A.nullspace(divide_last=True).transpose()
def cols(A):
 return A.extract(list(range(A.shape[0])),list(A.rref()[1]))
def zero(M):return M.is_zero_matrix
scale=216*(216-9720)*(216-8991)
# Compute the retained ranges directly from products, without Q or P.
def projector(B):
 T=cols(B)
 return T*(adj(T)*T).inv()*adj(T)
N=[]
for j,m in enumerate(ps):
 k=next(i for i in range(4) if i!=j and (m*ps[i]).rank()<m.rank())
 N.append(projector(m*ps[k]))
# Part I. No partial trace in the relation. A common polynomial Gram matrix.
G=[dm(coefficients(a,b)) for a,b in [(1,I),(1,-I),(I,I),(I,-I)]]
assert zero(G[0]-G[1]-G[2]+G[3]) and dm(M).rank()==36
for j,k in combinations(range(4),2):
 r=(F[j]+F[k]).rank()
 assert r in (57,62)
 print('Pair support',j,k,r)
for j in range(4):
 inds=[k for k in range(4) if k!=j]
 a,b,c=[G[k] for k in inds]
 K=a.hstack(b,c).nullspace(divide_last=True)
 assert K.shape==(43,108)
 parts=[K.extract(list(range(43)),list(range(i,i+36))) for i in (0,36,72)]
 stacked=parts[0].vstack(*parts[1:])
 assert stacked.rank()==33
 h=stacked.nullspace(divide_last=True)
 assert h.shape==(3,36)
 assert all(zero(t*h.transpose()) for t in parts)
 tot=sum([F[k] for k in inds],F[j]*QQ_I(0))
 assert tot.rank()==(tot+F[j]).rank()==65
 assert (tot*QQ_I(3)-F[j]).rank()==62
 print('Omit',j,'support 65, independent common amplitude directions 3, equal-weight slack rank 62')
# Part II. A common unitary on the full quartet. All exterior ranges stay fixed.
Y=X*Z
assert zero(adj(Y)+Y) and zero(Y*Y+P)
U=Id-P*QQ_I(Q(2,5))+Y*QQ_I(Q(4,5))
assert zero(adj(U)*U-Id)
rot=[U*q*adj(U) for q in qs]
for j in range(4):
 assert zero(U*N[j]-N[j])
 assert zero(U*F[j]*adj(U)-F[j]-(rot[j]-qs[j])*QQ_I(216))
 assert zero((U*ps[j]*adj(U))*(U*ps[j^1]*adj(U))-ps[j]*ps[j^1])
 print('Exterior',j,'unchanged by rotation')
 for i in [2,1]:
  m,D=form(N[j],i)
  assert m.rank()==15 and (D*P).rank()==12
  k=[1,0,2,3][j]
  assert zero(D*qs[k])
  ranks=[(D*q).rank() for q in rot]
  assert ranks==[12]*4
  print('Discard index',i,'forbidden component ranks',ranks)
assert zero((rot[0]-rot[2])*(rot[0]-rot[2])-P*QQ_I(Q(1,2)))
print('All 32 tests full rank. Single angle retained.')
print('PASS')
