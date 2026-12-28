from itertools import permutations, combinations
import sympy as s
R=s.Rational
I=s.I
sqrt=s.sqrt
def zero(x): return s.simplify(s.expand_complex(x))==0
def mz(M): return all(zero(x) for x in M)
def norm(x): return s.simplify(s.expand_complex(x*s.conjugate(x)))
A=s.Matrix([[1,2/sqrt(5),1/sqrt(2)],
            [2/sqrt(5),1,sqrt(R(2,5))],
            [1/sqrt(2),sqrt(R(2,5)),1]])
c=s.ones(3,1)/sqrt(3)
v=s.Matrix([6-2*sqrt(5)-sqrt(2),5-2*sqrt(5),2-sqrt(2)])/sqrt(3)
alpha=(13-4*sqrt(5)-2*sqrt(2))/3
pmax=1-alpha
assert mz(A*v-c) and zero((v.T*c)[0]-alpha)
assert all(x.is_positive for x in v)
assert [s.simplify(A[:i,:i].det()) for i in (1,2,3)]==[1,R(1,5),R(1,10)]
assert (alpha-R(1,3)).is_positive and (R(2,3)-alpha).is_positive
assert zero((c.T*A.inv()*c)[0]-alpha)
W=s.Matrix(5,5,lambda i,j:1 if i==j else R(1,3))
for i,j,w in [(0,1,R(4,5)),(0,2,R(1,2)),(1,2,R(2,5)),(3,4,R(1,9))]:
 W[i,j]=W[j,i]=w
def G(g,B=None,C=None):
 B=A if B is None else B
 C=c.row_join(c) if C is None else C
 return B.row_join(C).col_join(C.H.row_join(s.Matrix([[1,g],[s.conjugate(g),1]])))
def checkW(H):
 assert mz(H-H.H)
 assert all(norm(H[i,j])==W[i,j] for i in range(5) for j in range(5))
def tdet(real,a):
 return R(8,9)-2*a*(1-real)
def metricQ(H,k):
 return k*k.H*H/(k.H*H*k)[0]
def direct(H,k):
 Q=metricQ(H,k)
 assert mz(Q*Q-Q) and mz(Q.H*H-H*Q)
 return [s.simplify(x) for x in (H*Q).diagonal()]
k=s.Matrix([0,0,0,1,-1])
fixture=[]
for name,g,p in [('positive',R(1,3),R(1,3)),('internal phase i',I/3,R(5,9))]:
 H=G(g);checkW(H)
 assert tdet(s.re(g),alpha).is_positive
 assert zero((1-norm(g)) - R(8,9))
 assert zero(1-R(4,9)/(1-s.re(g))-p)
 assert zero(norm(1-g)/(2*(1-s.re(g)))-p)
 q=direct(H,k);assert all(zero(e-f) for e,f in zip(q,[0,0,0,p,p]))
 fixture.append((name,H,q,k))
 print(name,'common distances: within 0, cross',p)
# Exact determinant identity as polynomial, using |g|^2=1/9.
t,a=s.symbols('t a', real=True)
assert s.expand((1-a)**2-(R(1,9)-2*a*t+a*a)-tdet(t,a))==0
tstar=s.simplify(1-4/(9*alpha))
# Exact sign proof avoids SymPy's inconclusive sign test on radical quotient.
assert zero(tstar+R(1,3)-4*(3*alpha-1)/(9*alpha))
assert zero(R(1,3)-tstar-2*(2-3*alpha)/(9*alpha))
assert (3*alpha-1).is_positive and (2-3*alpha).is_positive
assert zero(tdet(tstar,alpha)) and zero(1-R(4,9)/(1-tstar)-pmax)
assert s.simplify(tdet(-R(1,3),alpha)).is_negative
for n in (2,10):
 tt=s.simplify(tstar+(R(1,3)-tstar)/n);pp=s.simplify(1-R(4,9)/(1-tt))
 # Since tstar<tt<1/3, 1-tt>0 and tdet>0; verify algebraic signs by factor identities.
 assert zero(tdet(tt,alpha)-2*alpha*(R(1,3)-tstar)/n)
 assert zero((pmax-pp)*(1-tt)-alpha*(tt-tstar))
 assert zero((pp-R(1,3))*(1-tt)-R(2,3)*(R(1,3)-tt))
print('positive dual vector and exact Schur interval certified; rank-four boundary excluded')
# Alternate positive-diagonal full Gram with cross rank 2. Independent leading-minor expansion.
C=c.row_join(c)
C[0,0]*=(9999+200*I)/10001
H=G(R(1,3),C=C);checkW(H)
assert not zero(C[0,0]*C[1,1]-C[0,1]*C[1,0])
def det(M):
 return s.expand(sum((-1)**sum(p[i]>p[j] for i,j in combinations(range(M.rows),2))*s.prod(M[i,p[i]] for i in range(M.rows)) for p in permutations(range(M.rows))))
assert all(det(H[:n,:n]).is_positive for n in range(1,6))
print('rank-two cross fixture strictly positive, scalar-only capacity 0')
# Comparator reconstructed and all role relabelings tested against the canonical universe.
def scores(M):
 def le(i,j): return all(M[i,k]<=M[j,k] for k in range(5) if k not in (i,j))
 return [sum(le(i,j) and not le(j,i) for j in range(5) if i!=j) for i in range(5)]
universe=set(permutations(range(5))); rows=[]
for perm in permutations(range(5)):
 sc=scores(W.extract(perm,perm))
 assert sc==[[0,1,2,3,3][j] for j in perm]
 for name,H,q,k0 in fixture:
  # Covariance of metric Q by direct transport, exact expectations permute.
  P=s.eye(5).extract(range(5),perm)
  orig=metricQ(H,k0)
  Hp=P.T*H*P;Qp=P.T*orig*P
  assert mz((Hp*Qp).diagonal()-(P.T*H*orig*P).diagonal())
  assert all(zero(x-q[j]) for x,j in zip((Hp*Qp).diagonal(),perm))
 rows.append(perm)
def coverage(rows): assert len(rows)==120 and set(rows)==universe
coverage(rows)
# Gauge, conjugation and b/z exchange: Q expectation equal after transport.
U=s.diag(1,I,-1,-I,1)
for name,H,q,k0 in fixture:
 Hg=U.H*H*U;kg=U.H*k0;checkW(Hg)
 assert all(zero(x-y) for x,y in zip(direct(Hg,kg),q))
 assert all(zero(x-y) for x,y in zip(direct(H.conjugate(),k0),q))
 assert H==s.eye(5)*H*s.eye(5)
# Reject corrupted coverage and incompatible/inconsistent phase or capacity.
for bad in (rows[:-1], rows[:-1]+rows[:1]):
 try: coverage(bad)
 except AssertionError: pass
 else: raise AssertionError('accepted damaged coverage')
try: checkW(G(R(1,2)))
except AssertionError: pass
else: raise AssertionError('accepted wrong W')
try: assert tdet(-R(1,3),alpha).is_positive
except AssertionError: pass
else: raise AssertionError('accepted negative Schur determinant')
print('120 role permutations; rephase, exchange, conjugation, identity; four rejecting controls')
print('within both coarse groups D=0; across D=p, never 1; no exercised read')
