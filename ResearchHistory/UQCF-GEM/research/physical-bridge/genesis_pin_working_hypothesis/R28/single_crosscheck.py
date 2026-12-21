"""Numerical diagnostics for F16 single-comparison proof. NumPy. Assertions on."""
import numpy as np
assert __debug__
rng=np.random.default_rng(2014353)
def projector(v):
    x,y,z=v
    return np.array([[1+z,x-1j*y],[x+1j*y,1-z]])/2
def score(states,projector):
    return np.einsum('ijk,kj->i',states,projector).real
def states(v):
    x,y,z=v.T
    return np.stack([1+z,x-1j*y,x+1j*y,1-z],axis=1).reshape(-1,2,2)/2
samples=0
for k in range(128):
    e,n,h=np.linalg.qr(rng.normal(size=(3,3)))[0].T
    phi=rng.uniform(.08,1.24)
    theta=rng.uniform(phi+.05,1.48)
    p,q=np.cos(phi),np.sin(phi)
    r,s=np.cos(theta),np.sin(theta)
    b,a=p*e+q*n,r*e+s*n
    # Independently chosen comparator rays with the required normal.
    j=rng.uniform(.05,.95)
    u,v=np.sqrt(1-j*j)*h+j*n,np.sqrt(1-j*j)*h-j*n
    A,B,U,V=map(projector,[a,b,u,v])
    H=s*p-r*q
    w=np.r_[np.linspace(-p+.0001,1,101),p]
    optimum=w[:,None]*b+np.sqrt(1-w*w)[:,None]*(-q*e+p*n)
    W=states(optimum)
    assert np.min(np.linalg.eigvalsh(W))>-1e-12
    assert np.min(score(W,U)-score(W,V))>-1e-12
    X=score(W,B)-(1-p)/2
    Y=score(W,A)-(1-r)/2
    assert np.allclose(X,(w+p)/2,atol=1e-12,rtol=0)
    assert np.allclose(Y,(r+(r*p+s*q)*w+H*np.sqrt(1-w*w))/2,atol=1e-12,rtol=0)
    assert abs((s/q*X[-1]-Y[-1])/X[-1]**2-H/q)<1e-10
    T=rng.normal(size=(1500,3))
    T/=np.linalg.norm(T,axis=1)[:,None]
    T[:750]*=rng.random((750,1))
    Z=states(T)
    Z=Z[score(Z,U)>=score(Z,V)]
    X=score(Z,B)-(1-p)/2
    Y=score(Z,A)-(1-r)/2
    assert min(X)>0 and min(Y)>0
    assert min(s/q*X-H/q*X**2-Y)>-1e-12
    assert min(p/r*Y-X)>-1e-12
    samples+=len(Z)
    for angle in (1e-2,1e-3,1e-4):
        e2=e*np.cos(angle)+h*np.sin(angle)
        tilted=projector(r*e2+s*n)
        floors=states(np.stack([-e,-e2]))
        assert np.diff(score(floors,B))[0]>0 and np.diff(score(floors,tilted))[0]<0
print('128 rotated comparisons, 13056 exact-arc sample points,',samples,'admissible random states, 384 tilt checks PASS')
