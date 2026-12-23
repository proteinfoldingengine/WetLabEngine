from fractions import Fraction
from dataclasses import replace
from operational_complex import construct_operational_complex
from sympy import eye,ones,zeros
for L in [5,7]:
    n=L*L
    A=zeros(n)
    for j in range(n):
        x,y=divmod(j,L)
        for a,b in ((1,0),(-1,0),(0,1),(0,-1)):
            A[j,((x+a)%L)*L+(y+b)%L]=1
    E=frozenset(frozenset((i,j)) for i in range(n) for j in range(i) if A[i,j])
    I=eye(n)
    U=ones(n)/n
    G=(4*I-A+U).inv()-U
    T=G+(I+A)*(I-U)/2048
    def get(B):
        W=tuple(tuple(Fraction(B[i,i]+B[j,j]-2*B[i,j]) for j in range(n)) for i in range(n))
        r=construct_operational_complex(tuple(range(n)),W,E)
        assert r.complex is not None,r.reason
        return r.complex
    a,b=get(G),get(T)
    assert a.work!=b.work and replace(a,work=b.work)==b
    print(L,len(a.cycles),len(a.metric_automorphisms),'all non-work fields identical')
