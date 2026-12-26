from fractions import Fraction as F
from itertools import product
from math import sin, cos, acos, sqrt, pi
import cmath
import numpy as np

# Exact determinant ranges for overlap magnitudes
for abc, answer in [([F(1,3)]*3,3),([F(1,2)]*3,2),
                    ([F(1,5),F(1,3),F(1,2)],3),
                    ([F(3,5),F(4,5),F(1,2)],2),
                    ([F(9,10),F(9,10),F(1,10)],None)]:
    a,b,c=abc
    k=1-a*a-b*b-c*c
    w=2*a*b*c
    assert (None if k+w<0 else 3 if k>w else 2)==answer
print("five triple controls passed")

def audit(n):
    delta=1/(10000*4**n)
    B=[1+delta*4**i for i in range(n)]
    def data(j):
        x=(j-1)*delta/n
        f=lambda b:acos(cos(b)/sqrt(1-x*x))
        t=[f(b) for i,b in enumerate(B) if i!=j]
        steps=[(v-u)/2 for u,v in zip(t,t[1:])]+[(t[0]+t[-1])/2]
        q=.5+.05*j/n
        heights=[x]+[.001+.008*(j*n+k)/n**2 for k in range(n-3)]+[sqrt(1-q*q),0]
        return x,f,steps,heights,q
    sets=[]
    for j in range(n):
        x,f,s,h,q=data(j)
        vals=set()
        for signs in product((-1,1),repeat=n-2):
            y=acos(sqrt(1-x*x)*cos(np.dot(signs,s[:-1])+s[-1]))
            code=round((y-1)/delta)
            assert abs((y-1)/delta-code)<.01
            vals.add(code)
        assert all((4**i in vals)==(i!=j) for i in range(n))
        sets.append(vals)
    assert not set.intersection(*sets)
    def fit(index,cut):
        b=B[index]
        P=np.array([1.,0.,0.])
        R=np.array([cos(b),sin(b),0.])
        points=[P,R]
        for j in range(n):
            x,f,s,h,q=data(j)
            Z=np.array([x,-x*cos(b)/sin(b),sqrt(1-(x/sin(b))**2)])
            U=(P-x*Z)/sqrt(1-x*x)
            W=np.cross(Z,U)
            def vec(t,d):
                return d*Z+sqrt(1-d*d)*(cos(t)*U+sin(t)*W)
            def target(k):
                a,d=h[k:k+2]
                return a*d+sqrt((1-a*a)*(1-d*d))*cos(s[k])
            L=len(s)
            if index!=j:
                rank=index-int(index>j)
                angles=np.cumsum([0]+[v if k<rank or k==L-1 else -v for k,v in enumerate(s)])
            elif cut>=0:
                angles=[sum(s[:k]) if k<=cut else f(b)-sum(s[k:]) for k in range(L+1)]
            else:
                angles=-np.cumsum([0]+s)
            path=[vec(t,d) for t,d in zip(angles,h)]
            path[-1]=R
            if index==j and cut==-1:
                u=q*cos(s[-1])
                def candidate(z):
                    return u*R+sqrt(max(0,1-u*u-z*z))*np.cross(R,Z)+z*Z
                lo,hi=-sqrt(1-u*u),-.2
                def error(z):return candidate(z)@path[-3]-target(L-2)
                assert error(lo)<0<error(hi)
                for _ in range(60):
                    m=(lo+hi)/2
                    if error(m)<0:lo=m
                    else:hi=m
                path[-2]=candidate(hi)
            for k,v in enumerate(path):
                if not(index==j and cut==-1 and k==L-1):
                    assert abs(v@Z-h[k])<1e-12
                if k<L and not(index==j and k==cut):
                    assert abs(v@path[k+1]-target(k))<1e-12
            points.extend([Z]+path[1:-1])
        M=np.array(points)
        assert max(abs(np.sum(M*M,axis=1)-1))<1e-12
        assert all(np.linalg.norm(v-w)>delta/(2*n) for k,v in enumerate(M) for w in M[:k])
    for i in range(n):
        for cut in range(-1,n-1):fit(i,cut)
    # Complex lift of branch 1, A azimuth zero
    _,_,s,h,q=data(1)
    d=h[-3]
    c=sqrt((1+h[-2])/2)
    l=q/(2*c)
    p,r=c*sqrt((1+d)/2),l*sqrt((1-d)/2)
    rho=abs(p+r*cmath.exp(1j*s[-2]))
    end=cmath.phase(p+r*cmath.exp(1j*s[-2]))
    g=B[1]+sum(s[:-2])
    def w(t):return (rho*cmath.exp(1j*t)-p)/r
    def err(t):return abs(c+l*w(t)*cmath.exp(-1j*g))**2-(1+q*cos(s[-1]))
    lo,hi=-end,end
    assert err(lo)<0<err(hi)
    for _ in range(60):
        t=(lo+hi)/2
        if err(t)<0:lo=t
        else:hi=t
    assert abs(w(t))<1 and abs(err(t))<1e-12
    print(n,"branches",n*n,"deletion fits",sum(map(len,sets)),"codes, lift OK")
for n in range(3,10):audit(n)
