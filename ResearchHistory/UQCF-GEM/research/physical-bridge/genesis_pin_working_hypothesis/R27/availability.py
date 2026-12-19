"""R27 common channel test. Python 3 with SymPy. Assertions required."""
import sympy as s
from itertools import combinations
if not __debug__:
    raise RuntimeError("Run with assertions")
R=s.Rational
a=s.sqrt(R(3,2))
x=s.Matrix([8,a,0])
y=s.Matrix([0,s.I*a,0])
z=s.Matrix([0,0,s.sqrt(5)])
def dot(v,w):return s.expand((v.H*w)[0])
def norm(v):return dot(v,v)
def outer(v):return (v*v.H).applyfunc(s.expand)
def e2(T):return s.expand((T.trace()**2-(T*T).trace())/2)
def zero(T):return all(s.simplify(v)==0 for v in T)
Q=[x-y+z,x-y-z,x+y+z,x+y-z]
assert all(s.Matrix.hstack(*C).rank()==3 for C in combinations(Q,3))
A,B,C,D=map(outer,Q)
# Reconstruct the unique collision from the dephased, token-discarded map.
J=A/72
K=s.eye(3)-J
def diagmap(T):return (J*T*J+K*T*K).diagonal().T.applyfunc(s.simplify)
L=s.Matrix.hstack(*map(diagmap,(A,B,C,D)))
w=s.Matrix([1637,-1947,-1736,2046])
assert L.rank()==3 and zero(L*w)
M=(1637*A+2046*D)/3683
N=(1947*B+1736*C)/3683
P=outer(x)/norm(x)
assert not zero(M-N) and zero(diagmap(M-N))
assert M.rank()==N.rank()==2 and M.col_join(N).rank()==3
for T in [M,N]:
    assert s.Matrix.hstack(T,x).rank()==2
    assert e2(T-outer(x))<0
    assert s.expand((T-62*P).det())==0 and e2(T-62*P)>0
    assert s.expand((T-62*P).trace())==10
print("Targets recovered. Three versus one impossible. 03|12 fails positivity.")
assert norm(z)==5 and norm(x-y)==norm(x+y)==67
goal=s.expand(s.Abs(dot(x-y,x+y))**2)
assert goal==4105
U,V=M-5*P,N-5*P
for T in [U,V]:
    assert T.trace().expand()==67 and e2(T)>0 and T.det().expand()==0
t=s.expand((U*V).trace())
p=e2(U*V)
assert p>0 and t<4103 and (4103-t)**2<4*p<(4104-t)**2
print("01|23 impossible. Squared purification bound strictly between 4103 and 4104, required",goal)
assert all(0<s.expand(s.Abs(dot(Q[i],Q[j]))**2)<5184 for i,j in combinations(range(4),2))
# Explicit common effects for 02|13 with no input label.
S,E,T=s.eye(3).columnspace()
F=[outer(S/8+sign*T/s.sqrt(5))*R(5,2) for sign in [1,-1]]
F.append(s.eye(3)-sum(F,s.zeros(3)))
assert zero(F[2]-s.diag(R(59,64),1,0))
def weight(q,f):return s.expand(dot(q,f*q))
for i,q in enumerate(Q):
    weights=[weight(q,f) for f in F]
    assert weights==([10,0,62] if i%2==0 else [0,10,62])
    for m,n in [(M,N),(N,M)]:
        states=[(m-62*P)/10,(n-62*P)/10,P]
        out=sum((b*state for b,state in zip(weights,states)),s.zeros(3))
        assert zero(out-(m if i%2==0 else n))
print("02|13 works in both orientations. Effects sum to identity. All eight outputs exact.")
# After the first range split the P branch is common to every input.
probP=[s.expand(s.Abs(dot(Q[0],q))**2/72**2) for q in Q]
assert probP==[1,R(961,1296),R(265,288),R(1745,2592)]
assert w[0]+w[2]==-99
print("Common P probabilities",probP,"onward kernel group sum",w[0]+w[2])
