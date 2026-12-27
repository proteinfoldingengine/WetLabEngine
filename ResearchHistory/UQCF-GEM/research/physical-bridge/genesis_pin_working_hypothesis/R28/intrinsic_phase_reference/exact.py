"""Exact comparison controls. SymPy 1.14.0. Run with assertions."""
import sympy as s
if not __debug__:
    raise RuntimeError("Enable assertions")
K, j, tr = s.kronecker_product, s.I, s.trace
I, e, E = s.eye(2), s.eye(4), s.eye(8)
X, Z = s.Matrix([[0,1],[1,0]]), s.diag(1,-1)
F, G = K(I,I,X), K(X,X,X)
p, m = (e[:,0]+e[:,3])/s.sqrt(2), (e[:,0]-e[:,3])/s.sqrt(2)
def pr(x):
    return x*x.H
def eq(a,b):
    assert s.simplify(a-b) == s.zeros(*a.shape) if isinstance(a,s.MatrixBase) else s.simplify(a-b)==0
def drop(M,k):
    def ix(x,t):
        l=[x//2,x%2]
        l.insert(k,t)
        return 4*l[0]+2*l[1]+l[2]
    return s.Matrix(4,4,lambda a,b:sum(M[ix(a,t),ix(b,t)] for t in (0,1)))
def proj(a,b):
    return (K(pr(a*p+j*b*m),pr(I[:,0]))+K(pr(a*p-j*b*m),pr(I[:,1]))).applyfunc(s.expand)
def half(M):
    return s.simplify(sum(abs(t)*n for t,n in M.eigenvals().items())/2)
def inspect(R,x,y):
    eq(R,R.H)
    eq(R*R,R)
    eq(tr(R),2)
    eq(drop(R,2),B)
    eq(tr(T*R),v*x)
    eq(tr(S*R),v*y)
    # The ordered triple trace uses only Q, its lifted reduction, and R.
    eq(s.im(tr(Q*K(B,I)*R).expand(complex=True)),r*v*y)
    for k in [0,1]:
        eq(tr(drop(S,k)*drop(R,k)),v*y)
    res=R-D-x*T-y*S
    eq(tr(res.H*res),v*(1-x*x-y*y))
for r in [s.Rational(1,3),s.Rational(3,5),s.Rational(4,5)]:
    a,b=s.sqrt((1+r)/2),s.sqrt((1-r)/2)
    Q=proj(a,b)
    B=drop(Q,2)
    L=K(pr(p),I)
    D=K(B,I/2)
    T=Q-D
    S=j*(L*Q-Q*L)
    v=1-r*r
    eq(B,(1+r)*pr(p)+(1-r)*pr(m))
    eq(tr(T*T),v)
    eq(tr(S*S),v)
    eq(tr(T*S),0)
    eq(F*Q.conjugate()*F,Q)
    for k in (0,1,2):
        eq(drop(T,k),s.zeros(4))
    for z in [1,-1,j,-j,(3+4*j)/5,(-3+4*j)/5]:
        U=E+(z-1)*L
        R=(U*Q*U.H).applyfunc(s.expand)
        inspect(R,s.re(z),s.im(z))
        eq(R,D+s.re(z)*T+s.im(z)*S)
        eq(G*R*G,R)
        eq(K(I,I,Z)*R*K(I,I,Z),R)
        eq(F*R*F,D-s.re(z)*T-s.im(z)*S)
        eq(F*R.conjugate()*F,D+s.re(z)*T-s.im(z)*S)
    plus,minus,hidden=D+S,D-S,D-T
    eq(F*plus*F,minus)
    eq(half((Q-hidden)/2),s.sqrt(v))
    for k in [0,1]:
        eq(drop(plus,k)-e/2,drop(S,k))
        eq(drop(S,k),a*b*K(Z,Z))
        eq(half(drop(plus-minus,k)/2),s.sqrt(v))
        eq(half(drop(plus-Q,k)/2),s.sqrt(v)/2)
        eq(half(e/3-2*drop(plus,k)/3),2*s.sqrt(v)/3)
    # An axis tilted to give projection 3/5 onto the original C direction.
    A=K(I,I,s.Matrix([[2,-1],[1,2]])/s.sqrt(5))
    inspect(A*plus*A.H,0,s.Rational(3,5))
    # A fixed-AB projector with a changed C marginal and zero coordinates.
    w=K(p,I[:,0])
    u=s.sqrt(r)*K(p,I[:,1])+s.sqrt(1-r)*K(m,I[:,0])
    mixed=pr(w)+pr(u)
    inspect(mixed,0,0)
    eq(sum((mixed[2*k:2*k+2,2*k:2*k+2] for k in range(4)),s.zeros(2)),s.diag(2-r,r))
    # Moving the AB support invalidates the fixed-AB norm step.
    bad=K(pr(e[:,1]),I)
    eq(tr(T*bad),0)
    eq(tr(S*bad),0)
    eq(tr((bad-D)**2),3+r*r)
    assert drop(bad,2)!=B
    print("r",r,"opposite sigma pair",s.sqrt(v),"from unchanged",s.sqrt(v)/2,"within contrast",2*s.sqrt(v)/3)
for r in [s.S(0),s.S(1)]:
    Q=proj(s.sqrt((1+r)/2),s.sqrt((1-r)/2))
    B=drop(Q,2)
    if r==0:
        eq(B,pr(p)+pr(m))
        assert B.eigenvals()[1]==2
    else:
        eq(Q,K(B,I/2))
print("18 boundary comparisons, 6 interior projections, 3 changed AB and both endpoints passed")
