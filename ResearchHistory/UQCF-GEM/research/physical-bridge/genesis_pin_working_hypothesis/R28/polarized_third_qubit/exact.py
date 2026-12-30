"""Exact fixed-AB controls using full 8 by 8 matrices. Run with assertions."""
import sympy as S
if not __debug__:
    raise RuntimeError("Run with assertions")
K, tr, j, rt = S.kronecker_product, S.trace, S.I, S.sqrt
I, J, E = S.eye(2), S.eye(4), S.eye(8)
X=I[:,0]*I[:,1].T+I[:,1]*I[:,0].T
Z=S.diag(1,-1)
Y=j*X*Z
p,m=(J[:,0]+J[:,3])/rt(2),(J[:,0]-J[:,3])/rt(2)
W=K(p.row_join(m),I)
L=K(p*p.T,I)
F=K(J,Z)
def zero(t):
    t=S.expand(t)
    return t==0 or S.simplify(t)==0
def ck(t):
    if hasattr(t,'shape'):
        assert all(zero(z) for z in t)
    else:
        assert zero(t)
def drop(R,i):
    def index(n,b):
        a=[n//2,n%2]
        a.insert(i,b)
        return a[0]*4+a[1]*2+a[2]
    return S.Matrix(4,4,lambda a,b:sum(R[index(a,t),index(b,t)] for t in (0,1)))
def onlyC(R):
    return S.Matrix(2,2,lambda a,b:sum(R[2*t+a,2*t+b] for t in range(4)))
def build(r,k,u,v):
    return (W*(J+r*K(Z,I)+k*K(I,Z)+K(X,u)+K(Y,v))*W.T/2).applyfunc(S.expand)
def check(r,k,u,v):
    R=build(r,k,u,v)
    h,s,d=[tr(a*b)/2 for a,b in [(u,u),(v,v),(u,v)]]
    g=1-r*r
    ck(R.H-R)
    ck(R*R-R)
    ck(tr(R)-2)
    ck(drop(R,2)-((1+r)*p*p.T+(1-r)*m*m.T))
    ck(onlyC(R)-I-k*Z)
    ck(F*R*F-build(r,k,-u,-v))
    ck(h*s-d*d-r*r*k*k)
    ck(s*(g-s)-d*d-k*k*(r*r+s))
    D=R/2-(E-R)/6
    ck(onlyC(D)**2-4*k*k*I/9)
    for i in [0,1]:
        N=drop(R,i)
        M=j*drop(L*R-R*L,i)
        ck(N-(K(I,I+k*Z)+K(Z,u))/2)
        ck(M-K(Z,v)/2)
        ck(2*tr(M*M+j*M*N)/g-1-(2*(s+j*d)/g-1))
        ck(drop(D,i)**2-(h+k*k)*J/9)
        B=K(I,onlyC(R)/2)
        A=N/2
        comm=A*B-B*A
        ck(comm.H*comm-k*k*h*J/16)
    return R
for r in [S.Rational(1,3),S.Rational(3,5),S.Rational(4,5)]:
    n=0
    for k in [0,(1-r)/2,1-r]:
        g=1-r*r-k*k
        delta=rt(g*g-4*r*r*k*k)
        # Both roots including coalescence. Orthogonal extremes.
        for e in [-1,1]:
            h=(g+e*delta)/2
            check(r,k,rt(h)*X,rt(g-h)*Y)
            n+=1
        if k==0:
            check(r,k,rt(g/2)*X,rt(g/2)*X)
            n+=1
            continue
        b=rt(r*k)
        t=rt(1-(r+k)**2)
        A=check(r,k,b*X,t*X+b*Y)
        B=check(r,k,b*X,-t*X+b*Y)
        n+=2
        for i in range(3):
            ck(drop(A-B,i))
        ck(A.conjugate()-B)
        ck(((A-B)/2)**2-t*t*W*W.T/4)
        if r==S.Rational(3,5) and k==S.Rational(1,5):
            ck(t-S.Rational(3,5))
            ck(2*k/3-S.Rational(2,15))
            ck(2*rt(k*k+b*b)/3-S.Rational(4,15))
    assert n==11
    print("r",r,"11 exact cases: Gram, pairs, commutator, half turn, hidden separation OK")
# At r=0 the strict excess need not hold. The wrong cross sign fails idempotence.
A=build(0,S.Rational(3,5),S.zeros(2),S.Rational(4,5)*X)
ck(A*A-A)
ck(drop(A,1)-K(I,onlyC(A))/2)
B=build(S.Rational(3,5),S.Rational(1,5),rt(3)*X/5,(3*X-rt(3)*Y)/5)
assert any(not zero(t) for t in B*B-B)
ck(build(1,0,S.zeros(2),S.zeros(2))-L)
print("degenerate endpoints and wrong cross sign OK")
