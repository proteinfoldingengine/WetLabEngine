import numpy as np
rng=np.random.default_rng(841)
I2=np.eye(2); X=np.array([[0,1],[1,0]]); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1,-1])
checks=0; residual=0.; cases=0; trials=0
def ck(x,y):
    global checks,residual
    e=float(np.max(np.abs(np.asarray(x)-np.asarray(y))))
    assert e<1e-10,e
    checks+=1; residual=max(residual,e)
def haar(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def bd(*blocks):
    sizes=[len(b) for b in blocks]; out=np.zeros((sum(sizes),sum(sizes)),complex); k=0
    for b in blocks: out[k:k+len(b),k:k+len(b)]=b; k+=len(b)
    return out
for n in range(1,5):
    I=np.eye(2*n); E=np.diag([1]*n+[0]*n); J=np.diag([0]*n+[1]*n)
    for k in range(n+1):
        for r in (3/5,7/25):
            a,b=(1+r)/2,(1-r)/2; c=np.sqrt(a*b)
            for rotated in (False,True):
                cases+=1
                L,M=(haar(n),haar(n)) if rotated else (np.eye(n),np.eye(n))
                G=bd(L,M); C=L@np.diag([j+1 for j in range(k)]+[0]*(n-k))@M.conj().T
                P=np.diag([1]*k+[0]*(n-k)); N=np.eye(n)-P; O=np.zeros((n,n))
                V=L@P@M.conj().T; S=np.block([[O,V],[V.conj().T,O]])
                H=np.block([[O,C],[C.conj().T,O]])
                Np=bd(L@N@L.conj().T,O); Nm=bd(O,M@N@M.conj().T); K=Np+Nm
                ck(S@S,I-K); ck(S@H,H@S); ck(np.linalg.matrix_rank(C,tol=1e-9),k)
                A=np.kron(I2,S-K); B=np.kron(I2,S+K)
                chi=np.kron(I2,E); minus=np.kron(I2,J); m=4*n
                T=[np.eye(m)]+[np.kron(p,E-J) for p in (X,Y,Z)]; W=[T[0]]+[-t for t in T[1:]]
                rho=bd(a*np.eye(m),b*np.eye(m))/m
                def marker(t): return np.block([[a*np.eye(m),c*t],[c*t.conj().T,b*np.eye(m)]])
                def evaluate(A,B):
                    U=bd(A,B); ck(U@U.conj().T,np.eye(2*m)); ck(U@rho@U.conj().T,rho)
                    ck(U.conj().T@(U@marker(T[1])@U.conj().T)@U,marker(T[1]))
                    q=sum(np.linalg.norm(chi@D@minus,'fro')**2+np.linalg.norm(minus@D@chi,'fro')**2 for D in (A,B))/(2*m)
                    d=sum(np.linalg.norm(A@t@B.conj().T-w,'fro')**2 for t,w in zip(T,W))/(4*m)
                    assert q<=k/n+1e-10 and d>=1-q-1e-10
                    return q,d
                q,d=evaluate(A,B); ck(q,k/n); ck(d,1-k/n)
                R=bd(np.kron(I2,H),np.kron(I2,H)); U=bd(A,B); ck(U@R@U.conj().T,R)
                # Stabilizer: common phases on distinct nonzero singular pairs; independent kernel rotations.
                for _ in range(3):
                    phases=np.diag(np.exp(1j*rng.uniform(-np.pi,np.pi,k)))
                    g1=bd(phases,haar(n-k)) if n>k else phases
                    g2=bd(phases,haar(n-k)) if n>k else phases
                    g=bd(L@g1@L.conj().T,M@g2@M.conj().T); g=np.kron(I2,g); g=bd(g,g)
                    ck(g@R@g.conj().T,R); ck(g@U@ g.conj().T,U)
                # Arbitrary unitary preserving each unmatched subspace, a larger class than covariant ones.
                # Generate in chirality-coordinate ordering, then rotate back.
                matched=[i for i in range(m) if i%n<k]; up=[i for i in range(m) if i%n>=k and i%(2*n)<n]; down=[i for i in range(m) if i%n>=k and i%(2*n)>=n]
                def allowed():
                    D=np.zeros((m,m),complex)
                    for ix in (matched,up,down):
                        if ix: D[np.ix_(ix,ix)]=haar(len(ix))
                    g=np.kron(I2,G); return g@D@g.conj().T
                for _ in range(3): evaluate(allowed(),allowed()); trials+=1
                # Identity preserves state, source and all fixed static words, but misses the target.
                q0,d0=evaluate(np.eye(m),np.eye(m)); ck(q0,0); ck(d0,3)
                # Same fixed labeled matrices as the comparison target; no history is encoded by the word.
                source=[marker(t) for t in T]; target=[marker(w) for w in W]
                static=[v.copy() for v in source+target+[R]]
                actual=source+target+[R]
                for ix in ((1,8,6),(0,4,2,7),(8,3,8,5)):
                    def word(seq):
                        out=rho.copy()
                        for i in ix: out=out@seq[i]
                        return np.trace(out)
                    ck(word(static),word(actual))
                if k==n:
                    for p,w in zip(source,target): ck(U@p@U.conj().T,w)
                # Full swap (in the original coordinates) violates kernel-phase covariance when deficient.
                F=np.kron(I2,G@np.block([[O,np.eye(n)],[np.eye(n),O]])@G.conj().T)
                phase=np.kron(I2,I+(1j-1)*Np)
                if k<n:
                    assert np.linalg.norm(F@phase-phase@F)>1
                    checks+=1
print(f'cases={cases} trials={trials} assertions={checks} max_residual={residual:.3e}')
