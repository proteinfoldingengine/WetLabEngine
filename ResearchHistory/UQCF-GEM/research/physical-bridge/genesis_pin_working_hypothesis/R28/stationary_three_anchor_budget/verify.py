import numpy as np
from itertools import combinations, product
rng=np.random.default_rng(8262027)
I=np.eye(2,dtype=complex)
S=[I,np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]],complex),np.diag([1,-1]).astype(complex)]
count=0
res=0.
def eq(a,b):
    global count,res
    err=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
    res=max(res,err);count+=1
    assert err<2e-12,(count,err)
def le(a,b):
    global count
    count+=1
    assert a<=b+2e-12,(count,a,b)
def n2(a):return float(np.vdot(a,a).real)
def randu(n):
    a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    q,r=np.linalg.qr(a); z=np.diag(r);return q*(z/abs(z))
def block(a,b):
    z=np.zeros_like(a);return np.block([[a,z],[z,b]])
def coeff(a,d):
    return [np.einsum('ij,iajb->ab',s.conj(),a.reshape(2,d,2,d))/2 for s in S]
def direct(A,B,V,r):
    m=len(A);J=np.eye(m);c=np.sqrt(1-r*r)/2
    def P(W):return np.block([[(1+r)/2*J,c*W],[c*W.conj().T,(1-r)/2*J]])
    U=block(A,B);rho=(P(J)+P(-J))/(2*m)
    eq(U@rho@U.conj().T,rho);eq(U.conj().T@U,np.eye(2*m))
    R=U@P(J)@U.conj().T
    x=n2(A-B)/(4*m);ds=np.array([n2(A@v-v@B)/(4*m) for v in V])
    eq((1-np.trace(P(J)@R).real/m)/(1-r*r),x)
    for v,delta in zip(V,ds):
        eq(n2(U@P(v)@U.conj().T-P(v))/(2*c*c*4*m),delta)
    le(x,ds.sum());return x,ds,U
for d in [1,2,3,4]:
    m=2*d;J=np.eye(m);V=[np.kron(s,np.eye(d)) for s in S[1:]]
    for r in [.2,.6,.9]:
        for _ in range(50):
            A,B=randu(m),randu(m)
            x,ds,U=direct(A,B,V,r)
            aa,bb=coeff(A,d),coeff(B,d)
            eq(4*m*(ds.sum()-x),4*(n2(aa[0]-bb[0])+sum(n2(a+b) for a,b in zip(aa[1:],bb[1:]))))
            T=randu(m);D=T.conj().T
            xx,dd,_=direct(T@A@D,T@B@D,[T@v@D for v in V],r)
            eq(xx,x);eq(dd,ds)
        for budgets in product([0,.05,.2,.4,1],repeat=3):
            e=np.array(budgets);x=min(1.,e.sum());n=np.sqrt(e/e.sum()) if e.sum()>0 else np.array([1.,0.,0.])
            H=sum(nj*v for nj,v in zip(n,V));A=np.sqrt(1-x)*J+1j*np.sqrt(x)*H;B=A.conj().T
            xx,dd,U=direct(A,B,V,r);eq(xx,x);eq(dd,x*n*n)
            for a,b in zip(dd,e):le(a,b)
        for keep in combinations(range(3),2):
            k=next(j for j in range(3) if j not in keep);x,ds,U=direct(1j*V[k],-1j*V[k],V,r)
            eq(x,1);eq(ds,np.eye(3)[k])
        x,ds,U=direct(J,J,V,r);eq(x,0);eq(ds,0)
        # Nonidentity silent unitary and full reference inverse.
        C=np.kron(I,randu(d));x,ds,U=direct(C,C,V,r);eq(x,0);eq(ds,0)
        psi=rng.normal(size=4*m)+1j*rng.normal(size=4*m);psi/=np.linalg.norm(psi)
        ref=np.kron(U,I);eq(ref.conj().T@ref@psi,psi)
print(f'{count} assertions; max equality residual {res:.6e}')
