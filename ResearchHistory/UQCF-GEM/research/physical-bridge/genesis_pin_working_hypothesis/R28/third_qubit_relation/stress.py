"""Independent floating checks. NumPy 2.3.5. No import of the symbolic implementation."""
import numpy as np
from functools import reduce
if not __debug__:
    raise RuntimeError("Enable assertions")
rng=np.random.default_rng(20261227)
tol=1e-10
k=np.kron
def tensor(*args):
    return reduce(k,args)
def unit(n):
    m=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    return np.linalg.qr(m)[0]
def adj(x):
    return x.conj().T
def transform(u,m):
    return u@m@adj(u)
def near(x,y):
    assert np.max(abs(np.array(x)-np.array(y))) < tol
def proj(x):
    return x@adj(x)
def marg(h,i):
    return np.trace(h.reshape([2]*6),axis1=i,axis2=i+3).reshape(4,4)
def ds(h):
    return [sum(np.linalg.svd(marg(h,i),compute_uv=False))/2 for i in (2,1,0)]
def H(q):
    return (np.eye(8)-q)/6-q/2
def angles(q):
    cols=[]
    for p in P:
        v=tensor(I,I,p)
        cols.append((q@v-v@q).ravel())
    return 3-np.linalg.matrix_rank(np.column_stack(cols),tol)
def refl(r):
    e,v=np.linalg.eigh(r)
    # Ties at rank two go to the lower eigenvalue.
    a=e[0] if abs(e[0])+tol>=abs(e[-1]) else e[-1]
    b=v[:,abs(e-a)<tol]
    assert b.shape==(8,2)
    return np.eye(8)-2*proj(b)
I,E=np.eye(2),np.eye(8)
P=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
si=np.array([[0,1,-1,0]]).T/np.sqrt(2)
q0=k(proj(si),I)
for rank in range(4):
    for case in range(64):
        A,B,C=[unit(2) for _ in range(3)]
        V=tensor(A,B,C)
        q=transform(V,q0)
        near(ds(H(q)),[1,0,0])
        near(q,k(marg(q,2),I/2))
        near(angles(q),3)
        weights=rng.uniform(0.1,1.0,size=rank)
        if rank==3 and case%2:
            weights[2]*=-1
        r0=sum((w*tensor(p,I,p) for p,w in zip(P,weights)),np.zeros((8,8),complex))
        # Independent AC orientation relative to the input singlet.
        W=tensor(unit(2),I,unit(2))
        r=transform(W,r0)
        near(angles(r),[3,1,0,0][rank])
        t=rng.random()*np.pi/4
        if rank==0:
            u=E
            expected=[1,0,0]
        elif rank==1:
            u=np.cos(t)*E+1j*np.sin(t)*r/weights[0]
            expected=[(1+max(1,2*np.cos(2*t)))/3,0,0]
        else:
            S=refl(r)
            near(refl(transform(V,r)),transform(V,S))
            t=2*t
            u=np.cos(t)*E+1j*np.sin(t)*S
            expected=[np.cos(t)**2,0,np.sin(t)**2]
        near(transform(u,r),r)
        near(proj(u),E)
        near(ds(transform(u,H(q))),expected)
print("seed 20261227, atol 1e-10: 64 cases each at ranks 0,1,2,3 passed")

for case in range(64):
    # Columns are the two Bell amplitude matrices tagged by C.
    D=unit(2)
    d=unit(2)
    y=D@d
    r=abs(np.trace(d))/2
    assert 0<r<1
    q=sum(k(proj(v.reshape(4,1))/2,proj(I[:,i:i+1])) for i,v in enumerate([D,y]))
    q=transform(tensor(unit(2),unit(2),unit(2)),q)
    near(proj(q),q)
    near(angles(q),1)
    near(ds(H(q)),[(1+max(1,2*r))/3,0,0])
    e,w=np.linalg.eigh(marg(q,2))
    near(e,[0,0,1-r,1+r])
    L=proj(w[:,-1:])
    for phase in (1j,-1j):
        u=k(np.eye(4)+(phase-1)*L,I)
        out=transform(u,H(q))
        near(marg(out,2),marg(H(q),2))
        m=2*np.sqrt(1-r*r)/3
        near(ds(out),[ds(H(q))[0],m,m])
        for i in range(3):
            pair=marg(out,i).reshape(2,2,2,2)
            near(np.trace(pair,axis1=0,axis2=2),0)
            near(np.trace(pair,axis1=1,axis2=3),0)
for case in range(64):
    r=case%3
    q=sum(k(proj(unit(4)[:,:n]),proj(I[:,i:i+1])) for i,n in enumerate([r,2-r]))
    q=transform(tensor(I,I,unit(2)),q)
    assert ds(H(q))[0]>=2/3-tol and angles(q)>=1
print("64 hidden-axis inputs x both phases and 64 invariant outputs passed")
