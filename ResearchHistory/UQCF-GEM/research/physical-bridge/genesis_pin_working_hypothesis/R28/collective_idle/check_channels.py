import numpy as np
from itertools import combinations
from math import sqrt,log2
rng=np.random.default_rng(24122026)
def unitary(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return q*np.exp(1j*np.angle(r.diagonal()))
X=np.array([[0,1],[1,0]])
Y=1j*np.array([[0,-1],[1,0]])
Z=np.diag([1,-1])
I=np.eye(2)
pauli=np.stack([X,Y,Z])
T=np.array([(I+(i*X+j*Y+k*Z)/sqrt(3))/2 for i in [-1,1] for j in [-1,1] for k in [-1,1] if i*j*k==1])
H=np.array([a-b for a,b in combinations(T,2)])
def D(m):return np.sum(np.abs(np.linalg.eigvalsh(m)),axis=-1)/2
def S(m):
    v=np.linalg.eigvalsh(m)
    v=v[v>1.e-14]
    return -np.sum(v*np.log2(v))
# Closest point of the retained convex hull independent of any chosen reference.
def radius(b):
    z=10
    for k in range(1,5):
        for sub in combinations(b,k):
            M=np.stack(sub)
            G=M@M.T
            J=np.ones((k,1))
            K=np.block([[G,J],[J.T,np.zeros((1,1))]])
            sol=np.linalg.lstsq(K,np.eye(k+1)[-1],rcond=None)[0][:-1]
            if sol.min()>-1e-9:z=min(z,np.linalg.norm(sol@M))
    return z
def partial(m,a,b,side):
    return np.trace(m.reshape(-1,a,b,a,b),axis1=2 if side==0 else 1,axis2=4 if side==0 else 3)
Bell=np.array([1,0,0,1])/sqrt(2)
for pure in (True,False):
    strict=0
    low=0
    cases=0
    for n in (2,3,4,6,8):
        for rep in range(120):
            U=unitary(2*n)
            w=np.array([1]+[0]*(n-1)) if pure else rng.dirichlet(0.27*np.ones(n))
            bg=unitary(n)
            beta=(bg*w)@bg.conj().T
            def joint(q):return U@np.kron(q,beta)@U.conj().T
            out=joint(T)
            A=partial(out,2,n,0)
            B=partial(out,2,n,1)
            z=radius(np.einsum('aij,bji->ab',A,pauli).real)
            c=(1-z)/2
            g=max(0,z if pure else 1-(1+sqrt(2))*c)
            da=D(H)
            db=D(np.stack([i-j for i,j in combinations(B,2)]))
            assert min(db/da)>=g-1e-9
            assert np.max(abs(D(np.stack([i-j for i,j in combinations(out,2)]))-da))<1e-9
            if z>1e-8:strict+=1
            if c<sqrt(2)-1:low+=1
            assert db.max()+1e-10 >= (1+c*log2(max(c,1e-30))+(1-c)*log2(1-c))/sqrt(6)
            state=np.kron(I,U)@np.kron(np.outer(Bell,Bell),beta)@np.kron(I,U.conj().T)
            rb=state.reshape(2,2,n,2,2,n).trace(axis1=1,axis2=4).reshape(2*n,2*n)
            prod=np.kron(I/2,B.mean(0))
            info=1+S(B.mean(0))-S(rb)
            assert 2*(1-S(A.mean(0)))-1e-9<=info<=8/3*D(rb-prod)+1e-9
            reconstructed=sum(np.kron(d.T,e-f) for d,(e,f) in zip(H,combinations(B,2)))*3/16
            assert np.linalg.norm(rb-prod-reconstructed)<1e-10
            cases+=1
    print('pure',pure,'cases',cases,'center excluded',strict,'c < sqrt(2)-1',low,'verified')
