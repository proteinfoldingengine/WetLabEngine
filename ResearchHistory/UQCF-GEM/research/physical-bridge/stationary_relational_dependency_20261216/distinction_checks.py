"""DISTINCTIONS.md. Exact rational tests and independent quantum controls."""
from itertools import combinations
import sympy as s
import numpy as np
from capacity_checks import kernel, near, need


def vertices(P, order):
    lifted = P.col_join(s.ones(1, 5))
    minors = [lifted[:, list(i)].det() for i in combinations(order, 3)]
    need(min(minors)>0, 'strict convex order')
    return min(minors)


def exact():
    p = s.Matrix([8,9,10,11,12])/50
    D = s.diag(*p)
    X = s.Matrix([[6,2,-5,-5,2],[0,6,4,-4,-6]])
    Y = s.Matrix([[14,-11,4,4,-11],[0,8,-12,12,-8]])
    ones = s.ones(1,5)
    U, V = X-X*p*ones, Y*D.inv()/5
    need(U*p==V*p==s.zeros(2,1) and U*D*V.T==s.zeros(2), 'orthogonal')
    print('Minimum oriented minors:',vertices(U,range(5)),vertices(V,[0,3,1,4,2]))
    a = s.Matrix([28,24,20,16,12])/100
    c = s.Matrix([45,33,22])/100
    def extend(Q):
        return Q.col_join(-s.ones(1,Q.rows)*Q)

    t = s.Symbol('t')
    T = a*ones+extend(U.col_join(t*V))/1000
    S = c*ones+extend(V)/1000
    det = s.factor(T.det())
    print('det T(t) =',det)
    need(det.subs(t,1)!=0 and s.expand(det-det.subs(t,1)*t*t)==0,'rank jump')
    need(T*p==a and S*p==c and S.rank()==3,'fixed marginals')
    need(s.ones(1,5)*T==s.ones(1,3)*S==ones,'normalization')
    cross = s.simplify(T*D*S.T-a*c.T)
    need(cross.subs(t,0)==s.zeros(5,3) and cross==t*cross.subs(t,1),'cross')
    need(cross.subs(t,1).rank()==2,'both modes')
    u = s.Matrix([14,0,4,4,0])/22
    v = s.Matrix([0,11,0,0,11])/22
    need(u.dot(v)==0 and T.subs(t,0)*(u-v)==s.zeros(5,1),'mixture')
    for h in [0,s.Rational(1,10**8),1]:
        F = T.subs(t,h)
        need(min(F)>0 and min(S)>0,'strictly positive')
        need(F.rank()==(3 if h==0 else 5),'rank')
        need(len({tuple(F[:,i]) for i in range(5)})==5,'A distinct')
        need(len({tuple(S[:,i]) for i in range(5)})==5,'C distinct')
        need(all(F[i,j]>F[i+1,j] for i in range(4) for j in range(5)),'simple A')
        need(all(S[i,j]>S[i+1,j] for i in range(2) for j in range(5)),'simple C')
        print('t =',h,'rank =',F.rank(),'k =',5-F.rank(),
              'AC deviation, entrywise L1 =',sum(abs(z) for z in cross.subs(t,h)))
    print('Convex vertices, disjoint mixtures, independence and fixed marginals: PASS')


def quantum():
    rng = np.random.default_rng(2026121716)
    count = 0
    for d in (2,3,4):
        F = np.kron(np.diag([.4,.1,.1,.4]),np.eye(d)/d)
        b = 2*d
        W = np.kron(np.eye(2),np.linalg.qr(rng.normal(size=(b,b))+1j*rng.normal(size=(b,b)))[0])
        free, R = kernel(W@F@W.conj().T,2,b)
        need(len(free)==2*(d*d-1),'free directions')
        for _ in range(24):
            X = np.einsum('i,ijk->jk',rng.normal(size=len(free)),free)
            vals,U = np.linalg.eigh(X)
            P,Q = [(U*np.maximum(sign*vals,0))@U.conj().T for sign in [1,-1]]
            near(P.trace(),Q.trace(),'same mass')
            P,Q = P/P.trace(),Q/Q.trace()
            near(P@Q,0,'orthogonal')
            out = []
            for M in (P,Q):
                H = R(M).reshape(2,b,2,b)
                near(H.trace(axis1=0,axis2=2),M,'fixed B')
                out.append(H.trace(axis1=1,axis2=3))
            near(out[0],out[1],'same A')
            count+=1
    print(count,'orthogonal fixed-state pairs with identical A images: PASS')


if __name__=='__main__':
    exact()
    quantum()
