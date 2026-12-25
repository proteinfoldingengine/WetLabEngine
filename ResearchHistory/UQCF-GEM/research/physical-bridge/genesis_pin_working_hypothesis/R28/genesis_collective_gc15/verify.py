"""GC15 finite replay. Python 3, assertions required."""
from itertools import product,accumulate
from math import acos,cos,sin,sqrt
assert __debug__
for r in range(1,9):
    m=2**r
    w=[1<<i for i in range(r)]+[m+1]
    walks={}
    for signs in product([-1,1],repeat=r+1):
        p=list(accumulate((s*v for s,v in zip(signs,w)),initial=0))
        assert p[-1]%2==0 and len(set(p))==len(p)
        walks[p[-1]//2]=p
    assert set(walks)==set(range(-m,m+1))-{0}
    assert not set.intersection(*[{j+k for k in walks} for j in range(m+1)])
    h=1/(10*m)
    a,b=(m-1)*h/2,(m+1)*h/2
    for j in range(m+1):
        R=20*m+2*j
        for i in range(m+1):
            if i!=j: assert walks[j-i][-1]+20*m+2*i==R
        for k in range(len(w)+1):
            steps=w+[R]
            L=list(accumulate(steps[:k],initial=0))
            U=list(accumulate(steps[k+1:][::-1],lambda x,y:x-y,initial=R))[::-1]
            p=L+U
            assert all(p[i+1]-p[i]==v for i,v in enumerate(steps) if i!=k)
            if j==0: assert len(set(p[:-2]+[R]))==len(p)-1
        q=.5+.1*j/(m+1)
        d=j*r/(100*(m*r+1))
        B=1+j*h
        g=B+a
        target=d*sqrt(1-q*q)+sqrt(1-d*d)*q*cos(b)
        u=q*cos(B)
        lo,hi=-sqrt(1-u*u),0
        def dot(z):
            return d*z+sqrt(1-d*d)*(u*cos(g)+sqrt(max(0,1-u*u-z*z))*sin(g))
        assert dot(lo)<target<.61<.8<dot(hi)
        for _ in range(55):
            t=(lo+hi)/2
            if dot(t)<target: lo=t
            else: hi=t
        assert -1<t<0 and abs(dot(t)-target)<1e-12
        # The unperturbed target is bracketed for the complex lift on branch 0.
        if j==0: assert cos(g+b)<cos(B)<cos(g-b)
        assert 0<B-m*h and B+m*h<3
    print(m+1,'branches and southern solutions,',(m+1)*(r+2),'cuts')
