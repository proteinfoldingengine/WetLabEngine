"""Validated equal maps for two labelled arms at distinct shared strengths."""
import numpy as np
from quartet_access import B,P,forms,add,sub,mul,neg,times,square,inv,scale,cm,conj
seeds=[
[1440054315705,-871135822644,1191752646697,761622880154],
[421792695385,343484009728,-282560415986,220645911762],
[-907079252406,-1580346588168,721471873122,1116747049662],
[1778004379839,-663695686573,24206691070750,631869515711]]
def phases(t):
    r=inv(add(P(1),square(t)))
    return scale(r,(sub(P(1),square(t)),times(2,t))),times(2,r)
def output(i,x,y,j):
    a,da=phases(x)
    b,db=phases(y)
    for h in ((0,j,4,j+4) if j<4 else range(4)):
        if j==4:
            c,co=forms[i,1][h]
            d0,do=forms[i,1][h+4]
            c=add(c,d0)
            u,v,w=[(add(a,b),add(p,q)) for (a,p),(b,q) in zip(co,do)]
        else:
            c,(u,v,w)=forms[i,1][h]
        l,m,n=cm(u,conj(a)),cm(v,conj(b)),cm(w,cm(a,conj(b)))
        yield add(add(c,l[0]),add(m[0],n[0])),mul(da,sub(l[1],n[1])),mul(db,add(m[1],n[1]))
def system(j,seed,r):
    a,b,c,d=[(v*B//10**12-r,v*B//10**12+r) for v in seed]
    F,J=[],[]
    for (s,x,y),(t,z,w) in zip(output(0,a,b,j),output(1 if j<4 else 2,c,d,j)):
        F.append(sub(s,t))
        J.append([x,y,neg(z),neg(w)])
    return F,J
def size(v):
    return max(abs(v[0]),abs(v[1]))
for j,seed in enumerate(seeds,1):
    F,J=system(j,seed,0)
    r=B//10**7
    _,H=system(j,seed,r)
    D=np.linalg.inv([[(a+b)/(2*B) for a,b in row] for row in J])
    for i,row in enumerate(D):
        coeff=[int(x*B) for x in row]
        def dot(v):
            z=P(0)
            for a,b in zip(coeff,v):
                z=add(z,mul((a,a),b))
            return z
        q=sum(size(sub(P(int(i==h)),dot(v))) for h,v in enumerate(zip(*H)))
        assert size(dot(F))*B+r*q<r*B
    if j==4:
        print("All four Bell probabilities match at k=1 and k=847/1048")
        continue
    print("Arms 0 and",j,"match at k=1 and k=5/3")
