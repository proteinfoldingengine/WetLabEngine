"""Independent coordinate construction. Synthetic checks, not physical samples."""
import numpy as np
rng=np.random.default_rng(2719)
r,a,b=31/36,np.sqrt(530)/24,np.sqrt(3490)/72
t=np.arctan(1/136)
def gram(x,y):
    g=np.array([[1,r,a,b],[r,1,b,a],[a,b,1,r],[b,a,r,1]],complex)
    for i,j,u in [(1,2,t),(1,3,x),(2,3,y)]:
        g[i,j]*=np.exp(1j*u)
        g[j,i]=g[i,j].conjugate()
    return g
def compress(g):
    e,V=np.linalg.eigh(g)
    X=np.sqrt(np.maximum(e,0))[:,None]*V.conj().T
    Z=rng.normal(size=(9,4))+1j*rng.normal(size=(9,4))
    X=np.linalg.qr(Z)[0]@X*np.exp(2j*np.pi*rng.random(4))
    p=X[:,0];q=X[:,3]*np.exp(-1j*np.angle(np.vdot(p,X[:,3])))
    F=np.column_stack([p,(q-b*p)/np.sqrt(1-b*b)])
    J=F.conj().T@X[:,1:3]
    return np.array([np.outer(c,c.conj()) for c in J.T])
samples=[]
for x,y in rng.uniform(-.03,.03,(4000,2)):
    g=gram(x,y)
    if np.linalg.eigvalsh(g)[0]<=0:continue
    C=compress(g)
    deficit=2*b*(2*a*r-(C.sum(axis=0)@np.array([b,np.sqrt(1-b*b)]))[0].real)
    assert deficit>3.468e-9
    samples.append(C)
assert len(samples)>10
ds=[max(np.linalg.norm(U-V.conj(),ord='nuc')/2 for U,V in zip(C,D)) for C,D in zip(samples,samples[::-1])]
assert min(ds)>.00016396
print(len(samples),'cross-comparisons, observed minimum',min(ds))
lo,hi=t,np.pi
for _ in range(60):
    mid=(lo+hi)/2
    if np.linalg.det(gram(mid,-mid)).real>0:lo=mid
    else:hi=mid
g=gram(lo,-lo)
assert np.linalg.matrix_rank(g,tol=1e-10)==3
assert np.max(abs(compress(g).sum(axis=0)-compress(g.conj()).sum(axis=0)))<1e-11
print('rank-three sign cancellation at',lo)
