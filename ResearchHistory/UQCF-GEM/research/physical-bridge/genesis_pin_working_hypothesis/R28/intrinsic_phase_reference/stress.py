"""Numerical check independent of exact.py. NumPy 2.3.5."""
import numpy as np
if not __debug__:
    raise RuntimeError("Enable assertions")
rng=np.random.default_rng(20261227)
tol=1e-10
I=np.eye(2)
k=np.kron
def adj(x):
    return x.conj().T
def outer(x):
    return x@adj(x)
def basis():
    return np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
def rotate(u,h):
    return u@h@adj(u)
def near(x,y):
    assert np.max(np.abs(np.asarray(x)-np.asarray(y)))<tol
def red(h,t):
    return np.trace(h.reshape([2]*6),axis1=t,axis2=t+3).reshape(4,4)
def dist(h):
    return sum(np.linalg.svd(h,compute_uv=False))/2
def coords(q,h):
    # Reconstruct both directions from the observed input using an eigensolver.
    B=red(q,2)
    near(red(h,2),B)
    l,V=np.linalg.eigh(B)
    r=(l[-1]-l[-2])/2
    D=k(B,I/2)
    L=k(outer(V[:,-1:]),I)
    T=q-D
    S=1j*(L@q-q@L)
    v=1-r*r
    x,y=np.vdot(T,h).real/v,np.vdot(S,h).real/v
    near(np.linalg.norm(h-D-x*T-y*S)**2,v*(1-x*x-y*y))
    near(np.trace(q@k(B,I)@h).imag,r*v*y)
    for t in (0,1):
        near(np.vdot(red(S,t),red(h,t)),v*y)
    return np.array([x,y])
p,m=np.array([[1,0,0,1]]).T/np.sqrt(2),np.array([[1,0,0,-1]]).T/np.sqrt(2)
for i in range(96):
    r=rng.uniform(.03,.97)
    a,b=np.sqrt((1+r)/2),np.sqrt((1-r)/2)
    A,B,C=basis(),basis(),basis()
    P,M=k(A,B)@p,k(A,B)@m
    # Assemble tagged pure states directly, including displaced tag axes.
    def tagged(z,V):
        return sum(outer(k(z*a*P+(-1)**l*1j*b*M,V[:,l:l+1])) for l in [0,1])
    q=tagged(1,C)
    t=rng.uniform(-np.pi,np.pi)
    z=np.exp(1j*t)
    h=tagged(z,C)
    pos=np.array([z.real,z.imag])
    near(coords(q,h),pos)
    near(coords(q.conjugate(),h.conjugate()),pos*[1,-1])
    for l in (0,1):
        near(dist(red(h-q,l)/2),a*b*abs(z.imag))
        near(dist(red(h-tagged(-z.conjugate(),C),l)),0)
    V=basis()
    alt=tagged(z,V)
    tilt=2*abs(np.vdot(C[:,0],V[:,0]))**2-1
    near(coords(q,alt),tilt*pos)
    assert abs(tilt)<1-tol
    # Two orthogonal columns with the original AB reduction but variable C reduction.
    # Rotate their tags arbitrarily; these do not need to be covariant choices.
    u=rng.uniform(r,1)
    v=1+r-u
    cols=np.hstack([np.sqrt(u)*k(P,V[:,0:1])+np.sqrt(1-u)*k(M,V[:,1:2]),
                    np.sqrt(v)*k(P,V[:,1:2])+np.sqrt(1-v)*k(M,V[:,0:1])])
    alt=outer(cols)
    near(alt@alt,alt)
    x,y=coords(q,alt)
    assert x*x+y*y<=1+tol
    assert np.linalg.norm(np.trace(alt.reshape(4,2,4,2),axis1=0,axis2=2)-I)>tol
print("seed 20261227, atol 1e-10: 96 local bases with conjugates, 96 tilted axes, 96 changed C marginals passed")
