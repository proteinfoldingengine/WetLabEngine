"""Exact support reconstruction test extending PR 389, Python 3 + SymPy."""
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
ks=[]
for j,n in enumerate(N):
 assert n.rank()==15 and zero(n*n-n) and zero(n*P)
 mate=[1,0,2,3][j]
 Ds=[]
 for i in (2,1):
  m,D=form(n,i)
  assert m.rank()==15 and (D*P).rank()==12
  assert zero(D*qs[mate])
  assert form(F[j],i)[0].rank()==27
  assert form(qs[mate],i)[0].rank()==15
  C=Matrix(4,12,[rng.randint(-4,4) for _ in range(48)])
  assert (dm(kron(C,eye(3)))*D*P).rank()==12
  Ds.append(D)
 K=basis_ann(Ds[0].vstack(Ds[1]))
 print('Exterior',j,'extension dimension',K.shape[1],flush=True)
 assert K.shape==(81,27)
 assert zero((Id-n-qs[mate])*K)
 ks.append(K)
for i,j in combinations(range(4),2):
 r=(adj(ks[i])*ks[j]).rank()
 assert r==(15 if j==i^1 else 27)
 print('intersection spaces',i,j,'exclusive dimension',27-r)
# Blind reconstruction receives only the two marginal annihilators per input.
def recover(spaces):
 out=[]
 for i,K in enumerate(spaces):
  choices=[]
  for j,H in enumerate(spaces):
   if i==j:continue
   B=basis_ann(adj(H)*K)
   if B.shape[1]:choices.append(K*B)
  assert len(choices)==1
  out.append(choices[0])
 return out
reconstructed=recover(ks)
for j,q in enumerate(reconstructed):
 assert q.rank()==12 and zero((Id-qs[[1,0,2,3][j]])*q)
print('Recovered all four original supports up to relabeling.')
# Split control as in PR 388.
T=cols(qs[0]).extract(list(range(81)),list(range(6)))
L=projector(T)
G=L+X*L*X
Y=Z*(G+G-P)*QQ_I(Q(3,5))+X*QQ_I(Q(4,5))
new=qs[:2]+[(P+Y*QQ_I(a))*QQ_I(Q(1,2)) for a in [1,-1]]
for q in new[2:]:
 for i in (2,1):
  leaks=[(form(n,i)[1]*q).rank() for n in N]
  assert min(leaks)>0
  print('Split control forbidden-direction ranks',leaks)
print('PASS')
