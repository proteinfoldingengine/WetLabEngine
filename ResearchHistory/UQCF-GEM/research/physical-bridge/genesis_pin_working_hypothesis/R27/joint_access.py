"""Scaled TQ click probability and pre-relay Bell probability."""
import quartet_access as q
from quartet_access import (P,add,sub,mul,neg,times,root,cm,scale,conj,
                            ratio,rows,W,pairs)
def records(i,s):
    R=rows(i,s)
    w=W[i]
    b=[ratio(v,72) for v in (64,3,5)]
    A=P(0)
    for x,y in zip(w,b):
        A=add(A,mul(x,y))
    clicks,bells=[],[]
    for h in range(4):
        # 72 d0 directly from the scalar Kraus weights
        D=add(w[0],times(2,mul(b[0],sub(A,w[0]))))
        C=sub(sub(P(72),D),mul(A,ratio(1,9)))
        cc,dd=[],[]
        for l,r in pairs:
            y=times(2,root(mul(mul(b[l],b[r]),mul(w[l],w[r]))))
            z=scale(y,cm(R[l][h],conj(R[r][h])))
            f=sub(times(2,b[0]),P(int(l==0)))
            dd.append(scale(f,z))
            cc.append(scale(neg(add(f,ratio(1,9))),z))
        clicks.append((C,cc))
        bells.append((D,dd))
    return clicks+bells
data={case:records(*case) for case in q.forms}

from fractions import Fraction as F
import numpy as np
from quartet_access import B,square,inv
def analytic():
    # Reduced score operator and branch Bell effects on the coefficient space
    import sympy as s
    p=s.Matrix([8,s.sqrt(3),s.sqrt(5)])/s.sqrt(72)
    r=s.Matrix([0,s.sqrt(5),-s.sqrt(3)])/s.sqrt(8)
    I=s.eye(3)
    A=p*p.T
    Q=I-A
    S=s.diag(1,0,0)
    C=Q*(I-S)*Q
    D=A*S*A+Q*S*Q
    assert 64*I-63*C-72*D==r*r.T
    assert 9*C*C-8*C==r*r.T
    assert C.eigenvals()=={0:1,1:1,s.Rational(8,9):1}
    for op,h in zip([A,S*Q,(I-S)*Q],[s.Rational(8,9),1,0]):
        assert op.T*S*op==h*op.T*op
    k=F(847,1048)
    assert 2*k<F(5,3)
    a=((8*k-10)**2-4*k*k)/(60*k*k)
    assert 0<a<1
    for re in [0,F(384,4105)]:
        test=(1-1/k)**2/a+(1-re)/(2*k*k*(1-a))
        assert test>1
        print("Ellipse test",test)

# Profile 0 vs j, positive signs. Coordinates 0..3 click, 4..7 Bell.
examples=[
(2,[0,1,4,5],[180563247852,732548375389,-160564372112,-789577686684]),
(1,[0,2,4,6],[355641633525,-292184625094,-283033806027,197745713967]),
(1,[0,3,4,7],[734939023271,-2729491127933,5273382408913,605629957528]),
(2,[0,1,2,3],[-248148767887,-1581102578224,22823491152,-1985622477227]),
(2,[4,5,6,7],[1778004379839,-663695686573,24206691070750,631869515711])]
def phases(t):
    r=inv(add(P(1),square(t)))
    return scale(r,(sub(P(1),square(t)),times(2,t))),times(2,r)
def output(i,x,y,indices):
    a,da=phases(x)
    b,db=phases(y)
    for h in indices:
        c,(u,v,w)=data[i,1][h]
        l,m,n=cm(u,conj(a)),cm(v,conj(b)),cm(w,cm(a,conj(b)))
        yield add(add(c,l[0]),add(m[0],n[0])),mul(da,sub(l[1],n[1])),mul(db,add(m[1],n[1]))
def system(j,indices,seed,r):
    a,b,c,d=[(v*B//10**12-r,v*B//10**12+r) for v in seed]
    F,J=[],[]
    for (s,x,y),(t,z,w) in zip(output(0,a,b,indices),output(j,c,d,indices)):
        F.append(sub(s,t))
        J.append([x,y,neg(z),neg(w)])
    return F,J
def size(v):
    return max(abs(v[0]),abs(v[1]))
analytic()
for j,indices,seed in examples:
    F,J=system(j,indices,seed,0)
    r=B//10**7
    _,H=system(j,indices,seed,r)
    D=np.linalg.inv([[(a+b)/(2*B) for a,b in row] for row in J])
    for i,row in enumerate(D):
        coeff=[int(x*B) for x in row]
        def dot(v):
            z=P(0)
            for a,b in zip(coeff,v):
                z=add(z,mul((a,a),b))
            return z
        bound=sum(size(sub(P(int(i==h)),dot(v))) for h,v in enumerate(zip(*H)))
        assert size(dot(F))*B+r*bound<r*B
    print("Certified overlap",indices,"profiles 0 and",j)
