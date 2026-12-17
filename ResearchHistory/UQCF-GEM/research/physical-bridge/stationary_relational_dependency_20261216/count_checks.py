"""Directional eigenspace counts on two occupied group supports. Python + NumPy.

Each distinct eigenvalue gets one projector. Local reductions use projector
divided by its rank. Positive-only counts are separate from the full test.
"""
import numpy as np

SEED, TOL, GROUP = 2026121706, 1e-10, 1e-12
rng = np.random.default_rng(SEED)
a, b, r = 8/67, 59/67, 51/67
A, B = np.diag([b, a]), np.diag([a, b])
X, Y, Z = np.array([[0., 1.], [1., 0.]]), np.array([[0., -1j], [1j, 0.]]), np.diag([1., -1.])
pi = np.kron(A, B)
errors = []


def require(ok, label):
    if not ok:
        raise AssertionError(label)


def check(x, y, label):
    e = np.max(abs(np.asarray(x)-y))
    errors.append(e)
    require(e < TOL, (label,e))


def local(H):
    T = H.reshape(2,2,2,2)
    return np.array([T.trace(axis1=1,axis2=3), T.trace(axis1=0,axis2=2)])


def analyze(rho, matched):
    check(rho,rho.conj().T,"Hermitian")
    vals,V = np.linalg.eigh(rho)
    require(vals[0] > -GROUP,"positivity")
    check(vals.sum(),1.,"trace")
    roots,U = np.linalg.eigh(local(rho))
    require(np.all(np.diff(roots,axis=1)>TOL),"local directions")
    if matched:
        check(roots,[[a,b],[a,b]],"matched local spectra")
    # Recover parity subspaces intrinsically, up to exchanging the two.
    R = np.kron(*U)
    C = (R.conj().T@rho@R)[np.ix_([0,3],[1,2])]
    groups = np.split(np.arange(4),np.where(np.diff(vals)>GROUP)[0]+1)
    lam = np.array([vals[g].mean() for g in groups])
    P = np.array([V[:,g]@V[:,g].conj().T for g in groups])
    check(P.sum(0),np.eye(4),"completeness")
    check(np.einsum('i,ijk->jk',lam,P),rho,"spectral resolution")
    reduced = np.array([local(E/len(g)) for E,g in zip(P,groups)])
    gap = np.diff(np.linalg.eigvalsh(reduced),axis=2)[:,:,0]
    mismatch = np.linalg.norm(reduced@local(rho)-local(rho)@reduced,axis=(2,3))
    active, tilted = gap>TOL, mismatch>TOL
    totals = active.sum(0)
    positive = active[lam>GROUP].sum(0)
    require(tilted.any()==(np.linalg.norm(C)>TOL),"alignment versus coherence")
    require(np.all((tilted.sum(0)==0)|(tilted.sum(0)>=3)),"same-side lower bound")
    if matched:
        require(totals[0]==totals[1] and 2<=totals[0]<=4,"direction counts")
        require((totals[0]>=3)==tilted.any(),"threshold")
        if tilted.any():
            require(np.array_equal(active.any(1),tilted.any(1)),"directional levels tilt")
    counts = (len(lam),tuple(totals),tuple(positive),tuple(tilted.sum(0)))
    return counts, np.r_[lam,gap.ravel(),mismatch.ravel(),np.linalg.svd(C,compute_uv=False)]


def run(R, name="", expected=None, matched=True):
    counts, diagnostics = analyze(R,matched)
    def basis():
        return np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
    U = np.kron(basis(),basis())
    again, rotated = analyze(U@R@U.conj().T,matched)
    require(counts==again,"rotated counts")
    check(diagnostics,rotated,"rotated invariants")
    if expected:
        require(counts==expected,(name,counts))
    if name:
        print(f"{name:23} {counts[0]}    "+"   ".join(f"{x}/{y}" for x,y in counts[1:]))
    return int(counts[1][0])


def main():
    print(f"seed={SEED} tolerance={TOL:g} eigenvalue grouping={GROUP:g}")
    print("Example                 k    dirs   pos    tilt  (A/B)")
    zero,two,three,four = (0,0),(2,2),(3,3),(4,4)
    D = np.diag([a/2,b-a/2,a/2,a/2])
    R,S = [D+.01*np.kron(M,X) for M in (X,Z)]
    check(np.linalg.eigvalsh(R),np.linalg.eigvalsh(S),"same spectrum")
    check(local(R),local(S),"same marginals")
    check(np.diag(R),np.diag(S),"same diagonal")
    run(R,"matched XX",(4,two,two,zero))
    run(S,"matched ZX",(4,four,four,(0,4)))
    run(pi,"product",(3,two,two,zero))
    u = np.array([0.,np.sqrt(b),np.sqrt(a),0.])
    run(np.outer(u,u),"pure and kernel",(2,two,(1,1),zero))
    run(np.diag([0.,b,a,0.]),"two positive aligned",(3,two,two,zero))
    v = np.array([1.,1.,1.,-1.])/2
    for s in (0.,a/4):
        R = s*np.eye(4)+r*np.diag([0,1,0,0])+(2*a-4*s)*np.outer(v,v)
        run(R,"three levels "+("rank 2" if s==0 else "rank 4"),
            (3,three,two if s==0 else three,three))
    run(D+.002*(np.kron(Z,X)+np.kron(X,Z)),"four levels, three dirs",(4,three,three,three))
    R = np.diag([.50,.20,.18,.12])
    R[0,3]=R[3,0]=.08
    R[1,2]=R[2,1]=.06
    run(R,"unequal spectra",(4,four,four,zero),matched=False)
    run(np.diag([.50,.20,.18,.12]),"unequal diagonal",(4,four,four,zero),matched=False)
    W = np.diag(1/np.sqrt(pi.diagonal()))
    for aligned in (True,False):
        basis = [np.kron(P,Q) for P in (X,Y,Z) for Q in (X,Y,Z)
                 if not aligned or (P is Z)==(Q is Z)]
        for _ in range(128):
            H = np.einsum('i,ijk->jk',rng.normal(size=len(basis)),basis)
            R = pi-rng.uniform(.25,.85)*H/np.linalg.eigvalsh(W@H@W)[0]
            require(np.linalg.eigvalsh(R)[0]>TOL,"strictly positive")
            check(local(R),np.array([A,B]),"group states")
            require(run(R)==(2 if aligned else 4),"random sample count")
    print("256 full-rank random states, 128 aligned and 128 unrestricted")
    print("Independent local basis changes verified for all 266 cases")
    print(f"Maximum residual {max(errors):.3g}")
    print("PASS")


if __name__ == "__main__":
    main()
