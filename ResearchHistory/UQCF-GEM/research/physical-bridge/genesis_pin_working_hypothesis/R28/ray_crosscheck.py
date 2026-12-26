"""Additional numerical controls for ordered rays. Python 3 + NumPy."""
from itertools import permutations
import numpy as np
from collections import Counter
assert __debug__
rng=np.random.default_rng(4352)
catalog=np.array([[1.,0,0],[.6,.8,0],[0,-1.,0],[0,0,1],[0,0,-1],[-1,0,0],
                  [.6,0,.8],[.36,.48,.8],[0,-.6,.8],[5/13,12/13,0],[.6,-.8,0],[0,1,0]])
# Exact optimization candidates for a linear objective on the ball subject
# to two halfspaces through its center: unconstrained, one tight, both tight.
def candidates(a,b,c):
    n=a-b
    m=b-c
    axis=np.cross(n,m)
    axis/=np.linalg.norm(axis)
    v=[axis,-axis,np.zeros(3)]
    for u in [a,b,c]:
        for w in [u,u-n*(u@n)/(n@n),u-m*(u@m)/(m@m)]:
            if np.linalg.norm(w)>1e-10:
                v.append(-w/np.linalg.norm(w))
    V=np.array(v)
    return V[(V@n>=-1e-9)&(V@m>=-1e-9)]
cnt=Counter()
for tri in permutations(catalog,3):
    a,b,c=tri
    V=candidates(*tri)
    alpha,beta=((1+V@np.array([a,b]).T)/2).min(axis=0)
    assert 0<beta<.500000001
    if abs(b@c+1)<1e-9: cnt['opposite lower pair']+=1
    if abs(alpha-beta)<1e-9:
        cnt['equal individual minima']+=1
    # Find closest pair on the sphere and directly check the sorted median
    # minimum over all six ordered regions, testing a segment off the minimizer.
    r,s,t=max([(a,b,c),(b,c,a),(c,a,b)],key=lambda p:p[0]@p[1])
    u=-(r+s)/np.linalg.norm(r+s)
    probs=lambda v:np.sort((1+np.array(tri)@v)/2)
    C,B,A=probs(u)
    assert abs(B-C)<1e-9 and A>B+1e-9
    assert B<=beta+1e-9
    E=1e-5
    _,B1,A1=probs((1-E)*u-E*t)
    assert B1>B and A1<A
    cnt['sorted tests']+=1
# Random states on both fixed-order sharp examples plus the slack example.
V=rng.normal(size=(30000,3))
V/=np.linalg.norm(V,axis=1)[:,None]
for indices,alpha,beta,bound in [([0,1,2],.5,.5,3),([6,7,8],.1,.1,3),
                               ([9,1,10],4/13,1/5,15/13)]:
    a,b,c=catalog[indices]
    W=candidates(a,b,c)
    assert np.allclose(((1+W@np.array([a,b]).T)/2).min(axis=0),[alpha,beta],rtol=0,atol=1e-10)
    A,B,C=(1+catalog[indices]@V.T)/2
    ok=(A>B)&(B>C)
    assert (B[ok]>beta).all() and (A[ok]-alpha<=bound*(B[ok]-beta)+1e-12).all()
    cnt['ordered sample inequalities']+=int(ok.sum())
print(dict(cnt))
