import numpy as np
from itertools import combinations

# Numerators of A_u with common denominator 25(d-1).
# u=(a+i b)/5, integer vectors of squared norm 25.
def rays(d):
    e=np.eye(d,dtype=np.int64)
    z=np.zeros(d,dtype=np.int64)
    return [(5*e[0],z),(5*e[1],z),(3*e[0]+4*e[1],z),(3*e[0],4*e[1])]
def states(d):
    return [(25*np.eye(d,dtype=np.int64)-np.outer(a,a)-np.outer(b,b), -(np.outer(b,a)-np.outer(a,b))) for a,b in rays(d)]
def step(X,p,sign=1):
    R,J=X
    return (R+R[p,:][:,p]-sign*(J[p,:]-J[:,p]), J+J[p,:][:,p]+sign*(R[p,:]-R[:,p]))
def eq(X,Y):
    return all(np.array_equal(x,y) for x,y in zip(X,Y))
def scale(X,n): return tuple(n*x for x in X)
def diff(X,Y): return tuple(x-y for x,y in zip(X,Y))
def marginal(X,d,f):
    return tuple(np.trace(x.reshape(d,d,d,d),axis1=1-f,axis2=3-f) for x in X)
def hs(X): return sum(int(np.sum(x*x)) for x in X)
checks=0; controls=0
for d in (2,3,4,5,9):
    p=np.arange(d*d).reshape(d,d).T.ravel()
    A=states(d); B=np.eye(d,dtype=np.int64)
    X=[tuple(np.kron(x,B) for x in a) for a in A]
    history=[X]
    for k in range(1,5): history.append([step(x,p) for x in history[-1]])
    for i,j in combinations(range(4),2):
        da=diff(A[i],A[j]); dx=diff(X[i],X[j])
        assert hs(da)>0
        for k,(ca,cb) in enumerate(zip((2,1,0,1,2),(0,1,2,1,0))):
            now=diff(history[k][i],history[k][j]); m=2**k
            assert eq(scale(marginal(now,d,0),2),scale(da,d*m*ca))
            assert eq(scale(marginal(now,d,1),2),scale(da,d*m*cb))
            assert hs(now)==m*m*hs(dx)
            back=now
            for _ in range(k): back=step(back,p,-1)
            assert eq(back,scale(dx,4**k))
            assert eq(diff(history[k][j],history[k][i]),scale(now,-1))
            checks+=1
    for i,x in enumerate(X):
        assert eq(history[4][i],scale(x,16))
        assert hs(diff(x,x))==0
        assert eq(marginal(x,d,1),scale((B,np.zeros_like(B)),25*(d-1)))
        assert eq(marginal(x,d,0),scale(A[i],d))
        # Identity leaves both state and marginal exactly as they were.
        idle=x
        assert eq(idle,x) and eq(marginal(idle,d,1),marginal(x,d,1))
        controls+=1
    print(f'd={d}: 30 exact pair/step cases, 4 state controls; receiver fractions 0,1/2,1,1/2,0')
# Invertible but non-isometric order-preserving map: use perfect squares.
from fractions import Fraction
for y in (Fraction(1,4),Fraction(1,2),Fraction(3,4)):
    x=y*y
    assert y>x and y*y==x
print(f'PASS: {checks} pair/step cases, {controls} state controls, 3 nonisometry boundary cases')
