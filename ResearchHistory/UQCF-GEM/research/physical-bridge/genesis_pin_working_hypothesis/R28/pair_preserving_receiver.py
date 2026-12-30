"""Exact finite controls for R28 pair-preserving receiver theorem.
Python 3 / SymPy 1.14, assert enabled, no sampling.
"""
import sympy as s
from itertools import combinations, product
assert __debug__
X=s.Matrix([[0,1],[1,0]])
Z=s.diag(1,-1)
I=s.eye(2); O=s.zeros(2)
n=4; I4=s.eye(n)
# Common source-only permutation is deliberate: exact contrast fixation is not required.
U=I4[:,[2,0,3,1]]
def trace_distance(A):
    assert A==A.H
    return s.simplify(sum(s.Abs(v)*m for v,m in A.eigenvals().items())/2)
def partials(W,A,k):
    T=W*A*W.H
    Src=s.Matrix(n,n,lambda i,j:s.simplify(sum(T[i*k+a,j*k+a] for a in range(k))))
    Rec=s.Matrix(k,k,lambda a,b:s.simplify(sum(T[i*k+a,i*k+b] for i in range(n))))
    return Src,Rec
def flag(Ps,k=None):
    if k is None:k=len(Ps)
    assert sum(Ps,s.zeros(n))==I4
    for i,P in enumerate(Ps):
        assert P==P.H and P*P==P
        for Q in Ps[:i]:assert P*Q==s.zeros(n)
    W=sum((s.kronecker_product(U*P,s.eye(k)[:,i]) for i,P in enumerate(Ps)),s.zeros(n*k,n))
    assert W.H*W==I4
    return W,k
def pair_tests(label,Ds,W,k,expected,require_change=True):
    pairs=Ds+[Ds[0]-Ds[1]]
    assert all(A==A.H and A.trace()==0 for A in Ds)
    assert all(v>0 for A in Ds for v in (I4/4+A/32).eigenvals())
    # Centered square line and each block's quadratic-form rank.
    C=[A*A-s.trace(A*A)*I4/4 for A in pairs]
    assert s.Matrix.hstack(*(s.Matrix(list(A)) for A in C)).rank()==1
    ranks=[s.Matrix([[s.trace(A[a:a+2,a:a+2]*B[a:a+2,a:a+2])/2 for B in Ds] for A in Ds]).rank() for a in (0,2)]
    print(label,'ranks',ranks)
    changed=False
    for vals in ((1,0),(0,1),(1,-1),(1,1)):
        A=(vals[0]*Ds[0]+vals[1]*Ds[1])/32
        S,R=partials(W,A,k)
        t=trace_distance(A); ts=trace_distance(S); tr=trace_distance(R)
        bound=sum(trace_distance(A[a:a+2,a:a+2]) for a,r in zip((0,2),ranks) if r==1)
        assert (ts,tr)==(t,bound)
        assert tr==expected(vals)
        changed|=(S!=A)
        print(' ',vals,'global/source',t,'receiver',tr)
    if require_change: assert changed
    print(' matrix change:',changed)
Ptop=s.diag(1,1,0,0)
Pbottom=I4-Ptop
P=[I4[:,i]*I4[:,i].H for i in range(4)]
W,k=flag([Ptop,Pbottom])
pair_tests('both rank-two',[s.diag(2*X,Z),s.diag(2*Z,X)],W,k,lambda c:0)
pair_tests('rank-two and zero',[s.diag(X,O),s.diag(Z,O)],W,k,lambda c:0)
W,k=flag([P[2],I4-P[2]])
pair_tests('rank-two and rank-one',[s.diag(2*X,Z),s.diag(2*Z,O)],W,k,lambda c:s.Rational(abs(c[0]),32))
W,k=flag(P)
Ds=[s.diag(Z,O),s.diag(O,Z)]
pair_tests('two rank-one',[*Ds],W,k,lambda c:s.Rational(abs(c[0])+abs(c[1]),32))
# Every possible collision of two of the four classical sign labels loses some contrast.
for i,j in combinations(range(4),2):
    Q=[P[i]+P[j]]+[P[l] for l in range(4) if l not in (i,j)]
    W,k=flag(Q)
    losses=[]
    for a,b in product((-1,0,1),repeat=2):
        if a==b==0:continue
        A=(a*Ds[0]+b*Ds[1])/32
        S,R=partials(W,A,k)
        assert S==U*A*U.H
        losses.append(trace_distance(R)<trace_distance(A))
    assert any(losses)
print('Four-label test: all six possible single collisions lose a contrast PASS')
# Keep only one of two independent pair distances; receiver can now learn it.
Ds=[s.diag(2*X,Z),s.diag(2*Z,X)]
pos=s.diag((I+X)/2,(I+Z)/2)
W,k=flag([pos,I4-pos])
A,B=[D/32 for D in Ds]
SA,RA=partials(W,A,k);SB,RB=partials(W,B,k)
assert trace_distance(SA)==trace_distance(A)==trace_distance(RA)==s.Rational(3,32)
assert trace_distance(SB)==0 and trace_distance(B)==s.Rational(3,32)
print('Nonspanning preservation: receiver',trace_distance(RA),'second source',trace_distance(SB),'PASS')
# Preserve global information alone: route whole input to receiver with constant source.
W=s.kronecker_product(I4[:,0],I4);assert W.H*W==I4
SA,RA=partials(W,A,4)
assert SA==s.zeros(n) and RA==A
print('Global-only preservation: source',trace_distance(SA),'receiver',trace_distance(RA),'PASS')
# Identity does not require a new response.
W=s.kronecker_product(I4,s.ones(1,1));SA,RA=partials(W,A,1)
assert SA==A and RA==s.zeros(1)
print('Stationary identity PASS')
print('PASS')
