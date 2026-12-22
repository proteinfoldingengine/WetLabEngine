"""Retrospective proof by exact power expansion. Python 3.10+ with SymPy.
Run from the batch39 directory. This is a historical audit.
"""
import hashlib,json,math
from pathlib import Path
import sympy as s
if not __debug__: raise RuntimeError('Assertions required')
path=Path(__file__).resolve().parent
raw=(path/'archive39/82/RESULT.json').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='a60feb6ab4506e8049d72c6a4e85627ae6f9137e3509aa9da44e14f6f151df56'
d=json.loads(raw)
assert (d['candidate_index'],d['lambda'],d['edge'])==(46,-1,[0,1])
def h(a):return s.Rational(*float.fromhex(a).as_integer_ratio())
A=s.Matrix([[h(a)+s.I*h(b) for a,b in row] for row in d['input_hex']])
I,X,Y,Z=s.eye(2),s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-s.I],[s.I,0]]),s.diag(1,-1)
def op(i,W):return s.kronecker_product(*[W if j==i else I for j in range(3)])
E=s.eye(8); pauli=[[op(i,W) for W in (X,Y,Z)] for i in range(3)]
obs=sum(pauli,[])+[x*y for i,j in [(0,1),(1,2),(2,0)] for x in pauli[i] for y in pauli[j]]
c=json.loads((path/'../batch38/candidate46.json').read_text())['coefficients']
assert len(c)==36
T=(E+sum((s.Rational(a)*o for a,o in zip(c,obs)),s.zeros(8)))/8
N=A/A.trace()
assert T.trace()==N.trace()==1 and A.trace()!=1 and T!=N
B=op(0,Z)-op(0,X)*op(1,X)
assert B==B.H and B*B==2*E
q,t=s.symbols('q t',real=True)
def lower(X):
 assert X==X.H and all((X-E/40)[:i,:i].det(method='domain-ge').expand()>0 for i in range(1,9))
for X0 in [A,N,T]:lower(X0)
def expr(rho):
 r=(1+q)*rho/2+(1-q)*B*rho*B/4
 m=[s.expand((w*r).trace()) for w in obs[:18]]
 C=s.Matrix(3,3,m[9:])-s.Matrix(m[:3])*s.Matrix(m[3:6]).T
 return s.Poly(C.det().expand(),q,t,domain=s.QQ)
def bin4(i,j):return s.Rational(math.comb(i,j),math.comb(4,j))
lo=s.Rational('0.21949303007447'); hi=s.Rational('0.21949303007448')
def certify(f):
 assert f.degree(q)==4 and f.degree(t)<=4
 b=[[sum(a*bin4(i,r)*bin4(j,k) for (r,k),a in f.terms()) for j in range(5)] for i in range(5)]
 assert max(b[0])<0<min(b[4])
 slope=min(4*(b[i+1][j]-b[i][j]) for i in range(4) for j in range(5))
 assert slope>0
 def bound(x):return [sum(math.comb(4,i)*x**i*(1-x)**(4-i)*b[i][j] for i in range(5)) for j in range(5)]
 assert max(bound(lo))<0<min(bound(hi))
 roots=[]
 for a in [0,1]:
  p=s.Poly(f.as_expr().subs(t,a),q)
  assert p.count_roots(0,1)==1
  [((l,u),m)]=p.intervals(eps=s.Rational(1,10**65),inf=0,sup=1)
  assert lo<l<=u<hi and m==1
  roots.append(dict(q_interval=list(map(str,[l,u])),q_approx=str(s.N((l+u)/2,28)),strength_approx=str(s.N(-s.log((l+u)/2)/2,28))))
 return dict(degrees=list(map(int,f.degree_list())),bernstein=[list(map(str,r)) for r in b],slope_lower=str(slope),slope_approx=float(slope),q_lo_upper=str(max(bound(lo))),q_hi_lower=str(min(bound(hi))),endpoints=roots)
legacy=expr(A); blended=expr((1-t)*N+t*T)
assert list(map(str,s.Poly(legacy.as_expr(),q).all_coeffs()))==d['determinant_coefficients_descending']
data={'archived_trace_minus_one':str(A.trace()-1),'common_q_interval':list(map(str,(lo,hi))),'raw':certify(legacy),'normalized':certify(blended)}
assert data['normalized']['endpoints'][0]!=data['normalized']['endpoints'][1]
print(json.dumps(data,indent=2))
