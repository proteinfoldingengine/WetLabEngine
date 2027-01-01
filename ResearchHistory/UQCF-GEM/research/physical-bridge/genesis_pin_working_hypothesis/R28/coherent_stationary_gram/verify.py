import numpy as np
from itertools import permutations
from fractions import Fraction
I=np.eye(8,dtype=complex)
vs=np.array([[1,0],[0,1],[1,1],[1,1j]],complex); vs[2:]/=np.sqrt(2)
H=vs.conj()@vs.T
P=I[:,::2]@I[:,::2].conj().T
U=[]
for v in vs:
    blocks=[]
    for a,b in vs:
        R=np.array([[a.conjugate(),b.conjugate()],[-b,a]])
        w=R@v
        blocks.append(np.column_stack([w,[-w[1].conjugate(),w[0].conjugate()]]))
    T=np.zeros((8,8),complex)
    for k,t in enumerate(blocks): T[2*k:2*k+2,2*k:2*k+2]=t
    U.append(T)
V=np.zeros((32,32),complex)
for k,t in enumerate(U):V[8*k:8*k+8,8*k:8*k+8]=t
X=np.eye(32,dtype=complex); X[:,[1,9]]=X[:,[9,1]]
W=V@X
C=np.column_stack([np.kron(np.eye(4)[k],I[:,2*k]) for k in range(4)])
count=0; mx=0.
def check(a,b):
    global count,mx
    e=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
    assert e<1e-10,e
    count+=1;mx=max(mx,e)
def source(R):return np.trace(R.reshape(4,8,4,8),axis1=1,axis2=3)
def memory(R):return np.trace(R.reshape(4,8,4,8),axis1=0,axis2=2)
check(W.conj().T@W,np.eye(32));check(W@W.conj().T,np.eye(32));check(W@C,C)
assert abs(W[8:16,:8]).max()>0.5
for p in [np.ones(4)/4,np.array([1,2,3,4])/10,np.array([4,3,2,1])/10]:
    sigma=sum(p[k]*np.outer(I[:,2*k],I[:,2*k]) for k in range(4))
    for i in range(4):
        for j in range(4):
            check(P@U[i].conj().T@U[j]@P,H[i,j]*P)
            E=np.outer(np.eye(4)[i],np.eye(4)[j]); A=np.kron(E,sigma)
            check(source(W@A@W.conj().T),H[j,i]*E)
    for t in [0,.25,.5,1]:
        c=np.sqrt(p)*np.array([1,1j,-1,-1j]); R=(1-t)*np.diag(p)+t*np.outer(c,c.conj())
        rho=C@R@C.conj().T
        check(W@rho@W.conj().T,rho);check(source(rho),np.diag(p));check(memory(rho),sigma)
        pt=rho.reshape(4,8,4,8).transpose(2,1,0,3).reshape(32,32)
        neg=-np.minimum(np.linalg.eigvalsh(pt),0).sum()
        check(neg,sum(abs(R[i,j]) for i in range(4) for j in range(i+1,4)))
        for perm in permutations(range(4)):
            M=np.eye(4)[list(perm)]; J=np.kron(M,I); D=J@rho@J.T; Z=J@W@J.T
            check(Z@D@Z.conj().T,D)
    wrong=np.eye(8)/8; E=np.outer(np.eye(4)[1],np.eye(4)[3]); assert np.linalg.norm(source(W@np.kron(E,wrong)@W.conj().T)-H[3,1]*E)>0.01
    E=np.outer(np.eye(4)[0],np.eye(4)[1]);check(source(np.kron(E,sigma)),E);assert abs(H[1,0]-1)>0.5
    prod=np.kron(np.diag(p),sigma);assert np.linalg.norm(W@prod@W.conj().T-prod)>0.01
print(f'{count} numerical equality checks PASS; max residual {mx:.3e}; 3 each wrong-probe, identity-target and nonstationary-product controls PASS; noncontrolled complement PASS')
