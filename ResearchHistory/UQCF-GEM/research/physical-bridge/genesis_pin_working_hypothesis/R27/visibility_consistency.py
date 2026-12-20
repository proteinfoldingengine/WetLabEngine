"""Exact R27 compatibility and fixed-geometry checks. Run with SymPy and assertions."""
import contextlib
import io
import sympy as s
if not __debug__:
    raise RuntimeError("Enable assertions")
with contextlib.redirect_stdout(io.StringIO()):
    from third_dependency import A1,A2,H,d,K,F,V,B,R,E,proj,zero,e
def rank(items):
    n=items[0].rows
    return s.Matrix.hstack(*(P.reshape(n*n,1) for P in items)).rank()
P=[proj(V.row_join(B)[:,i]) for i in range(7)]
assert rank(P)==6 and rank(P+[s.eye(3)])==7
assert rank([P[0],P[2],F,R*F*R.H])==4
print('Shared plane projector rank 4')
for L,J in [(s.eye(3),R),(A1,A2)]:
    obs=[T*X*T.H for T in (L,J) for X in P+[s.eye(3)]]
    n=L.rows
    rr=rank(obs)
    assert rr=={3:9,4:12}[n]
    print('Joint span',n,'constraint rank',rr,'hidden real dimension',n*n-rr)
# Orthogonal residuals give explicit independent local kernels in rank four.
b=s.Matrix([0,16,s.sqrt(20)])/s.sqrt(276)
Y=s.I*(b*e.H-e*b.H)
n1,n2=s.eye(4)[:,2],s.eye(4)[:,3]
C=n1*n2.H
ker=[A1*Y*A1.H,A2*Y*A2.H,C+C.H,s.I*(C-C.H)]
assert rank(ker)==4
assert all(s.simplify((X*Z).trace())==0 for X in ker for Z in obs)
print('Four independent simultaneous hidden directions PASS')
# Visible orthogonal pair, supported on its own occupied spans.
assert zero(H**3-d**2*H) and s.simplify(H.trace())==0 and H==H.H
D=[T*H*T.H/d for T in (A1,A2)]
FF=[T*F*T.H for T in (A1,A2)]
J=s.Matrix(2,2,lambda i,j:s.simplify((FF[i]*D[j]).trace()))
assert J[0,0]==J[1,1]==0 and all(s.simplify(abs(J[i,1-i])-K/d)==0 for i in (0,1))
assert J.rank()==2
print('Cross-score matrix',J.applyfunc(lambda z:z.evalf(11)))
# Four corners of the full-rank square. Norm bound applies to its interior too.
x,y=s.symbols('x y',real=True)
rho=s.eye(4)/4+(x*D[0]+y*D[1])/16
assert s.simplify(rho.trace())==1 and zero(rho-rho.H)
scores=s.Matrix([s.simplify((T*rho).trace()) for T in FF])
assert zero(scores-s.ones(2,1)/4-J*s.Matrix([x,y])/16)
for i in (-1,1):
    for j in (-1,1):
        state=rho.subs({x:i,y:j})
        assert all(s.simplify(state[:k,:k].det())>0 for k in range(1,5))
assert len({tuple(scores.subs({x:i,y:j})) for i in (-1,1) for j in (-1,1)})==4
print('Four positive definite corners, four distinct joint score pairs PASS')
# Nonorthogonal residual control, inner product 3/5.
L=A2.as_mutable()
L[:,2]=(3*n1+4*n2)/5
assert zero(L.H*L-s.eye(3))
obs=[T*X*T.H for T in (A1,L) for X in P+[s.eye(3)]]
assert rank(obs)==12 and rank(obs+[s.eye(4)])==13
print('Nonorthogonal residuals: hidden dimensions 4 locally, 3 with global trace PASS')
print('PASS')
