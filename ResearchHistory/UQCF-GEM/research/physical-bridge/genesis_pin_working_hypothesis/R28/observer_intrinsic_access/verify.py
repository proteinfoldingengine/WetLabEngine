import numpy as np
TOL=1e-10
rng=np.random.default_rng(20261225)
counts=dict(pairs=0,algebra=0,center=0,symmetric=0,spectral=0,stationary=0)
def close(a,b):
    assert np.max(np.abs(np.asarray(a)-np.asarray(b)))<TOL
for d in (2,3,4,5,9):
    I=np.eye(d,dtype=complex)
    for c,s in ((1,0),(0,1),(3/5,4/5),(5/13,12/13),(12/13,5/13)):
        for phase in (1,1j,(3+4j)/5):
            G=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
            U=np.linalg.qr(G)[0]; u=U[:,0]; v=c*u+s*phase*U[:,1]
            P=np.outer(u,u.conj()); Q=np.outer(v,v.conj())
            A=(I-P)/(d-1); B=(I-Q)/(d-1); H=A-B
            counts['pairs']+=1
            words=[I,P,Q,P@Q,Q@P]
            rank=np.linalg.matrix_rank(np.stack([w.ravel() for w in words],axis=1),tol=TOL)
            expected=2 if s==0 else (2 if d==2 else 3) if c==0 else (4 if d==2 else 5)
            assert rank==expected; counts['algebra']+=1
            Z=P if s==0 else U[:,:2]@U[:,:2].conj().T
            close(np.trace(Z@H),0); close(np.trace((I-Z)@H),0)
            # In the orthogonal case the individual projections are central but informative.
            if c==0: close(abs(np.trace(P@H)),1/(d-1))
            counts['center']+=1
            W=I if s==0 else I-2*np.outer(u-v,(u-v).conj())/np.vdot(u-v,u-v)
            close(W@A@W.conj().T,B); close(W@W,I)
            M=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)); M=M@M.conj().T; M/=np.linalg.norm(M,2)
            E=(M+W@M@W.conj().T)/2
            close(np.trace(E@H),0); counts['symmetric']+=1
            vals,vecs=np.linalg.eigh(H)
            Ep=vecs[:,vals>TOL]@vecs[:,vals>TOL].conj().T
            Em=vecs[:,vals<-TOL]@vecs[:,vals<-TOL].conj().T
            E0=I-Ep-Em
            close(np.trace(Ep@H),s/(d-1)); close(np.trace(Em@H),-s/(d-1))
            close(W@Ep@W.conj().T,Em); close(np.trace(E0@H),0)
            close(np.sum(abs(vals))/2,s/(d-1)); counts['spectral']+=1
            close(I@A@I,A); close(I@B@I,B)
            close(np.linalg.eigvalsh(A),np.linalg.eigvalsh(B)); counts['stationary']+=1
print(counts)
print('All checks passed; author numerical replay only.')
