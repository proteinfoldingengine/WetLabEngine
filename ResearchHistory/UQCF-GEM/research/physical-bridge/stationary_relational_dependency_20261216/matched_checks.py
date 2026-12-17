"""DIRECTIONS.md. Exact polynomial check and deterministic finite controls.
Run with count_checks.py in this directory, Python 3, NumPy and SymPy.
"""
from itertools import combinations
import numpy as np
import sympy as sp
from count_checks import X, Z, local, analyze

TOL = 1e-9
residuals = []


def require(ok, label):
    if not ok:
        raise AssertionError(label)


def compare(x,y,label):
    err = np.max(np.abs(np.asarray(x) - y))
    require(np.isfinite(err) and err < TOL,(label,err))
    residuals.append(err)


def exact():
    x,h,r,e,l = sp.symbols("x h r e l", positive=True)
    t = sp.diag(0,r,0,0)
    z = sp.diag(1,-1)
    u = sp.Matrix([[0,1],[1,0]])
    xx,zx,xz = (sp.kronecker_product(i,j) for i,j in [(u,u),(z,u),(u,z)])
    target = (x*x-h*(r+h))*(x+h)*(x-r-h)
    for label,M in [(2,t+e*xx),(3,t-h*xx+l*(zx+xz)),(4,t+e*zx)]:
        f = sp.expand((x*sp.eye(4)-M).det()-target)
        f = sp.expand(f.subs({e**2:h*(r+h),l**2:r*h/2}))
        require(f==0, ("exact characteristic polynomial",label,f))
    print("Exact common characteristic polynomial: PASS")


def norm1(H):
    return np.linalg.svd(H,compute_uv=False).sum()


def quantities(R):
    # Use full eigenspaces. Include the kernel, once, if present.
    e,U = np.linalg.eigh(R)
    bands = np.split(np.arange(4),np.flatnonzero(np.diff(e)>1e-12)+1)
    roots = np.array([e[s].mean() for s in bands])
    V = np.stack([U[:,s]@U[:,s].conj().T for s in bands])
    gaps = np.stack([np.diff(np.linalg.eigvalsh(local(P)),axis=1)[:,0] for P in V])
    sizes = np.array(list(map(len,bands)))
    compare(gaps[:,0],gaps[:,1],"unnormalized local gap symmetry")
    strength = gaps[:,0]
    m = np.sort(np.r_[strength/sizes,0.,0.])[-3]
    gamma = np.diff(roots).min()
    C = R[np.ix_([0,3],[1,2])]
    require(np.linalg.norm(C)+TOL >= gamma*m/2,"gap robustness")
    gap = np.diff(np.linalg.eigvalsh(local(R)[0]))[0]
    n = (strength>TOL).sum()
    weak = (strength>TOL)&(strength<gap-TOL)&(roots>TOL)
    positives = np.sum((strength>TOL)&(roots>TOL))
    if weak.sum()>=2:
        require(positives>=3,"two weak positive levels")
    for i,j in combinations(range(len(roots)),2):
        if abs(strength[i]-strength[j])>TOL and min(strength[i],strength[j])>TOL:
            require(n>=3,"unequal positive gaps")
    for i,g in enumerate(strength):
        if TOL < g < gap-TOL:
            require(n>=3,"weak directional level")
            for j in range(len(roots)):
                if i!=j:
                    require(np.delete(strength,[i,j]).sum()+TOL >= gap-g, "gap remainder")
            kernel = strength[0] if abs(roots[0])<TOL else 0.
            if roots[i]>TOL and g+kernel <= gap:
                require(np.sum((strength>TOL)&(roots>TOL))>=3,"positive witness")
    if n==2:
        i,j = np.where(strength>TOL)[0]
        compare(strength[i],strength[j],"two-level balance")
        compare(strength[i]*abs(roots[i]-roots[j]),gap,"two-level marginal gap")
    return int(n),strength,roots


def triple(a,e,verbose=False):
    b = 1-a
    d,r = a/2,b-a
    h = 2*e*e/(r+np.hypot(r,2*e))
    l = np.sqrt(r*h/2)
    D = np.diag([d,d+r,d,d])
    W = np.kron(Z,Z)
    XX,ZX,XZ = np.kron(X,X),np.kron(Z,X),np.kron(X,Z)
    lam = np.array([d-e,d-h,d+e,d+r+h])
    require(0<h<e<d,"ordered spectrum")
    states = [D+e*XX,D-h*XX+l*(ZX+XZ),D+e*ZX]
    if verbose:
        print("Common eigenvalues",np.array2string(lam,precision=12))
    for count,S in enumerate(states,2):
        compare(np.linalg.eigvalsh(S),lam,"matched spectrum")
        compare(S.diagonal(),D.diagonal(),"matched diagonal")
        compare(local(S),local(D),"matched marginals")
        N,gaps,_ = quantities(S)
        # Check the side-specific mismatch counts, including both sides
        # in the three-direction case. Here every level is simple.
        full_counts,_ = analyze(S,False)
        expected = {2:(0,0), 3:(3,3), 4:(0,4)}[count]
        require(full_counts[3]==expected,("mismatches",a,e,count,full_counts))
        require(full_counts[1]==(N,N),"normalization-independent count")
        require(N==count,("N",a,e,count,N))
        A = (S+W@S@W)/2
        compare(local(A),local(S),"aligned comparison")
        require(np.linalg.eigvalsh(A).min()>0.,"aligned positivity")
        distance = norm1(S-A)/2
        compare(distance,norm1(S[np.ix_([0,3],[1,2])]),"aligned distance")
        compare(distance,[0.,2*l,2*e][count-2],"closed form")
        if verbose:
            print(f"N={N} gaps {np.array2string(gaps,precision=9)} D_to_aligned={distance:.10f}")
    return states


