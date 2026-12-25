import sympy as s
from itertools import product
I=s.I

def purity(a):
    return s.simplify(s.trace(a*a))

def exchange(a,b):
    # Direct trace of whole-register swap times a tensor b.
    return s.simplify(sum(a[i,j]*b[j,i] for i,j in product(range(a.rows),repeat=2)))

n=0; direct=0
for d in (2,3,4,9):
    e=s.eye(d); u=e[:,0]; w=e[:,1]; A=(e-u*u.H)/(d-1)
    N=d*d
    perm=[(j%d)*d+j//d for j in range(N)]
    for v in (u,w,(3*u+4*w)/5,(u+I*w)/s.sqrt(2)):
        B=(e-v*v.H)/(d-1)
        X=s.kronecker_product(A,B).as_immutable()
        Z=X.extract(perm,perm)
        Y=(X+Z+I*(X.extract(perm,range(N))-X.extract(range(N),perm)))/2
        p=s.Rational(1,d-1); c=s.simplify(s.trace(A*B))
        # Sparse support keeps purity exact even at N=81.
        assert s.trace(X)==s.trace(Y)==1 and Y==Y.H
        px=purity(X); py=purity(Y); xy=s.simplify(s.trace(X*Y))
        assert px==py==p*p
        assert xy==(p*p+c*c)/2
        assert (px-xy)/2==(p*p-c*c)/4
        assert (px-xy>0)==(v!=u)
        if d in (2,3):
            for a,b,expected in ((X,X,px),(X,Y,xy),(Y,Y,py)):
                f=exchange(a,b)
                assert f==expected
                assert (1+f)/2+(1-f)/2==1
                direct+=1
        n+=1
        print(f'd={d} r={s.simplify(abs((u.H*v)[0])**2)} D={(px-xy)/2}')
print(f'{n} fixtures; {direct} direct whole-register exchange checks; PASS')
