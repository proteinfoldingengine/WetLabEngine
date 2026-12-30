"""Exact deterministic conditional finite-QM single-source-state counterexample.
Reconstruct frozen [253] writer; no randomized campaign or physical occurrence."""
import sympy as s
q=s.Rational
I=s.eye(3); z,x,u=I.columnspace(); n=s.ones(3,1)/s.sqrt(3)
F=s.Matrix([[0,0,0],[0,q(1,4),-q(1,6)],[0,-q(1,6),q(5,9)]])
h=s.simplify((n.H*F*n)[0])
checks=0
def ck(b):
 global checks
 assert bool(b)
 checks+=1
def simp(M): return M.applyfunc(s.simplify)
def eq(A,B): return simp(A-B)==s.zeros(*A.shape)
def pr(v): return v*v.H
def kr(*a): return s.kronecker_product(*a)
# Source [253], 9 record slots; no supplied new physical update.
basis=[I/s.sqrt(3),s.diag(1,-1,0)/s.sqrt(2),s.diag(1,1,-2)/s.sqrt(6)]
for i,j in ((0,1),(0,2),(1,2)):
 M=I[:,i]*I[:,j].T
 basis += [(M+M.H)/s.sqrt(2),s.I*(M-M.H)/s.sqrt(2)]
K=[s.sqrt(q(8,3))*basis[0]]+[v/s.sqrt(24) for v in basis[1:]]
A=s.Matrix.hstack(kr(x,n),kr(u,z))
W=s.Matrix.vstack(*[kr(k,I)*A for k in K])
ck(eq(W.H*W,s.eye(2)));ck(h==q(17,108));ck(eq(F*z,s.zeros(3,1)))
def ro(T,p,i): return s.Matrix([T[9*r+3*p+o,i] for r in range(9) for o in range(3)])
def assemble(cols):
 return s.Matrix(81,2,lambda r,i:cols[i][(r%9)//3][3*(r//9)+r%3])
v=[[ro(W,p,i) for p in range(3)] for i in range(2)]
for i,high in [(0,1),(1,2)]:
 for p in range(3):
  for k in range(3):
   ck(s.simplify((v[i][p].H*v[i][k])[0])==(q(11,12) if p==k==high else q(1,24) if p==k else 0))
for p in range(3):
 for k in range(3):
  ck(s.simplify((v[0][p].H*v[1][k])[0])==(q(7,8)/s.sqrt(3) if p==1 and k==2 else 0))
T=assemble([[v[1][0],v[0][1],v[0][2]],[v[1][1],v[0][0],v[1][2]]])
ck(eq(T.H*T,s.eye(2)))
B=s.eye(2)/2
def ro_state(T,B):
 return simp(sum((s.Matrix.hstack(ro(T,p,0),ro(T,p,1))*B*s.Matrix.hstack(ro(T,p,0),ro(T,p,1)).H for p in range(3)),s.zeros(27)))
def Choi(T):
 C=s.Matrix.hstack(*[s.Matrix([T[9*r+3*p+o,i] for r in range(9) for o in range(3) for i in range(2)]) for p in range(3)])
 return simp(C*C.H)
def unread(T,B,P=pr(z)):
 return s.simplify(sum(s.trace(kr(P,F)*T[9*r:9*r+9,:]*B*T[9*r:9*r+9,:].H) for r in range(9)))
def token(g):
 M=(6*pr(g)-I)/(3*s.sqrt(3))
 return s.Matrix([s.simplify(s.trace(f.H*M)) for f in basis])
def selected(T,B,g,P=pr(z)):
 S=simp(3*kr(token(g).H,s.eye(9))*T); post=simp(S*B*S.H)
 d=s.simplify(s.trace(post)); J=s.simplify(s.trace(kr(P,F)*post))
 return d,s.simplify(J/d)
ck(eq(ro_state(W,B),ro_state(T,B)));ck(not eq(Choi(T),Choi(W)))
ck(eq(kr(s.eye(9),pr(z),F)*T,s.zeros(81,2)))
g=(z+u)/s.sqrt(2)
d,p=selected(W,B,g); dt,pt=selected(T,B,g)
ck(d==dt==q(7,8));ck(p==pt==0)
ck(unread(W,B)==h/48);ck(unread(T,B)==0)
# Both output global spectra and recovery match; for arbitrary logical rho T†T=I.
ck(eq(T.H*(T*B*T.H)*T,B))
# Not even the actual original_raw source state is claimed retained: unequal weights
# and coherent inputs are tested and fail the single-state equality.
for M in [s.diag(q(9,14),q(5,14)),s.Matrix([[q(9,14),-s.sqrt(3)/7],[-s.sqrt(3)/7,q(5,14)]])]:
 ck(not eq(ro_state(W,M),ro_state(T,M)))
# Pure input: source purification freedom; pure state equality already implies the
# local unitary for THAT input. Test pure |0> and coherent |+>, three pointer gauges.
for v0 in [s.Matrix([1,0]),s.Matrix([1,1])/s.sqrt(2)]:
 M=pr(v0); a=M[0,0]
 for U in [I,s.Matrix([[0,0,1],[0,1,0],[1,0,0]]),s.Matrix([[0,1,0],[1,0,0],[0,0,1]])]:
  S=kr(s.eye(9),U,I)*W; t=s.simplify(abs((z.H*U*x)[0])**2)
  ck(eq(ro_state(W,M),ro_state(S,M)))
  J=unread(S,M); dd,pp=selected(S,M,g)
  ck(J==a*h*(q(1,24)+q(7,8)*t))
  ck(J>=a*h/24);ck(J==a*h/24+q(7,4)*dd*pp)
# Co-permutation of alternate output and fixed-effect label; contrasts invariant.
P=s.Matrix([[0,1,0],[1,0,0],[0,0,1]])
ck(unread(kr(s.eye(9),P,I)*T,B,P*pr(z)*P.H)==0)
print('mixed input B=I/2: same complete R+O state, different Choi; source J',unread(W,B),'alternate J',unread(T,B),'quiet likelihood',d,'quiet',p)
print('unequal-prior and original_raw rejecting controls; pure-input conditional floor checked')
print('PASS',checks,'exact assertions')
