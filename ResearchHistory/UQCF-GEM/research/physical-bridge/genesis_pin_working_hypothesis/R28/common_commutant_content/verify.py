from itertools import combinations, permutations
import sympy as s
F=s.Rational
I=s.I
W=s.Matrix(5,5,lambda i,j:1 if i==j else F(1,3))
for i,j,v in [(0,1,F(4,5)),(0,2,F(1,2)),(1,2,F(2,5)),(3,4,F(1,9))]:
 W[i,j]=W[j,i]=v
G=W.applyfunc(s.sqrt)
def twist(M,i,j,phase):
 H=M.copy();H[i,j]*=phase;H[j,i]*=s.conjugate(phase);return H
def sq(x):return s.expand(x*s.conjugate(x))
def rankC(C):
 assert any(x!=0 for x in C)
 return 2 if any(s.expand(C[i,0]*C[j,1]-C[i,1]*C[j,0])!=0 for i,j in combinations(range(3),2)) else 1
def det(M):
 n=M.rows; ans=0
 for p in permutations(range(n)):
  sign=(-1)**sum(p[i]>p[j] for i,j in combinations(range(n),2))
  ans+=sign*s.prod(M[i,p[i]] for i in range(n))
 return s.expand(ans)
def zero(M):return all(s.simplify(x)==0 for x in M)
# Exact independent linear-system dimension bound by reduction of the
# multiquadratic coefficient ring into F_p. Nonzero rank minor mod p
# is nonzero in characteristic zero. All denominators invertible.
p=241;assert s.isprime(p)
roots={d:next(x for x in range(p) if x*x%p==d%p) for d in (2,3,5,-1)}
def modq(x):
 n,d=map(int,s.fraction(x)); assert d%p
 return n*pow(d,-1,p)%p
def gm():
 H=[[1 if i==j else roots[3]*pow(3,-1,p)%p for j in range(5)] for i in range(5)]
 for i,j,val in [(0,1,2*roots[5]*pow(5,-1,p)),(0,2,roots[2]*pow(2,-1,p)),(1,2,roots[2]*roots[5]*pow(5,-1,p)),(3,4,pow(3,-1,p))]:
  H[i][j]=H[j][i]=val%p
 return H
positions=[(0,0),(1,1),(2,2),(3,3),(3,4),(4,3),(4,4)]
def modrank(H):
 # G T = S G, both matrices block diagonal.
 rows=[]
 for i in range(5):
  for j in range(5):
   rows.append([(H[i][a] if b==j else 0)%p for a,b in positions]+[(-H[b][j] if a==i else 0)%p for a,b in positions])
 r=0
 for j in range(14):
  pivot=next((k for k in range(r,25) if rows[k][j]),None)
  if pivot is None:continue
  rows[r],rows[pivot]=rows[pivot],rows[r]
  inv=pow(rows[r][j],-1,p);rows[r]=[a*inv%p for a in rows[r]]
  for k in range(25):
   if k!=r:
    a=rows[k][j];rows[k]=[(b-a*c)%p for b,c in zip(rows[k],rows[r])]
  r+=1
 return r
def gm_twist(i,j,a,b):
 H=gm();real=modq(a);imag=modq(b)*roots[-1]
 H[i][j]=H[i][j]*(real+imag)%p
 H[j][i]=H[j][i]*(real-imag)%p
 return H
ph=(9999+200*I)/10001
assert sq(ph)==1 and ph!=1
fixtures=[('positive',G,gm(),1,2),('internal b/z phase i',twist(G,3,4,I),gm_twist(3,4,0,1),1,2),('cross h/b phase',twist(G,0,3,ph),gm_twist(0,3,F(9999,10001),F(200,10001)),2,1)]
for name,H,Hm,rank,dim in fixtures:
 assert all(sq(H[i,j])==W[i,j] for i in range(5) for j in range(5))
 signs=[det(H.extract(ids,ids)).is_positive for n in range(1,6) for ids in combinations(range(5),n)]
 assert all(signs),name
 assert rankC(H[:3,3:])==rank
 # Check modular matrix actually maps exact entries:
 for i in range(5):
  for j in range(5):
   a,b=s.expand_complex(H[i,j]).as_real_imag()
   # Exact expression is sum of rational multiples of radicals.
   def mp(x):
    ans=0
    for term in s.expand(x).as_ordered_terms():
     coef,rest=term.as_coeff_Mul()
     key={s.S.One:1,s.sqrt(2):roots[2],s.sqrt(3):roots[3],s.sqrt(5):roots[5],s.sqrt(10):roots[2]*roots[5]}[rest]
     ans+=modq(coef)*key
    return ans%p
   assert (mp(a)+roots[-1]*mp(b))%p==Hm[i][j]
 assert modrank(Hm)==14-dim
 # Scalar identity always belongs. For rank-one C, construct independent
 # metric-orthogonal Q direct, disjoint from low class spans and supported B.
 if rank==1:
  k=s.Matrix([0,0,0,1,-1]); assert zero(H[:3,:]*k)
  Q=(k*(k.H*H)/(k.H*H*k)[0]).applyfunc(s.simplify)
  assert zero(Q*Q-Q) and zero(Q.H*H-H*Q) and s.simplify(s.trace(Q))==1
  assert zero(Q[:3,:]) and zero(Q[:,:3])
  for ids in ((0,),(0,1),(0,1,2),(3,4),(2,3,4),(1,2,3,4)):
   # Direct metric self-adjoint + invariant range is equivalently
   # commutation with the metric-orthogonal projector onto that range.
   outside=[i for i in range(5) if i not in ids]
   assert zero(Q.extract(outside,ids))
  S=s.eye(5);S[3,3]=S[4,4]=0;S[3,4]=S[4,3]=1
  assert zero(S.H*H*S-H)==(name=='positive')
 # Modular system provides upper bound, known I and independent Q lower bound.
 print(name,'31 positive minors; cross rank',rank,'exact commutant dimension',dim,'modular rank',14-dim,flush=True)
def scores(A):
 def le(i,j):return all(A[i,k]<=A[j,k] for k in range(5) if k not in (i,j))
 return [sum(le(i,j) and not le(j,i) for j in range(5) if i!=j) for i in range(5)]
for perm in permutations(range(5)):
 sc=scores(W.extract(perm,perm));assert sc==[[0,1,2,3,3][i] for i in perm]
 for _,H,_,rank,_ in fixtures:
  Hp=H.extract(perm,perm);a=[i for i in range(5) if sc[i]<3];b=[i for i in range(5) if sc[i]==3]
  assert rankC(Hp.extract(a,b))==rank
print('120 role permutations x 3 fixtures; cross-rank invariance',flush=True)
U=s.diag(1,I,-1,-I,1)
for _,H,_,rank,_ in fixtures:
 for J in [U.H*H*U,H.conjugate()]:
  assert rankC(J[:3,3:])==rank
  assert all(sq(J[i,j])==W[i,j] for i in range(5) for j in range(5))
 assert zero(s.eye(5)*H*s.eye(5)-H)
# Exchange reverses prefix/suffix lists; definition imposes both.
print('rephase/conjugation, exchange and stationary identity controls pass; no actual read or history',flush=True)
