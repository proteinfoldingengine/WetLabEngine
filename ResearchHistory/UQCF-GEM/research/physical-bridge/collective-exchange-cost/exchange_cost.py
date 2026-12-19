"""R27 compensation test. Includes rank replay from PR 385. Python 3 + SymPy with assertions."""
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
for j in [0,2]:
 # Full opposite state vanishes on the unmatched 12 directions in each arm.
 for k,l in [(j,j+1),(j+1,j)]:
  assert (F[l]*ps[k]).rank()==15
  print(k,'exclusive 216-eigenvectors',27-15,'mass',Q(12*216,87480))
  assert Q(12*216,87480)==Q(4,135)
# Lower bound on unconstrained full distinguishability from the exclusive projections.
# Nonzero contrast also already present on token-pointer.
for i,j in pairs4:
 assert R[i]!=R[j]
# ps contains scaled projectors for the 216 eigenspaces.
# Make the exclusive subspace of state 0 explicit with a Gaussian rational basis.
p=ps[0]
K=(F[1]*p).nullspace().transpose()
B=p*K
piv=B.rref()[1]
assert len(piv)==12
T=B.extract(list(range(81)),list(piv))
assert (F[0]*T-T*QQ_I(216)).is_zero_matrix and (F[1]*T).is_zero_matrix
# Check weak tagging disturbs each third state by failure to preserve ran T.
for j in (2,3):
 k=T.hstack(F[j]*T).rank()
 print('span rank for third state',j,k)
 assert k>12
from sympy import symbols,simplify
t=symbols('t',positive=True)
c=(1-t*t)/(1+t*t)
s=2*t/(1+t*t)
assert simplify(c*c+s*s-1)==0
tag=Matrix([c,s])
u=Matrix([1,0])
d=Q(4,135)
diff=d*(tag*tag.T-u*u.T)
assert (diff**2-d*d*s*s*eye(2)).applyfunc(simplify)==zeros(2)
assert simplify((1-c)/2/(d*s)-t/(2*d))==0
print('Record gap = 4/135 * 2t/(1+t^2). Recovery error upper bound = t^2/(1+t^2).')
# Check the graph premise of the triangle-inequality argument.
for j in (2,3):
 assert all(ranks[pairs4.index((k,j))]==27 for k in (0,1))
print('Two edge-disjoint full-overlap paths verified via states 2 and 3.')
print('PASS')
