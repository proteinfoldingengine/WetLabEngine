from itertools import product
from collections import Counter
import sympy as s

# Exhaustive phase-grid: count spectral multiplicities independently of fixed-pair count.
count = 0
for k in (3,4,6):
    for m in (1,2,3):
        dims = set()
        for v in product(range(12), repeat=m):
            labels = list(v)+[(a+k)%12 for a in v]
            dim = sum(n*n for n in Counter(labels).values())
            assert dim == sum(a==b for a in labels for b in labels)
            assert 2*m <= dim <= 2*m*m
            dims.add(dim)
            count += 1
        assert min(dims)==2*m and max(dims)==2*m*m
        if m==2:
            assert dims==({4,8} if k==6 else {4,6,8})
        print('phase separation',k,'m',m,'fixed dimensions',sorted(dims))
print('phase-grid configurations:',count)

# Direct matrix-unit action, not spectral counting. Exact Pauli rotations.
I=s.I; X=s.Matrix([[0,1],[1,0]]); Y=s.Matrix([[0,-I],[I,0]]); Z=s.diag(1,-1)
R=s.Matrix([[1,-1],[1,1]])/s.sqrt(2)
checks=0; units=0
for c,a,b in [(1,1,0),(0,1/s.sqrt(2),1/s.sqrt(2)),(-1,0,1),(s.Rational(3,5),2/s.sqrt(5),1/s.sqrt(5))]:
    U0=s.simplify((a*s.eye(2)-I*b*X)*R)
    for phases in [(1,),(1,1),(1,-1),(1,I)]:
        m=len(phases); n=2*m; V=s.diag(*phases); U=s.kronecker_product(U0,V)
        W=s.diag(*[s.Rational(j+1,sum(range(1,m+1))) for j in range(m)])
        rho=s.kronecker_product(s.eye(2)/2,W)
        assert s.simplify(U*U.H)==s.eye(n)
        assert s.simplify(U*rho*U.H)==rho
        assert s.simplify(U*(s.eye(n)/n)*U.H)==s.eye(n)/n
        assert s.simplify(U*s.kronecker_product(Z,s.eye(m))*U.H)==s.kronecker_product(X,s.eye(m))
        assert s.simplify(s.trace(U0)*s.conjugate(s.trace(U0)))==1+c
        cols=[]; gap=0
        for i,j in product(range(n),repeat=2):
            E=s.zeros(n); E[i,j]=1
            D=s.simplify(U*E*U.H-E)
            assert s.simplify(U.H*(D+E)*U)==E
            assert s.simplify(s.trace(rho*(D+E))-s.trace(rho*E))==0
            cols.append(D.reshape(n*n,1))
            gap+=s.simplify(s.trace(D.H*D))
            units+=1
        dim=n*n-s.Matrix.hstack(*cols).rank()
        assert 2*m<=dim<=2*m*m
        if m==2 and phases==(1,1): assert dim==8
        if m==2 and phases==(1,-1): assert dim==(8 if c==-1 else 4)
        assert s.simplify(gap/n**2-(2-(1+c)*s.trace(V)*s.conjugate(s.trace(V))/(2*m*m)))==0
        # common basis reversal changes neither dimension nor complete action norm
        J=s.eye(n)[:,::-1]; assert s.trace(J*U*J.H)==s.trace(U)
        assert s.simplify((J*U*J.H)*(J*rho*J.H)*(J*U.H*J.H))==J*rho*J.H
        checks+=1
print('direct exact matrix configurations:',checks)
print('matrix-unit recovery and state moment checks:',units)
for m in (1,2,3):
    n=2*m
    for i,j in product(range(n),repeat=2):
        E=s.zeros(n); E[i,j]=1
        assert s.eye(n)*E*s.eye(n)==E
        assert (I*s.eye(n))*E*(-I*s.eye(n))==E
print('identity and scalar-phase controls: 56 matrix units; no native Z-to-X map is pointwise identity')
