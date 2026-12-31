"""R29 Supplement D. Exact checks with Python 3.12 and SymPy 1.14."""
from itertools import product
from sympy import Matrix, Rational as R, eye, zeros, I, diag, sqrt, simplify
if not __debug__:
    raise RuntimeError("Run with assertions")
U=eye(4)
def e(i,j): return U[:,i]*U[:,j].H
def C(t,a,b):
    return Matrix([[1,t,a,t],[t,1,t,b],[a.conjugate(),t,1,t],[t,b.conjugate(),t,1]])
def face(P,x): return P*x*P+(U-P)*x*(U-P)
def channel(kraus): return lambda X:sum((k*X*k.H for k in kraus),zeros(4))
def probe(X,i):
    v=U[:,i]+U[:,i+2]
    return (v.H*X*v)[0]/4
def support_rank(K,H):
    # Complex linear constraints on coefficient matrix: TP, unital, edge images.
    cols=[]
    for A,B in product(K,repeat=2):
        col=(B.H*A).reshape(16,1)
        for X in [U]+H: col=col.col_join((A*X*B.H).reshape(16,1))
        cols.append(col)
    return Matrix.hstack(*cols).rank()

def exercise(z,t):
    H=[e(0,1),e(1,2),e(2,3),z*e(3,0)]
    H=[x+x.H for x in H]
    W=e(1,0)+e(2,1)+e(3,2)+z.conjugate()*e(0,3)
    assert W.H*W==U and all(W*H[i]*W.H==H[(i+1)%4] for i in range(4))
    for signs in product([-1,1],repeat=4):
        D=diag(*signs)
        assert all(D*X*D==signs[i]*signs[(i+1)%4]*X for i,X in enumerate(H))
    states=[(U+s*x)/4 for x in H for s in (1,-1)]
    P=[(x*x+s*x)/2 for x in H for s in (1,-1)]
    assert all(p*p==p and p.trace()==1 and states[i]*p==p/2 for i,p in enumerate(P))
    m=t*t+(1-t*t)*I
    star=C(t,1,1)
    plus,minus=C(t,1,m),C(t,1,m.conjugate())
    shift=U[:,[1,2,3,0]]
    orbit=[shift**k*plus*(shift.H)**k for k in range(4)]
    avg=sum(orbit,zeros(4))/4
    r=(1+t*t)/2
    assert avg==C(t,r,r) and orbit[2]==minus
    assert len({tuple(x) for x in orbit})==4
    assert [x.rank() for x in orbit+[star,avg]]==[2,2,2,2,2,4]
    for B in orbit+[star,avg,C(t,t,t)]:
        assert B.is_positive_semidefinite
        assert all(B.multiply_elementwise(x)==t*x for x in H)
    assert C(t,t,t).rank()==4
    assert all(probe(star,i)==1 and probe(avg,i)==(1+r)/2 for i in (0,1))
    parity=diag(1,-1,1,-1)
    assert all(star.multiply_elementwise(e(i,j))==((1+t)*e(i,j)+(1-t)*parity*e(i,j)*parity)/2
               for i,j in product(range(4),repeat=2))
    def read(B,i,k,l,j):
        return simplify((face(P[l],P[j])*B.multiply_elementwise(face(P[k],states[i]))).trace())
    for B in [star,avg,plus,minus]:
        assert simplify(read(B,0,6,4,2)-R(1,4)-(B[1,3]*z.conjugate()).as_real_imag()[0]/16)==0
        assert simplify(read(B,0,6,6,0)-R(1,4)-(t+B[1,3].as_real_imag()[0])/16)==0
    if t!=R(1,2): return
    inputs=[face(p,x) for p,x in product(P,states)]
    effects=[face(p,q) for p,q in product(P,P)]
    for B in [plus-minus,star-avg]:
        delta=[B.multiply_elementwise(x) for x in inputs]
        gaps=[abs(sum(x[i,j]*y[j,i] for i,j in [(0,2),(2,0),(1,3),(3,1)])) for x,y in product(delta,effects)]
        expected=(1-t*t)/32 if B==star-avg else (1-t*t)*abs(z.as_real_imag()[1])/8
        assert max(gaps)==expected
        print("phase, settings, maximum, maximizers",z,len(gaps),max(gaps),gaps.count(max(gaps)))
    print("old read (+,-,star,avg), repeated face (star,avg)",
          [read(B,0,6,4,2) for B in (plus,minus,star,avg)],[read(B,0,6,6,0) for B in (star,avg)])
    A=e(2,0)+z.conjugate()*e(0,2)
    B=W*A*W.H
    assert W*B*W.H==A
    M=channel([sqrt(t)*U,sqrt(1-t)*A,sqrt(1-t)*B])
    assert M(U)==U and A.H*A+B.H*B==U and all(M(x)==t*x for x in H)
    even=e(0,0)+e(2,2)
    allK=[[even,U-even],[U,e(0,0)-e(2,2),e(1,1)-e(3,3)],[U,A,B]]
    ranks=[support_rank(K,H) for K in allK]
    assert ranks==[4,9,9]
    print("support constraint ranks",ranks)
    def score(f):
        return sum((face(P[2*((i-1)%4)+s],P[2*i])*f(face(P[2*((i-1)%4)+s],states[2*i]))).trace()
                   for i,s in product(range(4),range(2)))/8
    opp=[(U[:,i]+s*U[:,i+2]) for i in (0,1) for s in (1,-1)]
    pinch=channel([v*v.H/2 for v in opp])
    real=lambda X:t*X+(1-t)*pinch(X)
    assert real(e(0,0))!=e(0,0) and all(real(x)==t*x for x in H)
    K=[]
    for i in range(4):
        V=U-2*P[2*((i-1)%4)]
        K.append(V*H[i]*V)
    span=Matrix.hstack(*(x.reshape(16,1) for x in K)).rank()
    assert span==(4 if z==I else 2)
    fs=[star.multiply_elementwise,avg.multiply_elementwise,M,real]
    for f in fs:
        assert simplify(score(f)-R(1,4)-(t+sum((x*f(x)).trace() for x in K)/8)/16)==0
    assert (score(real)==score(star.multiply_elementwise))==(z==-1)
    print("opposite span, scores (star,avg,mixed support,real)",span,[simplify(score(f)) for f in fs])
for z in (I,R(-1)):
    for t in [R(1,4),R(1,2),R(3,4)]: exercise(z,t)
