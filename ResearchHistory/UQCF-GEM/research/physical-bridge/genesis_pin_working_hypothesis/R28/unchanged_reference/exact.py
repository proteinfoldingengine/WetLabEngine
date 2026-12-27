"""Exact checks of 36 boundary cases and an embedded matrix factor."""
import sympy as s
if not __debug__:
    raise RuntimeError("Run with assertions")
K, j, tr, root = s.kronecker_product, s.I, s.trace, s.sqrt
I, J, E = s.eye(2), s.eye(4), s.eye(8)
X = s.Matrix([[0,1],[1,0]])
Z = s.diag(1,-1)
Y = j*X*Z
p,m = (J[:,0]+J[:,3])/root(2), (J[:,0]-J[:,3])/root(2)
h, H, F, L = K(Z,Z), K(Z,I,Z), K(J,X), K(p*p.H,I)
def check(d):
    if hasattr(d,"shape"):
        assert all(s.expand(x)==0 for x in d)
    else:
        assert s.expand(d)==0
def ac(A):
    return s.Matrix(4,4,lambda u,w: sum(A[4*(u//2)+2*k+u%2,4*(w//2)+2*k+w%2] for k in range(2)))
def tags(x,y):
    return s.Matrix.hstack(*(a*p+k*b*(y+j*x)*m for k in (1,-1)))
def proj(V):
    return sum((K(V[:,k]*V[:,k].H,I[:,k]*I[:,k].H) for k in (0,1)),s.zeros(8)).applyfunc(s.expand)
def comm(A,B):
    return A*B-B*A
def untwist(V):
    return s.Matrix.hstack(V[:,0],(c*J+j*d*K(Z,I))*V[:,1])
def axis(B):
    return j*ac(comm(L,B))
def project(O):
    return sum((A*tr(A*O)/8 for A in basis),s.zeros(8))
points=[(s.Rational(x,5),s.Rational(y,5)) for x in range(-5,6) for y in range(-5,6) if x*x+y*y==25]
assert len(set(points))==12
for r in map(s.Rational,["1/3","3/5","4/5"]):
    a,b=root((1+r)/2),root((1-r)/2)
    q=2*a*b
    c,d=q/root(q*q+4*r*r),-2*r/root(q*q+4*r*r)
    check(c*c+d*d-1)
    Q=proj(tags(1,0))
    check(axis(Q)-a*b*h)
    # W' and exp(i t H) differ on the right by an AB-only unitary.
    W=K(J,s.diag(1,0))+K(c*J-j*d*K(Z,I),s.diag(0,1))
    check(W.H*W-E)
    pauli=[K(J,O) for O in (X,Y,Z)]
    basis=[E]+[(W*O*W.H).applyfunc(s.expand) for O in pauli]
    recovered=j*sum((comm(O,project(O)) for O in pauli),s.zeros(8))/(4*c*d)
    check(recovered-H)
    check(F*recovered*F+H)
    C=untwist(tags(1,0))
    check((C.H*C)[0,1]+r*c)
    B=untwist(tags(-1,0))
    check((B.H*B)[0,1]-3*r*c)
    for x,y in points:
        R=proj(tags(x,y))
        check(R*R-R)
        check(tr(R)-2)
        check(F*R*F-proj(tags(-x,-y)))
        check(R.conjugate()-proj(tags(-x,y)))
        check(axis(R)-x*axis(Q))
        check(tr(axis(R)*ac(R))-q*q*x*y)
        check(2*tr(axis(R)**2)+2*j*tr(axis(R)*ac(R))-q*q*(1+(x+j*y)**2))
        check(tr(recovered*R)-2*q*y)
        for O in basis[1:]:
            check(tr(R*O))
            check(tr((E-R)*O))
        if x==0:
            # Same Gram matrix after flipping one tag phase. Extend by I off support.
            B=untwist(tags(x,y))*Z
            check(B.H*B-C.H*C)
            V=(B*(C.H*C).applyfunc(s.expand).inv()*C.H+J-p*p.H-m*m.H).applyfunc(s.expand)
            check(V.H*V-J)
            U=(W*K(V,I)*W.H).applyfunc(s.expand)
            check(U*Q*U.H-R)
            for O in basis[1:]:
                check(comm(U,O))
            phase=E+(j*y-1)*L
            check(phase*Q*phase.H-R)
            assert any(any(s.simplify(e)!=0 for e in comm(phase,O)) for O in basis[1:])
    print("r",r,"12 states, xy, flip, factor, 2 conserving + 2 nonconserving transports OK")
