"""Independent local-basis tests. NumPy, no symbolic-program imports."""
import numpy as np
if not __debug__:
    raise RuntimeError("Run with assertions")
rng=np.random.default_rng(20261227)
k=np.kron
I=np.eye(2)
X=np.array([[0,1],[1,0]])
Z=np.diag([1,-1])
Y=1j*X@Z
def randU():
    return np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
def adj(A):
    return A.conj().T
def maxerr(x):
    return np.max(np.abs(x))
def check(x):
    assert maxerr(x)<1e-10
def ac(R):
    return np.einsum("ijkljm->iklm",R.reshape((2,)*6)).reshape(4,4)
def ab(R):
    return np.trace(R.reshape(4,2,4,2),axis1=1,axis2=3)
def lift(A):
    return k(A,I).reshape((2,)*6).transpose(0,2,1,3,5,4).reshape(8,8)
def state(x,y):
    U=np.column_stack([k((x+1j*y)*a*p+sign*1j*b*m,C[:,idx]) for idx,sign in enumerate([1,-1])])
    return U@adj(U)
def internal(R):
    lam,B=np.linalg.eigh(ab(R))
    P=k(np.outer(B[:,-1],B[:,-1].conj()),I)
    return ac(1j*(P@R-R@P)),lam[-1]-1
for _ in range(120):
    A,B,C=randU(),randU(),randU()
    A0=k(A,B)
    p,m=(A0[:,0]+A0[:,3])/np.sqrt(2),(A0[:,0]-A0[:,3])/np.sqrt(2)
    r=rng.uniform(.02,.98)
    q=np.sqrt(1-r*r)
    a,b=np.sqrt((1+r)/2),np.sqrt((1-r)/2)
    Q=state(1,0)
    M,_r=internal(Q)
    check(_r-r)
    H=lift(2*M/q)
    t=np.arctan2(-2*r,q)/2
    W=np.eye(8)*np.cos(t)+1j*H*np.sin(t)
    basis=[W@k(np.eye(4),axis)@adj(W) for axis in [X,Y,Z]]
    rc=randU()
    rec=np.zeros((8,8),complex)
    for O in [X,Y,Z]:
        O=k(np.eye(4),rc@O@adj(rc))
        P=sum(np.trace(G@O)*G/8 for G in basis)
        rec+=1j*(O@P-P@O)/(2*np.sin(4*t))
    check(rec-H)
    F=k(np.eye(4),C@X@adj(C))
    u=rng.uniform(.05,.95)
    for x in (1.,-1.,u,-u,0.,1e-7,-1e-7):
        y=np.sqrt(1-x*x)
        for z in (y,-y):
            R=state(x,z)
            L,rv=internal(R)
            check(rv-r)
            check(L-x*M)
            check(np.trace(L@ac(R))/(1-rv**2)-x*z)
            check(2*np.trace(L@L+1j*L@ac(R))/(1-rv**2)-1-(x+1j*z)**2)
            if x>.01:
                check(lift(2*L/np.sqrt(np.trace(L@L)))-H)
            check(F@R@F-state(-x,-z))
            check(np.trace(rec@R)-2*q*z)
            check(np.trace((adj(W)@R@W).reshape(4,2,4,2),axis1=0,axis2=2)-I)
            check(np.linalg.svd((F@R@F-state(x,-z))/2,compute_uv=False).sum()/2-q*abs(x))
print("seed 20261227, 120 local frames x 14 cases, tolerance 1e-10 OK")
