"""Exact relative geometry test. Includes the PR 388 control and PR 387 inputs."""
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
# Split the 12 positive Z directions into two six-dimensional groups.
T=qs[0].extract(list(range(81)),list(qs[0].rref()[1][:6]))
L=T*(adj(T)*T).inv()*adj(T)
G=L+X*L*X
J=G+G-P
assert G.rank()==12 and (G*G-G).is_zero_matrix
assert (J*J-P).is_zero_matrix
assert all((J*q-q*J).is_zero_matrix for q in qs)
Y=Z*J*QQ_I(Q(3,5))+X*QQ_I(Q(4,5))
assert (Y*Y-P).is_zero_matrix and (adj(Y)-Y).is_zero_matrix
assert (Z*Y+Y*Z-J*QQ_I(Q(6,5))).is_zero_matrix
new=qs[:2]+[(P+Y*QQ_I(a))*QQ_I(Q(1,2)) for a in [1,-1]]
alt=[f+(r-q)*QQ_I(216) for f,r,q in zip(F,new,qs)]
assert (new[2]+new[3]-P).is_zero_matrix
for j,(r,f) in enumerate(zip(new,alt)):
 assert r.rank()==12 and (r*r-r).is_zero_matrix
 assert (f*P-r*QQ_I(216)).is_zero_matrix
 assert (f*new[j^1]).is_zero_matrix
 assert f.to_Matrix().charpoly().all_coeffs()==F[j].to_Matrix().charpoly().all_coeffs()
 # Higher eigenspaces unchanged on complement. Update scaled 216 projections.
scale=216*(216-9720)*(216-8991)
ps2=[p+(r-q)*QQ_I(scale) for p,r,q in zip(ps,new,qs)]
assert [(p*q).rank() for p,q in combinations(ps2,2)]==ranks
for j in (0,1):
 for k in (2,3):
  delta=new[j]-new[k]
  weights=[Q(1,5),Q(4,5)][::(-1)**(j+k)]
  assert (delta*delta-G*QQ_I(weights[0])-(P-G)*QQ_I(weights[1])).is_zero_matrix
  distance=sum(12*sqrt(w) for w in weights)/24
  assert simplify(distance**2)==Q(9,20)
print('81D alternative preserves spectra, matching ranks, common projector and weights.')
print('Squared cross distances each 9/20, total 9/10.')
# Products of the full densities, evaluated by direct trace contractions.
def tr(M):
 return sum((M[i,i].element for i in range(M.shape[0])),QQ_I(0))
def table(A):
 from itertools import product
 d=[m.to_dok() for m in A]
 def contract(M,N):
  return sum((a*N.get((j,i),QQ_I(0)) for (i,j),a in M.items()),QQ_I(0))
 return ([tr(m) for m in A],
   [contract(m,n) for m,n in product(d,repeat=2)],
   [contract((m*n).to_dok(),k) for m,n in product(A,repeat=2) for k in d])
assert table(F)==table(alt)
print('Full-state ordered traces matched in 4 + 16 + 64 cases.')
def loop(A):
 return tr((A[0]*A[2])*(A[1]*A[3]))
gap=QQ_I(Q(27,25))
assert loop(qs)==QQ_I(-3) and loop(new)==QQ_I(Q(-48,25))
assert loop(alt)-loop(F)==gap*QQ_I(216**4)
print('Full normalized ACBD trace change',Q(27,25)*Q(216,87480)**4)
def span(ms):
 # Rank via exact Hilbert-Schmidt Gram matrix
 return Matrix([[QQ_I.to_sympy(tr(adj(a)*b)) for a in ms] for b in ms]).rank()
for fam,goal,var,dim in [(qs,3,0,4),(new,4,Q(9,100),8)]:
 E,H=fam[0],fam[2]
 T=(E-H)*(E-H)
 assert (T*E-E*T).is_zero_matrix and (T*H-H*T).is_zero_matrix
 assert tr(T)==QQ_I(12) and tr(T*T)==QQ_I(24*(var+Q(1,4)))
 assert span([P,E,H])==3
 assert span([P,E,H,E*H+H*E])==goal
 # Z, X' are involutions. Anticommutator is central with at most two values here.
 W=fam[2]-fam[3]
 words=[P,Z,W,Z*W]
 if var:words+=[J*m for m in words]
 assert span(words)==dim
 print('angle variance',var,'symmetric span',goal,'algebra dimension',dim)
print('PASS')
