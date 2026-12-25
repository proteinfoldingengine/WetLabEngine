import numpy as np
from fractions import Fraction as F
rng=np.random.default_rng(20261225)
tol=1e-10
counts=dict(weak=0,isometries=0,pairs=0,recoveries=0,identity=0)
def D(x,y): return np.abs(np.linalg.eigvalsh(x-y)).sum()/2
def ray(d):
    x=rng.normal(size=d)+1j*rng.normal(size=d)
    return x/np.linalg.norm(x)
def A(u): return (np.eye(len(u))-np.outer(u,u.conj()))/(len(u)-1)
def marg(z,d,k):
    z=z.reshape(d,k,d,k)
    return np.trace(z,axis1=1,axis2=3),np.trace(z,axis1=0,axis2=2)
for d in [2,3,4,9]:
    for q in [F(0),F(1,100),F(1,10),F(1,3),F(1,2)]:
        a,b=(1-q*q)/(1+q*q),2*q/(1+q*q)
        eps=b*b/(d-1); delta=2*a*b/(d-1)
        assert a*a+b*b==1 and delta*delta<=F(2*(d+1),d-1)*eps
        if q: assert delta*delta/eps==4*a*a/(d-1)
        # Explicit isometry with real rational environment amplitudes.
        V=np.zeros((2*d,d)); V[0:2,0]=[float(a),float(b)]
        for i in range(1,d): V[2*i:2*i+2,i]=[float(a),-float(b)]
        e=np.eye(d); u=(e[0]+e[1])/np.sqrt(2)
        z=V@A(u)@V.T; B,R=marg(z,d,2)
        assert abs(D(B,A(u))-float(eps))<tol
        r0=marg(V@A(e[0])@V.T,d,2)[1]; r1=marg(V@A(e[1])@V.T,d,2)[1]
        assert abs(D(r0,r1)-float(delta))<tol
        assert D(V.T@z@V,A(u))<tol
        counts['weak']+=1
    for k in [1,2,3]:
        for trial in range(5):
            if k==1 and trial==0:
                V=np.eye(d,dtype=complex); counts['identity']+=1
            else:
                V=np.linalg.qr(rng.normal(size=(d*k,d))+1j*rng.normal(size=(d*k,d)))[0]
            K=V.reshape(d,k,d).transpose(1,0,2)
            f=sum(abs(np.trace(h))**2 for h in K)/d**2
            # Haar E |u^* K u|^2 = (Tr K*K + |Tr K|^2)/(d(d+1)).
            avg=(1-sum((np.vdot(h,h).real+abs(np.trace(h))**2)/(d*(d+1)) for h in K))/(d-1)
            assert abs(avg-d*(1-f)/(d*d-1))<tol
            assert avg>=-tol
            counts['isometries']+=1
            for j in range(12):
                u=ray(d); v=u if j==0 else ray(d)
                x,y=A(u),A(v); z,w=V@x@V.conj().T,V@y@V.conj().T
                R,T=marg(z,d,k)[1],marg(w,d,k)[1]
                s2=max(0,1-abs(np.vdot(u,v))**2)
                delta=D(R,T)
                assert delta**2<=s2*2*(d+1)/(d-1)*max(0,avg)+tol
                assert delta<=np.sqrt(s2)/(d-1)+tol
                assert D(V.conj().T@z@V,x)<tol
                assert abs(D(z,w)-D(x,y))<tol
                counts['pairs']+=1; counts['recoveries']+=1
print(counts)
print('tolerance',tol,'seed',20261225,'all assertions passed')
