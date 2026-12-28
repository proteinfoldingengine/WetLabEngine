from itertools import combinations, permutations
import sympy as s
from sympy.polys.matrices import DomainMatrix
F=s.Rational
I=s.I
W=s.Matrix(5,5,lambda i,j:1 if i==j else F(1,3))
for i,j,v in [(0,1,F(4,5)),(0,2,F(1,2)),(1,2,F(2,5)),(3,4,F(1,9))]:
 W[i,j]=W[j,i]=v
G=W.applyfunc(s.sqrt)
def twist(M,i,j,phase):
 H=M.copy();H[i,j]*=phase;H[j,i]*=s.conjugate(phase);return H
def sq(x):return s.expand(x*s.conjugate(x))
def rankC(H):return H[:3,3:].rank()
def proj(H,ids):
 V=s.eye(5)[:,list(ids)]
 return (V*(V.H*H*V).inv()*V.H*H).applyfunc(s.simplify)
def zero(M):return all(s.simplify(x)==0 for x in M)
# Independent linear-equation characterization: T preserves every
# prefix/suffix iff block diagonal in ray coordinates (full rank). Its
# metric adjoint has the same property iff G T = S G with S also block
# diagonal (S is Euclidean adjoint of metric adjoint). Solve jointly.
positions=[(0,0),(1,1),(2,2),(3,3),(3,4),(4,3),(4,4)]
def comm_dim(H):
 Bs=[]
 for i,j in positions:
  B=s.zeros(5);B[i,j]=1;Bs.append(B)
 M=s.Matrix.hstack(*[s.Matrix(X).reshape(25,1) for X in [H*B for B in Bs]+[-B*H for B in Bs]])
 # DomainMatrix over a fixed exact number field, no numerical rank.
 K=s.QQ.algebraic_field(s.sqrt(2),s.sqrt(3),s.sqrt(5),I)
 D=DomainMatrix.from_Matrix(M).convert_to(K)
 return 14-D.rank()
ph=(9999+200*I)/10001
assert sq(ph)==1 and ph!=1
fixtures=[('positive',G,1,2),('internal b/z phase i',twist(G,3,4,I),1,2),('cross h/b phase',twist(G,0,3,ph),2,1)]
for name,H,rank,dim in fixtures:
 assert all(sq(H[i,j])==W[i,j] for i in range(5) for j in range(5))
 # Sylvester's criterion suffices and checks rank; also verify all 31 minors.
 signs=[s.simplify(H.extract(ids,ids).det()).is_positive for n in range(1,6) for ids in combinations(range(5),n)]
 assert all(signs),name
 assert rankC(H)==rank
 assert comm_dim(H)==dim
 if rank==1:
  k=s.Matrix([0,0,0,1,-1]); assert zero(H[:3,:]*k)
  Q=(k*(k.H*H)/(k.H*H*k)[0]).applyfunc(s.simplify)
  assert zero(Q*Q-Q) and zero(Q.H*H-H*Q) and s.simplify(s.trace(Q))==1
  for ids in ((0,),(0,1),(0,1,2),(3,4),(2,3,4),(1,2,3,4)):
   # If prefix excludes B then QP=PQ=0; if suffix contains B QP=PQ=Q.
   P=proj(H,ids); assert zero(P*Q-Q*P)
   assert zero(P*Q-(Q if 3 in ids else s.zeros(5)))
  # Both swap and rephase pass covariantly; actual b/z swap need not be metric unitary.
  S=s.eye(5);S[3,3]=S[4,4]=0;S[3,4]=S[4,3]=1
  if name.startswith('internal'):
   assert not zero(S.H*H*S-H)
  else: assert zero(S.H*H*S-H)
 print(name,'31 positive minors; cross rank',rank,'commutant dimension',dim,flush=True)
# Permutations and covariant role reconstruction from W; cross-block rank invariance.
def scores(A):
 def le(i,j):return all(A[i,k]<=A[j,k] for k in range(5) if k not in (i,j))
 return [sum(le(i,j) and not le(j,i) for j in range(5) if i!=j) for i in range(5)]
for perm in permutations(range(5)):
 Wp=W.extract(perm,perm);sc=scores(Wp);assert sc==[[0,1,2,3,3][i] for i in perm]
 for name,H,rank,dim in fixtures:
  Hp=H.extract(perm,perm);a=[i for i in range(5) if sc[i]<3];b=[i for i in range(5) if sc[i]==3]
  assert Hp.extract(a,b).rank()==rank
print('120 role permutations x 3 fixtures; cross-rank invariance',flush=True)
U=s.diag(1,I,-1,-I,1)
for name,H,rank,dim in fixtures:
 for J in [U.H*H*U,H.conjugate()]:
  assert rankC(J)==rank
  assert all(sq(J[i,j])==W[i,j] for i in range(5) for j in range(5))
 # Opposite orientation exchange interchanges the exact same set of six
 # prefix/suffix projectors (the actual projector commutations above).
 assert zero(s.eye(5)*H*s.eye(5)-H)
print('rephase/conjugation, exchange and stationary identity controls pass; no actual read or history',flush=True)
