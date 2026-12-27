"""Independent numerical check by random subspaces, using tensor traces and SVD."""
import numpy as np
if not __debug__:
    raise RuntimeError("Run with assertions")
rng=np.random.default_rng(20261227)
K=np.kron
I=np.eye(2)
X=np.array([[0.,1],[1,0]])
Z=np.diag([1.,-1])
Y=1j*X@Z
pa=[X,Y,Z]
P=np.array([[1,1],[0,0],[0,0],[1,-1]])/np.sqrt(2)
def adj(A):
    return A.conj().T
def chk(d):
    assert np.max(np.abs(d))<1e-9
def unit(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def reduce(A,i):
    return np.trace(A.reshape((2,)*6),axis1=i,axis2=i+3).reshape(4,4)
def C(A):
    return np.trace(A.reshape(4,2,4,2),axis1=0,axis2=2)
def norm(A):
    return np.linalg.svd(A,compute_uv=False).sum()
def quantities(R):
    lam,B=np.linalg.eigh(reduce(R,2))
    r=lam[-1]-1
    L=K(np.outer(B[:,-1],B[:,-1].conj()),I)
    M=1j*reduce(L@R-R@L,1)
    N=reduce(R,1)
    k=norm(C(R)-I)/2
    g=1-r*r
    s=np.trace(M@M).real
    d=np.trace(M@N).real
    h=np.trace((N-K(I,C(R))/2)@(N-K(I,C(R))/2)).real
    xi=2*(s+1j*d)/g-1
    chk(R@R-R)
    chk(s+h+k*k-g)
    chk(h*s-d*d-r*r*k*k)
    chk(k*k*(r*r+s)-g*g*(1-abs(xi)**2)/4)
    assert abs(xi)<1+1e-9 and k<=1-r+1e-9
    D=R/2-(np.eye(8)-R)/6
    chk(norm(C(D))/2-2*k/3)
    for i in (0,1):
        chk(norm(reduce(D,i))/2-2*np.sqrt(k*k+h)/3)
        A=reduce(R,i)/2
        T=K(I,C(R)/2)
        chk(norm(A@T-T@A)-k*np.sqrt(h))
    return xi,r,k,h,d
for _ in range(240):
    # No Bloch coefficients in this construction. Diagonalize the random logical reduction.
    B=unit(4)[:,:2]
    Q=B@adj(B)
    lam,T=np.linalg.eigh(np.trace(Q.reshape(2,2,2,2),axis1=1,axis2=3))
    A=K(P@adj(T[:,::-1]),I)
    R=A@Q@adj(A)
    xi,r,k,h,d=quantities(R)
    assert 0<r<1 and k>0 and h>0
    chk(r-lam[-1]+1)
    V=K(K(unit(2),unit(2)),unit(2))
    chk(quantities(V@R@adj(V))[0]-xi)
    chk(quantities(R.conj())[0]-xi.conjugate())
    F=K(np.eye(4),(C(R)-I)/k)
    anti=F@R@adj(F)
    chk(C(anti)-C(R))
    chk(quantities(anti)[0]-xi)
    chk(norm(reduce(anti-R,1))/4-np.sqrt(h))
    chk(d*d/h + (h-r*k)**2/h - (1-(r+k)**2))
    # Coordinate-free collinear component reversal, off the original-configuration circle.
    pos=K(P,I)
    U=reduce(R,1)[:2,:2]-reduce(R,1)[2:,2:]
    twin=R-pos@K(Y,d*U/h)@adj(pos)
    chk(quantities(twin)[0]-xi.conjugate())
    for i in range(3):
        chk(reduce(twin-R,i))
    chk(norm(twin-R)/4-abs(d)/np.sqrt(h))
print("240 random complex subspaces, rotated frames, antipodes and marginal twins OK")
count=0
for r in (1/3,3/5,4/5):
    for xi in [0]+[z*np.exp(1j*a*np.pi/6) for z in (.25,.75,1.) for a in range(12)]:
        s=(1-r*r)*(1+xi.real)/2
        d=(1-r*r)*xi.imag/2
        k=(1-r*r)*np.sqrt(max(0,1-abs(xi)**2)/(4*(r*r+s)))
        if s<1e-14:
            U=np.sqrt(1-r*r)*X
        else:
            U=(d*X-r*k*Y)/np.sqrt(s)
        H=r*K(Z,I)+k*K(I,Z)+K(X,U)+K(Y,np.sqrt(s)*X)
        W=K(P,I)
        chk(quantities(W@(np.eye(4)+H)@adj(W)/2)[0]-xi)
        count+=1
assert count==111
print("111 prescribed disk points reconstructed, seed 20261227, tolerance 1e-9 OK")
