import numpy as np
from itertools import product
count=0
maxerr=0.
def check(a,b):
    global count,maxerr
    e=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
    assert e<1e-10,e
    count+=1;maxerr=max(maxerr,e)
def unitary(n):
    x=np.roll(np.eye(n),1,axis=0)
    z=np.diag(np.exp(2j*np.pi*np.arange(n)/n))
    return [np.linalg.matrix_power(x,i)@np.linalg.matrix_power(z,j) for i,j in product(range(n),repeat=2)]
def formula(M,n):
    k=4*n; out=np.zeros_like(M,dtype=complex)
    for s in range(2):
        b=M[s*k:(s+1)*k,s*k:(s+1)*k].reshape(4,n,4,n)
        out[(1-s)*k:(2-s)*k,(1-s)*k:(2-s)*k]=np.kron(np.trace(b,axis1=1,axis2=3),np.eye(n)/n)
    return out
rng=np.random.default_rng(840)
for n in range(1,5):
    k=4*n; d=2*k; I=np.eye(k); O=np.zeros((k,k)); F=np.block([[O,I],[I,O]])
    U=[]
    for w in unitary(n):
        v=np.kron(np.eye(4),w)
        for sign in (1,-1): U.append(np.block([[O,v],[sign*v,O]]))
    def channel(M): return sum(u@M@u.conj().T for u in U)/len(U)
    for u in U: check(u.conj().T@u,np.eye(d))
    for i,j in product(range(d),repeat=2):
        M=np.zeros((d,d),complex); M[i,j]=1
        check(channel(M),formula(M,n))
    vec=np.column_stack([u.ravel()/np.sqrt(len(U)) for u in U]); check(vec.conj().T@vec, (d/len(U))*np.eye(len(U)))
    assert np.linalg.matrix_rank(vec,tol=1e-9)==2*n*n
    X=np.array([[0,1],[1,0]]); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1,-1]); S=[np.eye(2),X,Y,Z]
    a,b=.8,.2; c=np.sqrt(a*b)
    rho=np.kron(np.eye(2),np.kron(np.diag([a,a,b,b]),np.eye(n)))/(4*n)
    check(channel(rho),rho)
    for j,T in enumerate(S):
        P=[]
        for s in (1,-1):
            V=T if j==0 else s*T
            P.append(np.kron(np.block([[a*np.eye(2),c*V],[c*V,b*np.eye(2)]]),np.eye(n)))
        p=np.block([[P[0],O],[O,P[1]]]); check(p@p,p); check(channel(p),F@p@F)
        if j: assert np.linalg.norm(p-F@p@F)>1
    # Full independent stabilizers, random relabeling and off-diagonal witness.
    for _ in range(4):
        w=[]
        for s in range(2): w.append(np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0])
        G=np.block([[np.kron(np.eye(4),w[0]),O],[O,np.kron(np.eye(4),w[1])]])
        M=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)); check(channel(G@M@G.conj().T),G@channel(M)@G.conj().T)
        R=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
        check(sum((R@u@R.conj().T)@(R@M@R.conj().T)@(R@u@R.conj().T).conj().T for u in U)/len(U),R@formula(M,n)@R.conj().T)
    e=np.eye(d); vp=(e[:,0]+e[:,k])/np.sqrt(2); vm=(e[:,0]-e[:,k])/np.sqrt(2)
    p=np.outer(vp,vp); q=np.outer(vm,vm); check(channel(p),channel(q)); check(np.trace(channel(p)@channel(p)),1/(2*n)); check(np.trace(p@q),0)
    check(F@p@F@F@p@F,F@p@F); assert np.linalg.norm(F@(p-q)@F)>1
    print(f'n={n} matrix_units={d*d} rank={2*n*n} output_purity=1/{2*n}')
print(f'array_assertions={count}; max_residual={maxerr:.3e}')