def sharpness(a):
    # Keep the gap of one positive simple eigenray fixed. Construct N=2
    # for each g in [r,1], with four simple positive levels when g>r.
    r = 1-2*a
    for g in np.linspace(r,1.,51):
        delta = r/g
        t = (1-delta)/4
        S = np.diag([t/2,(1-t+r)/2,(1-t-r)/2,t/2])
        S[0,3] = S[3,0] = t/6
        S[1,2] = S[2,1] = delta*np.sqrt(1-g*g)/2
        compare(local(S),local(np.diag([0.,1-a,a,0.])),"sharpness marginal")
        N,gaps,lam = quantities(S)
        require(N==2,"sharpness count")
        compare(gaps[-1],g,"top ray gap")
        if g>r:
            require(len(lam)==4 and lam[0]>TOL,"sharpness interior")


def main():
    print("tolerance=1e-9, grouping=1e-12")
    exact()
    a = 8/67
    r = 1-2*a
    states = triple(a,.01,True)
    # Distinct logical occupation labels have disjoint site strings.
    n = np.arange(1.,34.)**2/12529
    compare([n[:16].sum(),n[16:].sum()],[a,1-a],"site weights")
    p,q = np.r_[1.,n[:16]/a],np.r_[1.,n[16:]/(1-a)]
    def distribution(S):
        w = S.diagonal().reshape(2,2)
        return np.outer(p,q)*w[np.ix_((np.arange(17)>0).astype(int),
                                      (np.arange(18)>0).astype(int))]
    ref = distribution(states[0])
    for S in states:
        occ = distribution(S)
        compare(occ,ref,"joint site probabilities")
        compare(occ.sum(),1.,"site normalization")
        compare(np.r_[occ.sum(1)[1:],occ.sum(0)[1:]],n,"site marginals")
        require(np.linalg.norm(occ-np.outer(occ.sum(1),occ.sum(0)))>TOL,
                "nonproduct occupation distribution")
    print("33 single-site and 306 joint string probabilities matched: PASS")
    for y in [a,.05,.20,.35,.45]:
        sharpness(y)
        for f in np.linspace(.03,.97,41):
            triple(y,y*f/2)
    print("205 matched triples, 615 full-rank matrices over five local spectra: PASS")
    print("255 aligned controls including g=r and g=1: PASS")
    v = np.array([np.sqrt(15.),1.,1.,-np.sqrt(15.)])/np.sqrt(32)
    for s in [0.,a/4]:
        S = s*np.eye(4)+r*np.diag([0.,1.,0.,0.])+(2*a-4*s)*np.outer(v,v)
        N,gaps,lam = quantities(S)
        require(N==3 and 0<gaps[1]<r, "weak witness")
        print(f"s={s:.9f} unnormalized gaps {np.array2string(gaps,precision=9)} positive directions {sum(lam>TOL)}")
    # General matrices with the same fixed group information.
    rng = np.random.default_rng(2026121707)
    I = np.eye(2)
    Y = np.array([[0.,-1j],[1j,0.]])
    basis = np.array([np.kron(U,V) for U in [X,Y,Z] for V in [X,Y,Z]])
    pi = np.kron(np.diag([1-a,a]),np.diag([a,1-a]))
    inv = np.diag(1/np.sqrt(pi.diagonal()))
    for i in range(128):
        H = np.tensordot(rng.normal(size=9),basis,axes=1)
        S = pi-H*(1. if i%2 else .7)/np.linalg.eigvalsh(inv@H@inv)[0]
        compare(local(S),local(pi),"general marginal")
        require(np.linalg.eigvalsh(S)[0]>-TOL,"positivity")
        n,_,_ = quantities(S)
        require(analyze(S,True)[0][1]==(n,n),"independent count")
    print("128 general controls including 64 rank-three cases: PASS")
    print(f"Maximum identity residual {max(residuals):.3g}")
    print("PASS")


if __name__=="__main__":
    main()
