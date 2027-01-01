import numpy as np
from itertools import permutations
rng=np.random.default_rng(815817)
I=np.eye(4); pi=np.array([1,0,3,2]); A=np.diag([1,1,0,0]); B=I-A
n=0; err=0.
def ck(x,y):
    global n,err
    e=float(np.max(np.abs(np.asarray(x)-np.asarray(y))))
    assert e<2e-10,e
    n+=1; err=max(err,e)
def le(x,y):
    global n
    assert x<=y+2e-10,(x,y)
    n+=1
def block(*xs):
    z=np.zeros((16,16),complex)
    for j,x in enumerate(xs): z[4*j:4*j+4,4*j:4*j+4]=x
    return z
def red(y):
    t=y.reshape(4,4,4,4)
    return np.einsum('aiaj->ij',t),np.einsum('aibi->ab',t)
def score(y,order): return sum(y[4*j+order[j],4*j+order[j]].real for j in range(4))
def dist(y,z):return np.sum(np.abs(np.linalg.eigvalsh(y-z)))/2
for s in [0,.001,.01,.1,.25,.5,.75,.9,.99,1]:
    l=(1-s)/4; L=(1+3*s)/4; X=l*I+s*np.ones((4,4))/4
    S=np.sqrt(l)*I+(np.sqrt(L)-np.sqrt(l))*np.ones((4,4))/4
    D=S@(A-B)@S; d,V=np.linalg.eigh(D)
    ck(S@S,X); ck(d,[-np.sqrt(L*l),-l,l,np.sqrt(L*l)])
    M=V@np.diag(np.where(d>1e-12,1.,np.where(d< -1e-12,0.,.5)))@V.T
    C=S@M@S; E=X-C
    Q=.5+l+np.sqrt(L*l); q=(np.sqrt(L)+3*np.sqrt(l))**2/4
    y=block(C/2,C/2,E/2,E/2)
    y0=block(*[np.outer(S[:,j],S[:,j]) for j in range(4)])
    y1=block(*[np.outer(S[:,j],S[:,j]) for j in pi])
    ck(np.trace(C),.5); ck(np.trace(E),.5)
    ck(score(y,np.arange(4)),Q/2); ck(score(y,pi),Q/2)
    ck(score(y0,np.arange(4)),q); ck(score(y1,pi),q)
    ck(2*q-Q,2*(l+np.sqrt(L*l))); ck(dist(y0,y1),np.sqrt(1-s*s))
    W=np.kron(I[pi],I); ck(W@y0@W.T,y1); ck(W@W,np.eye(16)); ck(W@(W@y0@W.T)@W.T,y0)
    for z in [y,y0,y1]:
        xx,mm=red(z);ck(xx,X);ck(mm,I/4);le(-np.linalg.eigvalsh(z)[0],0)
        le(score(z,np.arange(4))+score(z,pi),Q);ck(np.eye(16)@z,z)
    for _ in range(32):
        U,_=np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))
        T=np.kron(U,I); z=T@y0@T.conj().T
        xx,mm=red(z);ck(xx,X);ck(mm,I/4);le(score(z,np.arange(4))+score(z,pi),Q)
    for p in permutations(range(4)):
        p=np.array(p); P=I[p]; T=np.kron(P,P); z=T@y@T.T; pp=np.argsort(p)[pi[p]]
        ck(score(z,np.arange(4)),Q/2);ck(score(z,pp),Q/2)
        phase=np.diag(np.exp(1j*np.arange(4)*.37)); T=np.kron(phase,phase.conj()); zz=T@z@T.conj().T
        ck(score(zz,np.arange(4)),Q/2);ck(score(zz,pp),Q/2)
print(f'{n} checks passed; maximum equality residual {err:.3e}')
print('s=1/2: separate optimum=(7+3sqrt(5))/16; shared optimum=(5+sqrt(5))/16; per-alignment deficit=(1+sqrt(5))/8')
