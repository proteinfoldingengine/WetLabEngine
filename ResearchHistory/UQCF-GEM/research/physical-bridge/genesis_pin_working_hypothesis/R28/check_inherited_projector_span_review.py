"""Coordinator corroboration ref250. Fixed literal source rule only; no new draws."""
from fractions import Fraction
from itertools import combinations
from math import lcm
import hashlib, struct
import numpy as np
import sympy as sp
from sympy.polys.matrices import DomainMatrix

coords=list(combinations(range(3),2))
indices=list(combinations(range(9),2))
def ints(q):
    f=[Fraction(float(z)) for a in q for z in (a.real,a.imag)]
    d=lcm(*(z.denominator for z in f))
    return [(int(f[2*i]*d),int(f[2*i+1]*d)) for i in range(3)]
def data(q):
    n=sum(a*a+b*b for a,b in q)
    y=[6*(a*a+b*b)-n for a,b in q]
    for i,j in coords:
        a,b=q[i];c,d=q[j];y.extend([6*(a*c+b*d),6*(b*c-a*d)])
    return [v*v for v in y]+[2*y[i]*y[j] for i,j in indices]
trace=[2]*3+[1]*6+[0]*36
fixed=[ints(np.array(q,dtype=complex)) for q in ((1,1,0),(1,0,1),(0,1,0),(0,0,1),(1,0,0),(0,1,1))]
rng=np.random.default_rng(355358)
hashes=['91c9bfc6368f4572ada0d9692afb8698db2ec7a2b08e4d5c26670384473b60f6','a8a84c8bfe01f8c33a1de551940a0ba741e4572c2fe6b973c28a325d195f9d21','660922e67debeb1db0e8d42ca8185b5dcc2b669d156906fd64ef15096e1179cf']
for name,expected in zip(('original_raw','altered_raw','transported'),hashes):
    rays=fixed.copy();raw=[]
    for _ in range(16):
        q=rng.normal(size=3)+1j*rng.normal(size=3)
        raw.extend((z.real,z.imag) for z in q)
        for v in (q,q*np.array([0,1,1]),q*np.array([1,0,1])):
            rays.append(ints(v))
    assert hashlib.sha256(b''.join(struct.pack('>dd',*z) for z in raw)).hexdigest()==expected
    A=sp.Matrix([data(q) for q in rays])
    # Prime-free exact nullspace by domain matrix fraction-free elimination.
    N=DomainMatrix.from_Matrix(A).nullspace().to_Matrix()
    assert N.shape==(11,45) and A*N.T==sp.zeros(54,11)
    nonzero=sum(v!=0 for v in N*sp.Matrix(trace))
    assert nonzero>0
    assert DomainMatrix.from_Matrix(A.col_join(sp.Matrix([trace]))).nullspace().shape==(10,45)
    print(name, 'QQ nullity',N.rows,'trace-augmented nullity 10; nonzero trace basis rows',nonzero)
L=sp.Matrix([[sp.Rational(1,2),-sp.Rational(1,3)],[0,sp.Rational(2,3)]])
assert L.det()==sp.Rational(1,3)
emin=(29-sp.sqrt(265))/72
assert sp.simplify((L.T*L-emin*sp.eye(2)).det())==0
assert emin>0
print('L0 block det 1/3, e_min=(29-sqrt(265))/72')
print('Rank-nine interior cannot factor into four complex coordinates: Re(ZZ*) = AA^T+BB^T rank <=8.')
