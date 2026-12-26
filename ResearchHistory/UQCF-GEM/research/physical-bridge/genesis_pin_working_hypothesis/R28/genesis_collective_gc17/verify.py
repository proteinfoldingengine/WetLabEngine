"""GC17. Run without -O. Deterministic replay, no phase sampling."""
from fractions import Fraction as F
from itertools import product, combinations
from math import asin, acos, sin, cos, sqrt
import cmath
import numpy as np
import mpmath as mp
mp.mp.dps = 55
assert __debug__
for abc, want in [([F(1,3)]*3,3), ([F(1,2)]*3,2),
                  ([F(1,5),F(1,3),F(1,2)],3),
                  ([F(3,5),F(4,5),F(1,2)],2),
                  ([F(9,10),F(9,10),F(1,10)],None)]:
    a,b,c = abc
    k,w = 1-a*a-b*b-c*c, 2*a*b*c
    assert (None if k+w<0 else 3 if k>w else 2)==want
    print(tuple(map(str,abc)), str(k-w), str(k+w), want)
# Conservative rational bounds on curvature numerator and denominator.
assert F(13,100000)*(1+F(53,100)**2-F(55,100)*F(212,100))>F(1,100000)
assert (F(14,100000)*F(131,100)+F(55,100)*(F(11,1000)**2+F(14,1000)**2)) < F(2,1000)*F(55,100)
assert 1-F(55,100)**2-F(25,1000)**2>F(69,100)
assert F(69,100)**3>F(55,100)**2

