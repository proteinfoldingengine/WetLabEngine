"""R29 C. Python 3 with SymPy. No optimization."""
from itertools import combinations, product
from sympy import Matrix as M, eye, zeros, I, Rational as R, diag, kronecker_product as kron, simplify, sqrt
if not __debug__:
    raise RuntimeError("Assertions required")
E=eye(4)
def unit(i,j):
    return E[:,i]*E[:,j].T
def edge(i,z=1):
    m=z*unit(i,(i+1)%4)
    return m+m.H
def corr(t,a,b):
    return M([[1,t,a,t],[t,1,t,b],[a.conjugate(),t,1,t],[t,b.conjugate(),t,1]])
def test(i,w=1):
    x=E[:,i]+w*E[:,i+2]
    return x*x.H/2
def probe(C,i,w=1):
    return simplify((test(i,w)*C.multiply_elementwise(test(i))).trace())
def ring(f,t):
    for i in range(4):
        for z in ([-1,I] if i==3 else [1]):
            H=edge(i,z)
            for s in [1,-1]:
                assert f(E+s*H)==E+s*t*H
def check(C,t):
    assert C==C.H and all(simplify(C.extract(ix,ix).det())>=0 for d in range(1,5) for ix in combinations(range(4),d))
    ring(C.multiply_elementwise,t)
    J=sum((kron(unit(i,j),C.multiply_elementwise(unit(i,j))) for i,j in product(range(4),repeat=2)),zeros(16))
    assert C.rank()==J.rank()
    return C.rank()

T=[E+edge(i) for i in range(3)]
S=sum(T,zeros(4))
assert S.is_positive_definite and S.det()==55
A=[x*S.inv() for x in T]
L=M.vstack(*(kron(x,E)-kron(E,x.T) for x in A))
assert L.rank()==15 and L*E.reshape(16,1)==zeros(48,1)
print("three plus states: det, commutator rank",S.det(),L.rank())
for z in (-1,I):
    pairs=0
    Hs=[edge(i,z if i==3 else 1) for i in range(4)]
    for pair in combinations(list(product(range(4),[-1,1])),2):
        assert any(all(D*(E+s*Hs[i])*D==E+s*Hs[i] for i,s in pair)
                   for D in (diag(1,*v) for v in product([1,-1],repeat=3) if v!=(1,1,1)))
        pairs+=1
    assert pairs==28
    print("closing phase, two-input controls",z,pairs)

phases=[1,-1,I,-I,R(3,5)+I*R(4,5),R(3,5)-I*R(4,5)]
n=0
for t in [R(1,4),R(1,2),R(3,4)]:
    for w in phases:
        b=t*t+(1-t*t)*w
        X=M([[1,0],[t,sqrt(1-t*t)],[1,0],[t,sqrt(1-t*t)*w]])
        C=corr(t,1,b)
        assert (X.conjugate()*X.T-C).applyfunc(simplify)==zeros(4)
        for D in [C,corr(t,b,1)]:
            assert check(D,t)==2
            p,q=probe(D,0),probe(D,1)
            assert max(p,q)==1 and min(p,q)>=t*t
            n+=1
        if t==R(1,2) and w in [I,-I]:
            print("w, plus, +i",w,probe(C,1),probe(C,1,I))
            assert probe(C,1)==R(5,8) and probe(C,1,I)==(1-w.as_real_imag()[1]*R(3,4))/2
print("rank-two cases",n)
t=R(1,2)
grid=0
for p,q in product([R(j,8) for j in range(1,9)],repeat=2):
    grid+=1
    C=corr(t,2*p-1,2*q-1)
    assert bool(C.is_positive_semidefinite)==bool(p*q>=t*t)
    if p*q<t*t:
        continue
    assert probe(C,0)==p and probe(C,1)==q
    target=1+int(bool(p<1))+int(bool(q<1))
    if p*q==t*t:
        assert C.rank()==target
    elif p==q==1:
        assert C.rank()==2
    else:
        if p<1:
            a,b=2*p-1+2*I*sqrt((1-p)*(p-t*t/q)),2*q-1
        else:
            a,b=2*p-1,2*q-1+2*I*sqrt((1-q)*(q-t*t/p))
        M1=corr(t,a,b)
        assert M1!=M1.conjugate()
        for D in [M1,M1.conjugate()]:
            assert check(D,t)==target
            assert (probe(D,0),probe(D,1))==(p,q)
