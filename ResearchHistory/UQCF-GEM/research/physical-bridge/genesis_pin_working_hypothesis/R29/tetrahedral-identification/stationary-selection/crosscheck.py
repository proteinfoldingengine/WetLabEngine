"""Separate numerical verification using the original qutrit source. Python 3.11+, NumPy."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product, permutations
from pathlib import Path
from types import ModuleType
import sys
import numpy as np

raw=Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest()=='176feab6e5b6865043636de7802848b7159ace42aee866bbc063c3ff19aaf1fe'
src=ModuleType("pinned")
exec(compile(raw,"history_algebra.py","exec"),src.__dict__)
P=src.tetrahedral_projectors()
I=np.eye(3)
N=[I-p for p in P]
k=src.tetrahedral_weight()
L=range(4)
words=[w for n in range(5) for w in product(L,repeat=n)]
tol=2e-12

def near(a,b):
    assert np.max(np.abs(np.asarray(a)-b))<tol

def operations(law):
    if law==0:
        return [lambda X,p=p:k*p@X@p for p in P]
    # Two invertible real factors give the simpler law.
    if law==1:
        return [lambda X,n=n:sum(H@X@H for H in ((I+np.sqrt(3)*n)/4,(I-np.sqrt(3)*n)/4)) for n in N]
    # Direct anticommutator expansion. No intersections or rational Gram matrices here.
    return [lambda X,n=n:k*((X/3+n@X@n)/2+(n@X+X@n)/4+
                             sum(m@X@m for m in N)/8) for n in N]

def rational(x,n,mode):
    # Mode 0,1 use matrices with denominator dividing 24; mode 2 divides 576.
    scale=3*(24 if mode<2 else 576)**n
    y=Q(round(x.real*scale),scale)
    near(x,float(y))
    return y

laws=[]
for mode in L[:3]:
    ops=operations(mode)
    out={}
    for w in words:
        if mode==0:
            val=src.branch_probability(I/3,P,w,k)
        else:
            X=I/3
            for a in w:
                X=ops[a](X)
            assert np.linalg.eigvalsh(X)[0]>0
            val=np.trace(X)
        out[w]=rational(val,len(w),mode)
    laws.append(out)
serial=''.join(''.join(map(str,w))+'|'+ '|'.join(str(p[w]) for p in laws)+'\n' for w in words)
digest=sha256(serial.encode()).hexdigest()
print('pinned source and independent three-law digest',digest)
assert digest=='65fe77ca2681c6a67b1779b6d6107be0f51da5dee59c16b65c59f3a483dddc91'
for X in np.eye(9).reshape((9,3,3)):
    for mode in [1,2]:
        near(sum(f(X) for f in operations(mode)),sum(f(X) for f in operations(0)))
print('all 9 operator units and 340 nonempty positive conditional states per rival checked')

# Exploratory control without requiring [F_i,N_i]=0. Use eigendecomposition to get
# Kraus operators, then propagate actual states for pair lags and triple counts.
def M(v):
    a,b,c=v
    return np.array([[0,c,np.conj(b)],[np.conj(c),0,a],[b,np.conj(a),0]])

def U(d):
    a,b,c=d
    return np.array([a-b+np.sqrt(3)*c,b-a+np.sqrt(3)*c,0])/np.sqrt(8)

signs=-np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
Z=np.array([[0.,0.,1.],[0.,0.,-1.],[-1.,1.,0.]])
K=np.stack([2*I,*map(M,I)])/np.sqrt(6)
w=[2*np.cross(s,U(.3*s*(Z@s)))/3 for s in signs]
wbar=np.mean(w,axis=0)

def block(i,e):
    s=signs[i]
    a,b,c=s
    t=(I+e*Z/2)@np.linalg.solve(I-e*Z/2,s)
    z=.3*Z@s
    D=e*s*z-e*e*c*np.array([1,1,-2])/12
    h=-s/4+e*z/2+e*e*np.array([a/2-b/6,b/2-a/6,c/4])
    v=3*t/16-h/4+1j*e*(w[i]-s*(s@wbar))/2
    C=(.25+e*e*c/12)*I+np.diag(D)+M(h+1j*U(D))
    B=np.array([[.25-e*e*c/24,*v.conj()],*[ [vi,*r] for vi,r in zip(v,C)]])
    return B

def test(e):
    blocks=[block(i,e) for i in L]
    near(sum(blocks),np.eye(4))
    ops=[]
    for B in blocks:
        near(B,B.conj().T)
        lam,vec=np.linalg.eigh(B)
        assert min(lam)>0
        A=np.einsum('ij,iab,j->jab',vec,K,np.sqrt(lam))
        ops.append(lambda X,A=A:np.sum(A@X@A.conj().transpose(0,2,1),axis=0))
    for X in np.eye(9).reshape(9,3,3):
        near(sum(f(X) for f in ops),sum(f(X) for f in operations(0)))
    first=[f(I) for f in ops]
    assert min(np.linalg.eigvalsh(first).ravel())>0
    assert max(np.linalg.norm(F@n-n@F) for F,n in zip(first,N))>1e-7
    for i,X in enumerate(first):
        Y=X/3
        for lag in range(1,9):
            for j,f in enumerate(ops):
                near(np.trace(f(Y)),1/16+(5/6)**(lag-1)*(3 if i==j else -1)/96)
            Y=sum(f(Y) for f in ops)
    q=sum(np.trace(ops[c](ops[b](first[a]/3))).real for a,b,c in product(L,repeat=3) if len({a,b,c})==2)
    assert (91+4*np.sqrt(37))/192<q<131/192
    print('unaligned e=%.5f min_B=%.10f q=%.12f all pairs through lag 8 passed' %
          (e,np.linalg.eigvalsh(blocks).min(),q))
for e in (.045,.01,.001,-.01):
    test(e)

# Optional test design for the exactly aligned, exactly calibrated class only.
from decimal import Decimal,localcontext
from math import comb
with localcontext() as ctx:
    ctx.prec=70
    top=Decimal(131)/192
    edge=(91+4*Decimal(37).sqrt())/192
    for n,cut in [(512,329),(768,494)]:
        def cdf(p):
            s=[Decimal(0)]
            for j in range(n+1):
                s.append(s[-1]+Decimal(comb(n,j))*p**j*(1-p)**(n-j))
            return s
        plane,opp=cdf(top),cdf(edge)
        assert cut==min(range(n+2),key=lambda j:max(plane[j],1-opp[j]))
        assert max(plane[cut],1-opp[cut])<(Decimal('.03') if n==512 else Decimal('.01'))
        print('aligned ideal laws',n,'threshold',cut,'plane %.8f worst rival %.8f'%(plane[cut],1-opp[cut]))
