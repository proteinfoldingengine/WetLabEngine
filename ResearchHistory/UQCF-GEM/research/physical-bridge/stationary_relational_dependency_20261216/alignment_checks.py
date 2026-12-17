"""Single-state alignment test. Distinct eigenvalues label whole eigenspaces.
No measurement, temporal order, or purity constraint is used.
"""
import numpy as np
from block_checks import logical, maps, adj, tensor, comm, a, b, r, q, p

TOL, SEED = 1e-10, 2026121705
rng = np.random.default_rng(SEED)
err = []


def need(value, label):
    if not value:
        raise AssertionError(label)


def check(x,y,label):
    residual = np.max(abs(np.asarray(x)-y))
    need(residual < TOL,(label,residual))
    err.append(residual)


def reductions(H):
    A = H.reshape(H.shape[:-2]+(2,2,2,2))
    return np.trace(A,axis1=-3,axis2=-1),np.trace(A,axis1=-4,axis2=-2)


def flags(M, A, B):
    eig, U = np.linalg.eigh(M)
    # Only collapse coincident eigenvalues in these deterministic fixtures.
    div = np.flatnonzero(np.diff(eig)>1e-12)+1
    blocks = np.split(np.arange(len(eig)),div)
    values = np.array([np.mean(eig[sl]) for sl in blocks])
    P = np.stack([U[:,sl]@adj(U[:,sl]) for sl in blocks])
    RA,RB = reductions(P)
    for R,m in [(RA,A),(RB,B)]:
        X = R@m-m@R
        check(X.sum(0),0,'zeroth moment')
        check(np.einsum('i,ijk->jk',values,X),0,'first moment')
    sizes = np.array([comm(RA,A),comm(RB,B)])
    counts = (sizes>1e-11).sum(axis=1)
    occupied = (sizes[:,values>1e-12]>1e-11).sum(axis=1)
    return counts,occupied,len(values)


def check_group(M, expected=None):
    A,B = reductions(M)
    check(A,np.diag([b,a]),'group A')
    check(B,np.diag([a,b]),'group B')
    need(np.linalg.eigvalsh(M)[0]>-TOL,'state positive')
    c,h,n = flags(M,A,B)
    if expected is not None:
        check(c,expected,'projector counts')
    need((np.max(c)>0)==(np.linalg.norm(M[np.ix_([0,3],[1,2])])>TOL),'global iff')
    need(np.all((c==0)|(c>=3)) and np.all((c==0)|(h>=2)),'count bound')
    R = sum(V@M@adj(V) for V in maps)
    X = np.concatenate([M[None],R])
    A,B = reductions(X)
    A2,B2 = reductions(X@X)
    dr = np.abs(A[:,0,0]-A[:,1,1])
    ds = np.abs(B[:,0,0]-B[:,1,1])
    left,right = comm(A,A2),comm(B,B2)
    check(left, 2*dr*ds*abs(X[:,0,2]),'left diagnostic')
    check(right,2*dr*ds*abs(X[:,0,1]),'right diagnostic')
    C = X[:,[0,3]][:,:,[1,2]]
    trace_norm = np.linalg.svd(C,compute_uv=False).sum(axis=1)
    check(np.maximum(left,right),dr*ds*trace_norm,'exact norm')
    need(np.all((left>1e-11)==(left[0]>1e-11)),'second moment A all sites')
    need(np.all((right>1e-11)==(right[0]>1e-11)),'second moment B all sites')
    U = tensor(*[np.linalg.qr(rng.normal(size=(len(X),2,2))
                             +1j*rng.normal(size=(len(X),2,2)))[0] for _ in range(2)])
    Y = U@X@adj(U)
    V,W = reductions(Y)
    V2,W2 = reductions(Y@Y)
    check(comm(V,V2),left,'left rotation')
    check(comm(W,W2),right,'right rotation')
    return c,h,n,R


def all_rays():
    # All four eigenspaces down to the smallest positive eigenvalue.
    v = np.array([1.,1.,1.,-1.])/2
    cases = [logical(.04,w=.01,M=.003),logical(.06,L=.01),
             logical(.04,L=.003,M=.003),
             r*np.diag([0.,1.,0.,0.])+2*a*np.outer(v,v)]
    for i in range(16):
        z,w,L,M = .005*(rng.normal(size=4)+1j*rng.normal(size=4))
        cases.append(logical(.06,z,w,L,M))
    minima = []
    for H in cases:
        need(np.linalg.eigvalsh(H).min()>-TOL, "valid global")
        T = sum(V@H@adj(V) for V in maps)
        A,B = reductions(T)
        eigen, U = np.linalg.eigh(T)
        J = U.transpose(0,2,1)
        V = J[:,:,:,None]*J.conj()[:,:,None,:]
        RA,RB = reductions(V)
        x,y = comm(RA,A[:,None]),comm(RB,B[:,None])
        m = np.maximum(x,y)
        minima.append([np.min(np.diff(eigen,axis=1)),np.min(m)])
        need(np.all(m>1e-11),"each ray incompatible on at least one side")
        need(np.all(np.diff(eigen,axis=1)>1e-11),"simple spectrum")
    print(f"20 additional states, {len(cases)*len(p)*4} cross-pair rays, all mismatched on at least one side")
    gap,witness = np.min(minima,axis=0)
    print(f"least sampled eigenvalue gap {gap:.6g} | least sampled maximum mismatch {witness:.6g}")


def main():
    print(f'seed={SEED}, tolerance={TOL:g}')
    v = np.array([1.,1.,1.,-1.])/2
    for s in (a/4,0.):
        M = s*np.eye(4)+r*np.diag([0.,1.,0.,0.])+(2*a-4*s)*np.outer(v,v)
        c,h,n,_ = check_group(M,[3,3])
        need(n==3 and np.all(h==(3 if s else 2)),'zero eigenspace convention')
        print(f's={s:.9f} | distinct eigenvalues {n}, mismatches {c.tolist()}, positive {h.tolist()}')
    # Repeated positive and zero eigenvalues in a sector-diagonal state.
    check_group(logical(0,0,np.sqrt(a*b)),[0,0])
    check_group(logical(a*b),[0,0])
    # Identical marginals, spectrum and sector weights, but different alignment.
    d = a/2
    pair = [logical(d,.01,.01),logical(d,L=.01)]
    check(np.linalg.eigvalsh(pair[0]),np.linalg.eigvalsh(pair[1]),'same spectrum')
    for M in pair:
        c,h,n,_ = check_group(M)
        print(f'matched spectrum and weights | mismatches {c.tolist()}')
    # Whole-group cancellation is lifted on all cross pairs on the other side.
    M = logical(.04,w=.01,M=.003)
    c,h,n,R = check_group(M,[4,0])
    counts = np.array([flags(T,*reductions(T))[0] for T in R])
    need(np.all(counts>=3),'both sides active on site pairs')
    print(f'one-sided example | whole {c.tolist()}, both sides mismatched on {len(counts)} pairs')
    for i in range(24):
        z,w,L,M = .001*(rng.normal(size=4)+1j*rng.normal(size=4))
        check_group(logical(.06,z,w,L,M))
    print('31 group states and 8432 cross reductions checked for both moment identities and basis rotations')
    all_rays()
    print(f'maximum residual {max(err):.3g}')
    print('PASS')


if __name__ == '__main__':
    main()
