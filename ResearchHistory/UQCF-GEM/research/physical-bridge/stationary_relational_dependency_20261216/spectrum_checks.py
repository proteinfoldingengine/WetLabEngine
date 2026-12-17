"""SPECTRA.md and SECTORS.md. Reproducible tests, Python and NumPy."""
import numpy as np
from itertools import combinations
from math import sqrt

SEED, TOL = 2026121704, 1e-10
rng = np.random.default_rng(SEED)
a,b,r = 8/67,59/67,51/67
alpha,beta = np.diag([b,a]),np.diag([a,b])
pi = np.kron(alpha,beta)
YY = np.kron(*[np.array([[0,-1j],[1j,0]])]*2)
Z = np.diag([1,-1])
W = np.kron(Z,Z)
X = np.array([[0,1],[1,0]])
K = np.diag([0,1,-1,0])
e0,e1,e2,e3 = np.eye(4)
B = np.stack([e0-e3,1j*(e0+e3),e1+e2,1j*(e1-e2)],axis=1)/sqrt(2)
errors = []


def need(condition, context):
    if not condition:
        raise AssertionError(context)


def check(x, y, context):
    e = np.max(abs(np.asarray(x)-y))
    need(np.isfinite(e) and e < TOL,(context,e))
    errors.append(e)


def adj(x):
    return x.conj().T


def spectrum(M):
    return np.linalg.eigvalsh(M)[::-1]


def norm_C(M):
    return np.linalg.norm(M[np.ix_([0,3],[1,2])])


def validate(M, lam):
    check(adj(M),M,"Hermitian")
    need(lam[-1] > -TOL,"positive")
    check(spectrum(M),lam,"spectrum")
    T = M.reshape(2,2,2,2)
    check(np.trace(T,axis1=1,axis2=3),alpha,"left")
    check(np.trace(T,axis1=0,axis2=2),beta,"right")
    check(M-YY@M.conj()@YY,r*K,"spin flip")


def zero(lam):
    x,y,z,t = lam
    need(x-t>=r-TOL,"width")
    d = (y+z)/2
    A = np.diag([d,b-d,a-d,d])
    A[0,3] = A[3,0] = (y-z)/2
    A[1,2] = A[2,1] = sqrt(max(0,(x-t)**2-r*r))/2
    validate(A,lam)
    check(norm_C(A),0,"no connecting coherence")
    return A


def nonzero(lam):
    # Use three distinct eigenvalues. Interpolate positive probabilities
    # until their eigenvalue variance is exactly the target numerically.
    top = lam[0]
    bot = lam[3]
    j = next(i for i in (1,2) if top>lam[i]>bot)
    D = np.diag(lam)
    def choice(t):
        weights = np.zeros(4)
        weights[[0,j,3]] = [t,mid,1-mid-t]
        v = np.sqrt(weights)
        w = D@v-(v@D@v)*v
        return v,w
    mid = .125
    for _ in range(70):
        if np.linalg.norm(choice(0)[1]) < r/2 < np.linalg.norm(choice((1-mid)/2)[1]):
            break
        mid /= 2
    else:
        raise AssertionError("variance bracket")
    lo,hi = 0.,(1-mid)/2
    for _ in range(70):
        t = (lo+hi)/2
        if np.linalg.norm(choice(t)[1]) < r/2:
            lo = t
        else:
            hi = t
    v,w = choice((lo+hi)/2)
    check(np.linalg.norm(w),r/2,"variance")
    w /= np.linalg.norm(w)
    R = np.linalg.svd(np.stack([v,w]),full_matrices=True)[2][2:]
    O = np.vstack([R,v,w])
    check(O@O.T,np.eye(4),"real basis")
    U = np.eye(4)+(1j-1)*np.outer(v,v)
    V = B@O@U
    A = V@D@adj(V)
    validate(A,lam)
    need(norm_C(A)>1e-8,"nonzero C")
    return A


def check_block_copy(M):
    # No evolution. Compare matrix entries on each of the two sectors.
    T = (M + W@M@W)/2
    validate(T,spectrum(T))
    for j in ([0,3],[1,2]):
        idx = np.ix_(j,j)
        check(T[idx],M[idx],"unchanged internal sector")
    check(norm_C(T),0,"no cross block")


def fixed_d():
    eps = .01
    M = pi+eps*np.kron(Z,X)
    lam = spectrum(M)
    validate(M,lam)
    zero(lam)
    distances = [abs(lam[i]+lam[j]-2*a*b) for i,j in combinations(range(4),2)]
    need(min(distances)>1e-5,"no equal sector weight")
    d = a/2
    N = np.diag([d,b-d,a-d,d])+eps*np.kron(Z,X)
    T = np.diag([d,b-d,a-d,d])+eps*np.kron(X,X)
    validate(N,spectrum(T))
    validate(T,spectrum(N))
    check(norm_C(T),0,"equal d, zero coherence")
    check(N.diagonal(),T.diagonal(),"equal d")
    check(norm_C(N),sqrt(2)*eps,"equal d, rank-two coherence")
    print(f"Matched d example | C Frobenius norms {norm_C(N):.10f} and 0")
    print(f"Product perturbation | least sum mismatch at fixed d {min(distances):.10f}")


def main():
    check(YY@B.conj(), B, "spin-flip basis")
    check(adj(B)@B,np.eye(4),"orthonormal")
    print(f"seed={SEED} tolerance={TOL:g}")
    scales = np.diag(1/np.sqrt(np.diag(pi)))
    basis = [np.kron(u,v) for u in (X,Z,np.array([[0,-1j],[1j,0]]))
             for v in (X,Z,np.array([[0,-1j],[1j,0]]))]
    for i in range(256):
        H = np.tensordot(rng.normal(size=9),basis,axes=1)
        s = 1 if i%2 else rng.uniform(.1,.95)
        M = pi-s*H/np.linalg.eigvalsh(scales@H@scales)[0]
        lam = spectrum(M)
        validate(M,lam)
        check_block_copy(M)
        zero(lam)
    print("256 general complex states | fixed blocks and fixed spectra checked separately")
    for i in range(256):
        small = rng.dirichlet([1.,1.,1.]) * rng.uniform(.04,.115)
        lam = np.sort(np.r_[1-small.sum(),small])[::-1]
        zero(lam)
        nonzero(lam)
    examples = [[.9,.1,0,0],[.91,.035,.035,.02],[.9,.05,.025,.025]]
    for lam in examples:
        zero(lam)
        nonzero(lam)
    print("259 spectra admitting both outcomes | including three distinct eigenvalues")
    for lam in [[1,0,0,0],[.88,.04,.04,.04],[b,a,0,0],[r,a,a,0]]:
        zero(lam)
    print("Width and repeated-spectrum boundary controls pass")
    fixed_d()
    print(f"Maximum residual {max(errors):.3g}")
    print("PASS")


if __name__ == "__main__":
    main()
