import numpy as np
from fractions import Fraction as F
counts={k:0 for k in ('fixtures','purity','recovery','nonproduct','covariance','relabel','stationary','identity_swap','observable_silence')}
# Gaussian integer numerators; denominators tracked exactly. No floating operations.
def equal(A,B): return np.array_equal(A[0],B[0]) and np.array_equal(A[1],B[1])
def purity(A,D): return F(int(np.sum(A[0]**2+A[1]**2)),D**2)
def ptr(A,d,side): return tuple(np.trace(x.reshape(d,d,d,d),axis1=1-side,axis2=3-side) for x in A)
def kron(A,B):
    a,b=A; c,e=B
    return (np.kron(a,c)-np.kron(b,e),np.kron(a,e)+np.kron(b,c))
for d in (2,3,4,9):
    S=np.arange(d*d).reshape(d,d).T.flatten()
    def swap(A): return tuple(x[np.ix_(S,S)] for x in A)
    def step(A,sign=1):
        a,b=A
        return (a+a[np.ix_(S,S)]-sign*(b[S,:]-b[:,S]),b+b[np.ix_(S,S)]+sign*(a[S,:]-a[:,S]))
    def twirl2(A): return tuple(x+y for x,y in zip(A,swap(A)))
    def scale(A,n): return tuple(n*x for x in A)
    def phase(A):
        # G=diag(i,1,...), H=G tensor G; H phases indexed mod 4.
        z=np.zeros(d,dtype=np.int64);z[0]=1
        g=(z[:,None]+z[None,:]).flatten(); h=(g[:,None]-g[None,:])%4
        a,b=A
        return (np.select([h==0,h==1,h==2,h==3],[a,-b,-a,b]),np.select([h==0,h==1,h==2,h==3],[b,a,-b,-a]))
    E=np.eye(d,dtype=np.int64); q=5*E[:,0]; A=25*E-np.outer(q,q); D=625*(d-1)**2
    for c,s in ((0,5),(3,4),(4,3),(5,0)):
        r=F(c*c,25); t=c*E[:,0]+s*E[:,1]; B=25*E-np.outer(t,t)
        x=np.kron(A,B); X=(x,np.zeros_like(x)); Y=step(X); L=ptr(Y,d,0); R=ptr(Y,d,1)
        delta=(1-r)*((d-1)**2-r)/(2*(d-1)**4); p=F(1,d-1)
        assert purity(L,2*D)==purity(R,2*D)==p-delta; counts['purity']+=1
        assert equal(step(Y,-1),scale(X,4)) and purity(Y,2*D)==purity(X,D)==p*p; counts['recovery']+=1
        assert (not equal(scale(Y,2*D),kron(L,R)))==(delta>0); counts['nonproduct']+=1
        assert equal(step(phase(X)),phase(Y)); counts['covariance']+=1
        assert equal(step(swap(X)),swap(Y)) and purity(ptr(swap(Y),d,0),2*D)==purity(R,2*D); counts['relabel']+=1
        a=np.kron(A,A); Z=(a,np.zeros_like(a))
        assert equal(step(twirl2(X)),scale(twirl2(X),2)) and equal(step(Z),scale(Z,2)); counts['stationary']+=1
        assert purity(ptr(X,d,0),D)==purity(ptr(swap(X),d,0),D)==p; counts['identity_swap']+=1
        assert equal(twirl2(Y),scale(twirl2(X),2)); counts['observable_silence']+=1
        counts['fixtures']+=1
print(counts)
print('All exact assertions passed; no physical experiment.')
