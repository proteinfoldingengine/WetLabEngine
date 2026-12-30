"""Run with Python 3 and SymPy. No sampling or external data."""
from itertools import product
from collections import Counter
import sympy as s

i, I, J = s.I, s.eye(4), s.eye(2)
X, Y, Z = s.Matrix([[0,1],[1,0]]), s.Matrix([[0,-i],[i,0]]), s.diag(1,-1)
leaf = [X,Y,Z]
hub = -(2*X+3*Y+6*Z)/7
H = s.Matrix([[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]])/2
assert H.H*H == I
def eq(a,b):
    return (a-b).expand() == s.zeros(4)
def value(r,A,B,u):
    return s.re((r*A*u.H*B*u).trace().expand())
def joint(r,A,B,u):
    C = u.H*B*u
    assert eq(A*C,C*A)
    return tuple((r*(I+a*A)*(I+b*C)).trace().expand()/4
                 for a,b in product((1,-1),repeat=2))
def compare(r,A,B,u,k):
    assert eq(u.H*u,I) and eq(u*r*u.H,r)
    assert value(r,A,B,u) == k
    assert joint(r,A,B,u) == tuple(s.Rational(1+a*b*k,4)
                                  for a,b in product((1,-1),repeat=2))
    for O in (A,B,A*B,A+B,i*(A-B),H):
        assert (r*u.H*O*u-r*O).trace().expand() == 0
    return k

for p,q in ((s.Rational(1,2),s.Rational(1,2)),(s.Rational(3,4),s.Rational(1,4))):
    family = [s.diag(p*w,-q*w) for w in leaf+[hub]]
    N = 2*(p**2+q**2)
    assert [(w*family[3]).trace().expand()/N for w in family[:3]] == [-s.Rational(k,7) for k in (2,3,6)]
    total = Counter()
    for m in range(3):
        a,b,c = leaf[m:]+leaf[:m]
        r = (I+s.diag(p*c,-q*c))/4
        S = [s.diag(w,-w) for w in (a,b,c)]
        A = S[0]
        B = (S[1]*S[2]-S[2]*S[1])/(2*i)
        assert B == s.diag(a,a)
        assert A*A == B*B == I and A*B == B*A == s.diag(J,-J)
        assert r.trace()==1 and min(r.eigenvals())>0
        assert [(r*O).trace().expand() for O in (A,B,A*B)] == [0,0,0]
        def block(u,v):
            return ((u+v)*J+(u-v)*c)/2
        for x,y,z,t in product((-1,1),repeat=4):
            U = s.diag(block(x,y),block(z,t))
            score = s.Rational(x*y-z*t,2)
            total[compare(r,A,B,U,score)] += 1
        assert compare(r,A,B,I,0)==0
        assert compare(r,A,B,s.diag(J,c),1)==1
        assert compare(r,A,B,s.diag(c,J),-1)==-1
        silent = s.diag(c,c)
        assert eq(silent.H*B*silent,-B) and value(r,A,B,silent)==0
        assert not eq(A*r*A,r)
        assert not eq(s.diag(J,c)*A*s.diag(J,c),A)
        assert eq(s.diag(J,c)*A*s.diag(J,c),B)
        for U,k in [(I,0),(s.diag(J,c),1),(s.diag(c,J),-1)]:
            compare(*(H*O*H.H for O in (r,A,B,U)),k)
        for phase in (1,-1,i,-i):
            U=s.diag(J,phase*J)
            assert all(eq(U*w*U.H,w) for w in family+[A,B])
            assert value(r,A,B,U)==0
        R=(J+i*c)/s.sqrt(2)
        for U,k in [(s.diag(J,R),s.Rational(1,2)),(s.diag(R,J),-s.Rational(1,2))]:
            assert eq(U*r*U.H,r) and value(r,A,B,U)==k
            assert not eq(A*U.H*B*U,U.H*B*U*A)
    assert total==Counter({-1:12,0:24,1:12})
    print(f'p={p}, q={q}: three cyclic roles x 16 sign unitaries, (-1,0,1) counts =', [total[k] for k in (-1,0,1)])
print('Rows ++,+-,-+,--: identity (1/4,1/4,1/4,1/4), positive endpoint (1/2,0,0,1/2), negative endpoint (0,1/2,1/2,0).')
print('Stationarity, fixed probes, rotated coordinates, active silence, family stabilizers, nonstationary rejection and noncommuting half scores passed.')
