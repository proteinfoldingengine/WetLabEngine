"""Algebraic controls for the retrospective two-plane comparison, no channel dynamics."""
import sympy as s
import json
if not __debug__:raise RuntimeError('Assertions required')
I=s.eye(3);P=s.diag(1,1,0); c=s.Rational(3,5); h=s.Rational(4,5)
U=s.Matrix([[1,0,0],[0,c,-h],[0,h,c]])
Z=s.Matrix([[0,-1,0],[1,0,0],[0,0,1]])
def spectrum(M):
 G=M.T*M;v=G.eigenvals()
 return sorted([s.sqrt(x) for x,m in v.items() for _ in range(m)],reverse=True)
def F(M):
 # column 1 and column 2 of each two-circuit example are orthogonal
 a,b,d=[M[:,i] for i in range(3)]
 assert a.dot(b)==0 and d==s.zeros(3,1) and a.norm()*b.norm()!=0
 V=s.Matrix.hstack(a/a.norm(),b/b.norm(),d)
 return V+V.cofactor_matrix()
def signed_frame(E):
 assert E.T*E==I and E.det()==1
 return E
def run(R,k):
 L=R*P
 assert L.T*L==P and L*L.T==U*P*U.T and F(L)==R
 diff=signed_frame(F(L**2))-R**2
 gap=s.trace(diff.T*diff)
 assert gap==4*(1-c)
 rows=[]
 for n in range(1,17):
  A=L**n; sv=spectrum(A)
  pred=([1,c**(n-1),0] if k==0 else [c**((n-1)//2),c**(n//2),0])
  assert sv==pred and A.rank()==2
  core=3-(I-A.T*A).rank()
  assert core==sv.count(1)
  assert core==([2,1][min(n-1,1)] if k==0 else max(3-n,0))
  rows.append(dict(n=n,sv=list(map(str,sv)),lossless=core))
 return dict(L=[list(map(str,row)) for row in L.tolist()],gap_squared=str(gap),powers=rows)
a=run(signed_frame(U),0); b=run(signed_frame(U*Z),1)
assert a['powers'][:2]==b['powers'][:2] and a['powers'][2]!=b['powers'][2]
x,y,r=s.symbols('x y r',real=True)
K=s.Matrix([[x,-y],[r*y,r*x]])
J=s.Matrix([[y,x],[0,0]]);J[1,:]=J[0,:]*K
assert s.expand(J.det()+y*(x*x+y*y))==0
expr=s.expand((s.eye(2)-(K**2).T*K**2).det()-(1-r*r)**2*y*y)
assert s.rem(expr,x*x+y*y-1,x)==0
for u,v in [(1,0),(-1,0),(0,1),(s.Rational(3,5),s.Rational(4,5))]:
 for g in [0,c,1]:
  D=K.subs({r:g,x:u,y:v})
  assert D.rank()==(1 if g==0 else 2)
  assert 2-(s.eye(2)-(D**2).T*D**2).rank()==(2 if g==1 else int(v==0))
print(json.dumps(dict(aligned=a,twisted=b),indent=2))