def audit(n):
    h = mp.mpf(1)/(100*n*n)
    B = [1+i*h for i in range(n)]
    def data(j,ctrl=False):
        x=(10+mp.mpf(j)/n)/1000
        y=(13+mp.mpf(j)/n)/1000*(1 if j else -1)
        scale=mp.sqrt((1-x*x)*(1-y*y))
        f=lambda b: mp.acos((mp.cos(b)-x*y)/scale)
        inv=lambda t: mp.acos(x*y+scale*mp.cos(t))
        omit=0 if ctrl and j==1 else j
        idx=[i for i in range(n) if i!=omit]
        t=[f(B[i]) for i in idx]
        gaps=[(v-u)/2 for u,v in zip(t,t[1:])]
        order=list(range(n-2))
        if j==1 and not ctrl: order=order[1:]+[0]
        steps=[gaps[k] for k in order]+[(t[0]+t[-1])/2]
        angles=[.04+.04*(j*n+k)/n**2 for k in range(n-3)]+[1+.04*j/n]
        H=[float(x)]+[sin(asin(float(x))+a) for a in angles]+[float(y)]
        return f,inv,idx,order,steps,H
    count=0
    outputs=[]
    for j in range(n):
        f,inv,idx,order,s,H=data(j)
        vals=[]
        for signs in product([-1,1],repeat=n-2):
            count+=1
            theta=inv(s[-1]+sum(v*z for v,z in zip(s,signs)))
            chosen={order[k] for k,z in enumerate(signs) if z==1}
            i=idx[0]+sum(idx[k+1]-idx[k] for k in chosen)
            delta=(theta-B[i])*(1 if j else -1)
            assert abs(delta)<h/4
            if chosen==set(range(len(chosen))):
                assert abs(delta)<mp.mpf('1e-45') and i!=j
            else: assert delta>=mp.mpf('0.000005')*h*h
            vals.append(theta)
        outputs.append(vals)
        assert all((min(abs(z-b) for z in vals)<mp.mpf('1e-45'))==(i!=j)
                   for i,b in enumerate(B))
    gap=min(max(min(abs(u-v) for v in vs) for vs in outputs) for u in outputs[0])
    assert gap>=mp.mpf('0.000005')*h*h
    # Float coordinates. Check all retained comparisons in a single frame.
    def fit(index,cut,ctrl=False):
        b=float(B[index])
        P=np.array([1.,0.,0.])
        R=np.array([cos(b),sin(b),0.])
        points=[P,R]
        for j in range(n):
            f,inv,idx,order,s,H=data(j,ctrl)
            s=list(map(float,s))
            x,y=H[0],H[-1]
            a=(y-x*cos(b))/sin(b)
            Z=np.array([x,a,sqrt(1-x*x-a*a)])
            U=(P-x*Z)/sqrt(1-x*x)
            W=np.cross(Z,U)
            def vec(t,d):
                return d*Z+sqrt(1-d*d)*(cos(t)*U+sin(t)*W)
            def target(k):
                d,e=H[k:k+2]
                return d*e+sqrt((1-d*d)*(1-e*e))*cos(s[k])
            L=len(s)
            broken=(j==index and not ctrl)
            if not broken:
                rank=idx.index(index)
                angles=np.cumsum([0]+[s[k]*(1 if r<rank else -1)
                                      for k,r in enumerate(order)]+[s[-1]])
            elif cut>=0:
                angles=[sum(s[:k]) if k<=cut else float(f(B[index]))-sum(s[k:])
                        for k in range(L+1)]
            else: angles=-np.cumsum([0]+s)
            path=[vec(t,d) for t,d in zip(angles,H)]
            path[-1]=R
            if broken and cut==-1:
                u=target(L-1)
                N=(Z-y*R)/sqrt(1-y*y)
                W2=np.cross(R,Z)/sqrt(1-y*y)
                def candidate(v):
                    return u*R+sqrt(max(0,1-u*u-v*v))*W2+v*N
                def err(v):return candidate(v)@path[-3]-target(L-2)
                lo,hi=-sqrt(1-u*u),-.2
                assert err(lo)<0<err(hi)
                for _ in range(62):
                    v=(lo+hi)/2
                    if err(v)<0:lo=v
                    else:hi=v
                path[-2]=candidate(hi)
            for k,v in enumerate(path):
                if not(broken and cut==-1 and k==L-1):
                    assert abs(v@Z-H[k])<1e-12
                if k<L and not(broken and cut==k):
                    assert abs(v@path[k+1]-target(k))<1e-12
            points.extend([Z]+path[1:-1])
        assert len(points)==2+n*(n-1)
        assert max(abs(v@v-1) for v in points)<1e-12
        assert min(np.linalg.norm(v-w) for v,w in combinations(points,2))>1e-8
    for i in range(n):
        for cut in range(-1,n-1):fit(i,cut)
    fit(1,None,True)
    # Complex lift of V. Nonzero R height retained.
    f,_,idx,order,s,H=data(1)
    g=f(B[1])+sum(s[:-2])
    M,b=s[-1],s[-2]
    assert abs(g+b-M-(f(B[1])-f(B[0])))<mp.mpf('1e-45')
    assert abs(M-g+b-(f(B[2])-f(B[1])))<mp.mpf('1e-45')
    g,M,b=map(float,(g,M,b))
    d,z,y=H[-3:]
    a,r=sqrt((1+d)/2),sqrt((1-d)/2)
    c,l=sqrt((1+z)/2),sqrt((1-z)/2)
    C,L=sqrt((1+y)/2),sqrt((1-y)/2)
    p,t=a*c,r*l
    endpoint=p+t*cmath.exp(1j*b)
    rho=abs(endpoint)
    def w(u):return (rho*cmath.exp(1j*u)-p)/t
    def error(u):return abs(C*c+L*l*w(u)*cmath.exp(-1j*g))**2-abs(C*c+L*l*cmath.exp(1j*M))**2
    hi=cmath.phase(endpoint)
    lo=-hi
    assert error(lo)<0<error(hi)
    for _ in range(62):
        u=(lo+hi)/2
        if error(u)<0:lo=u
        else:hi=u
    assert abs(w(u))<1 and abs(error(u))<1e-12
    V=np.array([c,l*w(u),l*sqrt(1-abs(w(u))**2)])
    assert abs(np.vdot(V,V)-1)<1e-12 and abs(abs(a*V[0]+r*V[1])-rho)<1e-12
    print(n,count,n*n,"lift and control OK", "gap/h^2 > 0.000005")
print("n oriented_signs deletion_fits checks")
for n in range(3,11):audit(n)
