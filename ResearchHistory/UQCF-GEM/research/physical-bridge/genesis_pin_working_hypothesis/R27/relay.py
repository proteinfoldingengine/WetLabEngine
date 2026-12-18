"""Run python R27/relay.py from the hypothesis folder. SymPy 1.14."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'R25'))
from four_arm import make_writer, check
from sympy import expand, eye, I, Rational as R, Matrix, simplify, zeros, sqrt

V,S,A,B = make_writer()
P = V*V.H
Q = eye(27)-P
T = A+B
D = T*Q
branches = [P,S*Q,D]
check('complete',sum((k.H*k for k in branches),zeros(27)),eye(27))

def prob(m):
    return expand((m.H*m).trace()/3)

# R26 note 29. Feed the unread token to the same range test
# with a fixed maximally mixed blank. Retain both outcomes.
from sympy import kronecker_product as kron
kappa = R(-7,2304)
for i in range(3):
    for j in range(3):
        x = eye(3)[:,i]*eye(3)[j,:]
        stream = V*x*V.H
        token = sum((stream[k::3,k::3] for k in range(3)),zeros(9))
        inp = kron(token,eye(3)/3)
        after = P*inp*P+Q*inp*Q
        dest = sum((after[k:k+3,k:k+3] for k in range(0,27,3)),zeros(3))
        check('relay',dest,kappa*x+(1-kappa)*x.trace()*eye(3)/3)

def run(W, ops=branches):
    check('normalized source',W.H*W,eye(3))
    # Each row block is a 3x3 pointer Kraus operator. Sum over every
    # branch and old token. No branch flag enters the next writer.
    pair = zeros(9)
    total = slot = joint = 0
    for k in ops:
        out = (k*W).applyfunc(expand)
        for i in range(9):
            x = out[3*i:3*i+3,:]
            if x == zeros(3):
                continue
            v = x.reshape(9,1)
            pair += v*v.H/3
            y = (V*x).applyfunc(expand)
            total += prob(y)
            # Second token slot 1 for a separate pure |0> input control.
            z = y[3:6,0]
            slot += (z.H*z)[0]
            # Bell probe: rearrange (new token, pointer, spectator)
            # into rows (new token, spectator) and columns pointer.
            m = Matrix(27,3,lambda r,j: y[3*(r//3)+j,r%3])
            joint += prob(P*m)
    check('total',total,1)
    local = sum((pair[j::3,j::3] for j in range(3)),zeros(3))
    check('pointer blind',local,eye(3)/3)
    bell = eye(3).reshape(9,1)/sqrt(3)
    fidelity = expand((bell.H*pair*bell)[0])
    assert 0 <= fidelity <= 1
    dest_bell = kappa*fidelity+(1-kappa)/9
    return tuple(map(simplify,[prob(D*W),joint,slot,dest_bell]))

def diff(name,plus,minus):
    a,b = run(plus),run(minus)
    print(name,a,b)
    gap = tuple(simplify(x-y) for x,y in zip(a,b))
    print('signed gaps',gap)
    u,v = run(plus,[S,T]),run(minus,[S,T])
    direct = tuple(simplify(x-y) for x,y in zip(u[1:],v[1:]))
    print('bypass',direct)
    return gap,direct

for a in (1,I):
    W = [(S+a*A+b*B)*V for b in (I,-I)]
    check('overlap',W[0].H*W[1],R(31,36)*eye(3))
    gap,direct = diff('four arms '+str(a),*W)
    assert gap[3] == (0 if a==1 else R(-35,559872))
    assert direct == (0,0,0)
    assert gap[:3] == ((0,0,0) if a==1 else (R(-85,3888),R(385,248832),R(43,248832)))

# H=P+T on span{V,TV}, L=H-I, L^2=I/9 there.
def fixed(sign,c,s):
    w = (S+sign*I*T)*V
    return (c*w-3*I*s*(P+T-eye(27))*w).applyfunc(expand)
for c,s in [(1,0),(sqrt(2)/2,sqrt(2)/2),(0,1)]:
    gap,direct = diff('fixed '+str(c),*[fixed(sign,c,s) for sign in (1,-1)])
    assert gap[:3] == tuple(2*c*s*x for x in (R(-128,243),R(49,1944),R(7,1944)))
    assert gap[3] == -2*c*s*R(49,34992)
    if c*s:
        assert direct[0] != 0
print('PASS')
