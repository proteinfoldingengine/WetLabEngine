from fractions import Fraction as F
from itertools import product
import sympy as s

def marg(M, axis):
    return s.Matrix(2,2,lambda i,j: sum(M[2*i+k,2*j+k] if axis==0 else M[2*k+i,2*k+j] for k in range(2)))

def density(p,q,c):
    M=s.diag(p*q,p*(1-q),(1-p)*q,(1-p)*(1-q))
    M[0,3]=M[3,0]=c
    return M

def valid_pair(A,B,p,q):
    return (A!=B and A.charpoly().all_coeffs()==B.charpoly().all_coeffs()
            and all(marg(M,0)==s.diag(p,1-p) and marg(M,1)==s.diag(q,1-q) for M in (A,B)))

def run():
    cases=0; controls=0; pure=0
    U=s.diag(1,1,-1,-1)
    for i,j in product(range(1,10),repeat=2):
        p,q=s.Rational(i,10),s.Rational(j,10)
        c=min(p*q,(1-p)*(1-q))/2
        A,B=density(p,q,c),density(p,q,-c)
        assert valid_pair(A,B,p,q)
        assert all(M.trace()==1 and M[0,0]*M[3,3]-c*c>0 for M in (A,B))
        assert all(x>0 for x in A.diagonal())
        assert U*A*U==B
        assert (A-B).eigenvals()=={-2*c:1,2*c:1,0:2}
        assert not valid_pair(A,A,p,q)
        assert not valid_pair(A,density(p,q,0),p,q)
        assert not valid_pair(A,density(1-p,q,-c),p,q) if p!=s.Rational(1,2) else True
        cases+=1
    for p,q in ((0,s.Rational(1,3)),(1,s.Rational(1,3)),(s.Rational(2,3),0),(s.Rational(2,3),1)):
        M=density(p,q,0)
        assert not valid_pair(M,M,p,q)
        assert min(p*q,(1-p)*(1-q))==0
        controls+=1
    for t in map(s.Rational,range(1,10)):
        a,b=(1-t*t)/(1+t*t),2*t/(1+t*t)
        u=s.Matrix([a,0,0,b]);v=s.Matrix([a,0,0,-b]);A=u*u.T;B=v*v.T
        assert A.trace()==B.trace()==1 and A*A==A and B*B==B
        assert marg(A,0)==marg(B,0)==marg(A,1)==marg(B,1)
        if a*b:
            assert (A-B).eigenvals()=={-2*abs(a*b):1,2*abs(a*b):1,0:2}
        else:
            assert A==B
        pure+=1
    print(f'grid={cases}; pure_endpoints={controls}; rational_pure_pairs={pure}; PASS')

if __name__=='__main__':
    run()
