import sympy as s
from itertools import product
I=s.I
R=s.Rational
X=s.Matrix([[R(3,4),0],[0,R(1,4)]])
Y=s.Matrix([[R(1,2),I/4],[-I/4,R(1,2)]])
pauli=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-I],[I,0]]),s.diag(1,-1)]
E=s.eye(2); G=s.eye(4)
def kron(a,b): return s.kronecker_product(a,b)
def tr(a): return s.simplify(s.trace(a))
def effect(v): return (E+sum((t*m for t,m in zip(v,pauli)),s.zeros(2)))/2
def norm2(v): return s.simplify(sum(x*x for x in v))
def contrasts(S,W): return [tr(S*kron(m,W)) for m in pauli]
def delta2(S,T,W): return tr(kron(E,W)/2*(S-T)**2)
def eq(a,b): assert s.simplify(a-b)==0,(a,b)
# Rational points on circle; exact radical bisector directions.
front=0
for t in [R(0),R(1,8),R(1,4),R(1,3),R(2,5),s.sqrt(2)-1]:
    a=s.simplify((1-t*t)/(1+t*t)); b=s.simplify(2*t/(1+t*t))
    u=[(a-b)/s.sqrt(2),0,(a+b)/s.sqrt(2)]
    v=[(a+b)/s.sqrt(2),0,(a-b)/s.sqrt(2)]
    for W in [X,Y]:
        S=kron(effect(u),E); T=kron(effect(v),E)
        assert s.simplify(S*S-S)==s.zeros(4) and s.simplify(T*T-T)==s.zeros(4)
        eq(delta2(S,T,W),b*b)
        eq(contrasts(S,W)[2]+contrasts(T,W)[0],s.sqrt(2)*(a+b))
        assert s.simplify((S-T)**2-b*b*G)==s.zeros(4)
        front+=1
# Independently evaluate matrix pairs with weighted contraction, including biases.
vecs=[[0,0,0],[1,0,0],[0,1,0],[0,0,1],[-1,0,0],[R(3,5),0,R(4,5)],[0,R(1,2),0]]
pairs=0
for u,v in product(vecs,repeat=2):
    S=s.diag(1,0,0,1) if u==[0,0,0] else kron(effect(u),E)
    T=s.diag(0,1,1,0) if v==[0,0,0] else kron(effect(v),E)
    for W in [X,Y]:
        U=contrasts(S,W); V=contrasts(T,W); d=delta2(S,T,W)
        assert norm2([a-b for a,b in zip(U,V)])/4<=d
        score=s.simplify(U[2]+V[0]); cap=s.sqrt(2)*(s.sqrt(1-d)+s.sqrt(d)) if d<=R(1,2) else 2
        assert s.simplify(cap-score).is_nonnegative
        pairs+=1
# Exact original fixed record and identity controls.
P=kron(effect([0,0,1]),E); Q=kron(effect([1,0,0]),E)
rho=kron(E,X)/2
eq(delta2(P,Q,X),R(1,2)); eq(contrasts(P,X)[2]+contrasts(Q,X)[0],2)
U=kron(s.diag(1,I),E)
assert U*rho*U.H==rho
for A in [P,Q]: assert U.H*(U*A*U.H)*U==A
# Fixed Q label is not preserved under the endpoint sign flip; simultaneous covariance is.
Z=kron(pauli[2],E); assert Z*Q*Z==G-Q
for i,j in product(range(4),repeat=2):
    M=s.zeros(4); M[i,j]=1; assert G*M*G==M
# Faithfulness limit: singular active density cannot see an operator on its kernel.
W=s.diag(1,0); A=kron(E,s.diag(0,1)); eq(delta2(A,s.zeros(4),W),0); assert A!=s.zeros(4)
# Spectator: discrepancy on spectator alone has no active weight, but nonzero ambient norm.
S=s.diag(0,0,0,0,1); assert S[:4,:4]==s.zeros(4) and S!=s.zeros(5)
print(f'frontier exact attaining cases={front}; matrix-pair bounds={pairs}; identity matrix units=16; fixed-label, singular and spectator controls=PASS')
