import numpy as np
from itertools import product
from math import sqrt
from numpy.linalg import cholesky, qr, norm, eigvalsh
W=np.array([[1,.8,.5,1/3,1/3],[.8,1,.4,1/3,1/3],[.5,.4,1,1/3,1/3],[1/3,1/3,1/3,1,1/9],[1/3,1/3,1/3,1/9,1]])
GS=(1j/3,-1j/3,(3+4j)/15,(3-4j)/15,(-1+1j*sqrt(99))/30,(-1-1j*sqrt(99))/30)
I=np.eye(5); tol=1e-9
P=lambda x: np.outer(x,x.conj())
adj=lambda x: x.conj().T

def close(a,b): assert np.max(np.abs(a-b))<tol
def check(g,swap,eps,angle):
    G=np.sqrt(W).astype(complex); G[3,4]=g; G[4,3]=g.conjugate()
    X=adj(cholesky(G)); close(adj(X)@X,G)
    a=qr(X[:,:3])[0]; A=a@adj(a); H=I-A
    b,z=X[:,[4,3] if swap else [3,4]].T
    q=norm(A@b)**2; r=A@b/sqrt(q); close(A@z,A@b)
    h,j=H@b,H@z; u,v=h/norm(h),j/norm(j)
    d=sqrt(1-abs(np.vdot(u,v))**2); Z=(P(u)-P(v))/d
    close(Z@Z,H); close(Z@r,0)
    diff=h-j; w=h-diff*np.vdot(diff,h)/np.vdot(diff,diff)
    n=norm(w); t=min(eps,.5); c=np.exp(1j*angle)
    w=t*c*w/n; E=I/2+np.outer(w,r.conj())+np.outer(r,w.conj())
    assert eigvalsh(E)[0]>=-tol and eigvalsh(E)[-1]<=1+tol
    close(norm(E@Z-Z@E,2),t)
    close(norm(H@E@r),t)
    # Source arc centered along conj(c); nearest point is its chord midpoint.
    for k in (0, .2*c.conjugate(), -.3*c.conjugate(), 1j, c.conjugate(), -c.conjugate()):
        def M(x):
            return q*P(r)+P(x)+sqrt(q)*(k*np.outer(r,x.conj())+k.conjugate()*np.outer(x,r.conj()))
        mb,mz=M(h),M(j); close(np.trace(mb),1); assert eigvalsh(mb)[0]>=-tol
        p=np.trace(E@mb); close(p,np.trace(E@mz)); close(p,.5+2*sqrt(q)*t*n*np.real(k*c))
    # At k=0, the opposite-phase mixture matches full matrices, both labels.
    for x in (h,j):
        y=sqrt(q)*r+x; yy=sqrt(q)*r-x
        close((P(y)+P(yy))/2,q*P(r)+P(x))
    # Commuting control and a non-neutral control.
    close(A@Z-Z@A,0); close(H@A@r,0)
    bad=I/2+.25*(np.outer(diff/norm(diff),r.conj())+np.outer(r,(diff/norm(diff)).conj()))
    assert abs(np.vdot(diff,bad@r))>tol

for g,s,e,a in product(GS,range(2),(0,.05,.25,.5,.75),(0,np.pi/3,np.pi/2,np.pi)):
    check(g,s,e,a)
print('240 original-geometry cases; 1440 both-label phase comparisons; 480 full matrix opposite-phase checks; all PASS')