assert grid==64
print("two-probe grid",grid)
# Points on the rank-three residual determinant curve at p=q=3/4
p=q=R(3,4)
curves=set()
for h in (R(1,3),R(1,2),R(2,3),R(3,4)):
    for sign1,sign2 in product([-1,1],repeat=2):
        a=2*p-1+2*I*sign1*sqrt((1-p)*(p-h))
        b=2*q-1+2*I*sign2*sqrt((1-q)*(q-t*t/h))
        curves.add((a,b))
        D=corr(t,a,b)
        assert check(D,t)==3 and (probe(D,0),probe(D,1))==(p,q)
print("distinct minimum-rank curve samples",len(curves))
assert check(corr(t,0,0),t)==3
assert check(corr(t,1,1),t)==2
assert check(corr(t,R(1,2),R(1,2)),t)==4
K=[x/sqrt(2) for x in [edge(0),edge(2),edge(1),unit(0,0)+unit(3,3)]]
def alt(x):
    return sum((k*x*k.H for k in K),zeros(4))
assert alt(E)==E and sum((k.H*k for k in K),zeros(4))==E
ring(alt,t)
assert all((test(i)*alt(test(i))).trace()==R(1,8) for i in [0,1])
assert alt(unit(0,0))!=unit(0,0)
assert M.hstack(*(k.reshape(16,1) for k in K)).rank()==4
print("non-Schur control",[(test(i)*alt(test(i))).trace() for i in [0,1]])

rho=diag(1,2,3)/6
p=M([1,2,2])/3
q=M([1,-2,2])/3
P,Q=p*p.H,q*q.H
assert (P*Q).trace()==R(1,81)
for w in phases:
    U=diag(1,w,1)
    assert (U*rho*U.H-rho).applyfunc(simplify)==zeros(3)
    m=U*P*U.H
    costs=[simplify(1-(m*x).trace()) for x in (P,Q)]
    assert costs==[simplify(1-(U*Q*U.H*x).trace()) for x in (Q,P)]
    assert sum(costs)==R(80,81)
    if w==I:
        assert costs==[R(40,81)]*2
    assert (costs[0]==0)==(w==1) and (costs[1]==0)==(w==-1)
assert (P-Q).eigenvals()=={0:1,sqrt(80)/9:1,-sqrt(80)/9:1}
d2=1-(P*Q).trace()
assert d2==R(80,81)
W=diag(1,-1,1)
assert W*P*W==Q and W*Q*W==P
# Ancilla first, three-dimensional system second
controlled=diag(eye(3),W)
assert controlled.H*controlled==eye(6)
def distance(A,B):
    return simplify(sum(abs(e)*mult for e,mult in (A-B).eigenvals().items())/2)
mixed=[]
for lam in [R(j,8) for j in range(9)]:
    anc=M([sqrt(1-lam),sqrt(lam)])
    def reduced(A):
        Y=controlled*kron(anc*anc.H,A)*controlled.H
        return Y[:3,:3]+Y[3:,3:]
    assert reduced(rho)==rho
    assert reduced(P)==(1-lam)*P+lam*Q and reduced(Q)==(1-lam)*Q+lam*P
    error=min(max(distance(reduced(P),a),distance(reduced(Q),b)) for a,b in [(P,Q),(Q,P)])
    assert error**2==min(lam,1-lam)**2*d2
    mixed.append(error**2)
assert max(mixed)==d2/4
print("squared minimax barriers",d2/2,max(mixed))
