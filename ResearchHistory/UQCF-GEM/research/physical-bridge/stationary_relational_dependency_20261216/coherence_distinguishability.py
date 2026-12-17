"""Static checks for COHERENCE_DISTINGUISHABILITY.md. Requires Python 3 and NumPy."""
import os
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"
import numpy as np

rng = np.random.default_rng(16122696)
tol = 1e-10
residuals = []


def close(label, x, y=0):
    d = float(np.max(np.abs(np.asarray(x)-np.asarray(y))))
    if not np.isfinite(d) or d >= tol:
        raise ValueError((label, d))
    residuals.append(d)


def require(label, condition):
    if not condition:
        raise ValueError(label)


def adj(x):
    return x.conj().T


def ray(x):
    return np.outer(x, x.conj())


def mean(op, state):
    return np.einsum('ij,ji->', op, state).real


def psd(label, x):
    close(label+" Hermitian", x, adj(x))
    close(label+" positive", min(0, np.linalg.eigvalsh(x)[0]))


def density(x):
    psd("density", x)
    close("trace", np.trace(x), 1)


def distance(x, y):
    return np.abs(np.linalg.eigvalsh(x-y)).sum()/2


def trace_norm(x):
    return np.linalg.svd(x, compute_uv=False).sum()


def triple(a,b,c):
    return np.kron(a, np.kron(b,c))


def ket(a,b,c):
    return I[16*a + 4*b + c]


def marg(t, keep):
    idx = list(keep) + [i for i in range(3) if i not in keep]
    d = 4**len(keep)
    z = t.reshape((4,)*6).transpose(idx + [i+3 for i in idx])
    return z.reshape(d, 64//d, d, 64//d).trace(axis1=1, axis2=3)


def local(t):
    return np.array([distance(marg(t,[i]), singles[i]) for i in range(3)])


def random_on(projection):
    x = projection @ (rng.normal(size=(64,4)) + 1j*rng.normal(size=(64,4)))
    return x @ adj(x) / np.linalg.norm(x)**2


I = np.eye(64)
e = np.eye(4)
r = np.diag([1.,1.,0.,0.])
one = ray(e[1])
A1, C1 = triple(one,e,e), triple(e,e,one)
JB, JC = triple(e,e-r,e), triple(e,e,e-r)
binary = triple(r,r,r)
S = I.reshape(4,4,4,64).transpose(2,1,0,3).reshape(64,64)
odd = (I-S)/2
P = np.kron(ray(e.ravel()/2), e)
Q = S @ P @ S
evals, basis = np.linalg.eigh(P+Q)
minus = basis[:,np.isclose(evals,.75)]
plus = basis[:,np.isclose(evals,1.25)]
M = minus @ minus.T
K = M+plus @ plus.T
N = odd-M
U, V, W = ket(0,0,0), ket(1,1,0), ket(0,1,1)
psi = (3*U+2*V+W)/np.sqrt(14)
rho = ray(psi)
singles = [marg(rho,[i]) for i in range(3)]
fs, gs = [], []
for i in (0,1):
    j = 1-i
    fs.append((ket(j,j,i)-ket(i,j,j))/np.sqrt(2))
    gs.append(sum(ket(s,s,i)-ket(i,s,s) for s in (2,3))/2)
F = sum(ray(t) for t in fs)
G = sum(ray(t) for t in gs)


def in_z(t):
    density(t)
    close("missing M-N", M @ t @ N)


def geometry():
    close("Bell scores", [mean(P,rho),mean(Q,rho)], np.array([25,16])/56)
    for i, spec in enumerate(([10,4,0,0],[9,5,0,0],[13,1,0,0])):
        close("one-site", singles[i], np.diag(spec)/14)
    close("odd compression", odd @ binary, F)
    close("compressed M", F @ M @ F, F/3)
    close("compressed N", F @ N @ F, 2*F/3)
    close("symmetric closure", M @ N)
    for f,g in zip(fs,gs):
        m,n = (f+np.sqrt(2)*g)/np.sqrt(3),(np.sqrt(2)*f-g)/np.sqrt(3)
        close("m component", M @ m, m)
        close("n component", N @ n, n)
    for t in [rho, ray((3*U+2*V-W)/np.sqrt(14))]:
        close("range endpoints", mean(odd,t), (1 if t is rho else 9)/28)
    diag = np.diag(np.diag(rho))
    close("diagonal shares singles", local(diag))
    close("diagonal odd weight", mean(odd,diag),5/28)
    close("diagonal still coherent", trace_norm(M @ diag @ N),5*np.sqrt(2)/84)
    for j in range(96):
        a,b = rng.uniform(-np.pi,np.pi,2)
        if j == 0:
            a,b = 1e-4,0
        state = ray((3*U+2*np.exp(1j*a)*V+np.exp(1j*b)*W)/np.sqrt(14))
        close("same singles", local(state))
        close("phase scores", [mean(P,state),mean(Q,state)],
              np.array([13+12*np.cos(a),10+6*np.cos(b)])/56)
        d = distance(state,rho)
        links = np.array([distance(marg(state,s),marg(rho,s))
                          for s in ([0,1],[1,2],[0,2])])
        close("pair distances", links,
              np.abs(np.sin(np.array([a,b,a-b])/2))*[6,3,2]/7)
        close("distance identity", links @ links, d*d)
        require("overlap bound", d <= 3*np.sqrt(5)/7 + tol)
        require("pair bound", max(links[:2])+tol >= d/np.sqrt(3))
        f = rng.random()
        t = f*state + (1-f)*diag
        weight = mean(odd,t)
        require("odd range", 1/28-tol <= weight <= 9/28+tol)
        close("cross norm", trace_norm(M @ t @ N), np.sqrt(2)*weight/3)
    print("Phase cases 96, mixtures 96, odd weight range [1/28, 9/28]")


def sharp_orthogonal():
    h = sum(triple(*[e-ray(e[0]) if i==j else e for i in range(3)]) for j in range(3))
    psd("overlap certificate", rho - (2/7)*(I-h))
    close("occupation", mean(h,rho), 5/7)
    opposite = ray((3*U-2*V-W)/np.sqrt(14))
    close("hidden reversal", local(opposite))
    close("hidden overlap", mean(rho,opposite), 4/49)
    close("hidden distance", distance(opposite,rho),3*np.sqrt(5)/7)
    for j in range(64):
        t = random_on(I-rho)
        if j%2:
            eigenvectors = np.linalg.eigh(t)[1]
            t = ray(eigenvectors[:,-1])
        close("orthogonal", mean(rho,t))
        require("orthogonal lower bound", sum(local(t)) >= 2/7-tol)
    exact = ray((4*ket(1,0,0)+np.sqrt(19)*ket(0,1,0)+np.sqrt(7)*ket(0,0,1))/np.sqrt(42))
    close("orthogonal example", distance(rho,exact),1)
    close("sharp locals", local(exact),2/21)
    print("Orthogonal controls 64, minimum maximum single distance 2/21")


def parameters(k):
    h = 2*k/(k-1)
    alpha = (2*h-k+np.hypot(2*h,k))/2
    u = (k-1)*(alpha+k)/(2*(2*alpha+k))
    v = (k-1)*alpha/(2*(2*alpha+k))
    return h,alpha,u,v,k*k+10*u*u+2*v*v-4


def single_bounds():
    # Common symmetric endpoints with any middle density.
    def symmetric(a):
        return sum(a[i]*triple(ray(e[i]),singles[1],ray(e[i])) for i in range(4))
    a,c = np.diag(singles[0]),np.diag(singles[2])
    outside = triple(singles[0],np.diag([0,0,9.,5.])/14,singles[2])
    for i,t in enumerate((symmetric(c),outside,symmetric(a))):
        in_z(t)
        ds = local(t)
        close("two unchanged", np.delete(ds,i))
        require("third changed", ds[i] > .1)
    close("outside spectra", np.linalg.eigvalsh(marg(outside,[1])),
          np.linalg.eigvalsh(singles[1]))
    mid = symmetric((a+c)/2)
    in_z(mid)
    close("endpoint limit",local(mid),[3/28,0,3/28])
    # A1 + C0 - I on the middle plane is bounded by a multiple
    # of the odd amplitude cross term and is nonpositive on its kernel.
    C0 = triple(e,e,ray(e[0]))
    rb = I-JB
    fixed = rb @ (A1+C0-I) @ rb
    close("symmetric compression", (binary-F) @ fixed @ (binary-F))
    psd("exterior on B plane", -(I-binary) @ fixed @ (I-binary))
    sp, vec = np.linalg.eigh(rb @ M @ rb)
    proj = vec[:,sp > .1]
    null_inside = rb-proj @ proj.T
    for j in range(32):
        t = random_on(null_inside)
        in_z(t)
        close("fixed B",mean(JB,t))
        require("fixed B bound",max(local(t)) >= 3/28-tol)
    # Test the constrained optimum, allowing every direction at A, B, C.
    lo,hi = 1.1,2.
    require("bracket", parameters(lo)[-1] < 0 < parameters(hi)[-1])
    for _ in range(60):
        k = (lo+hi)/2
        if parameters(k)[-1] > 0:
            hi = k
        else:
            lo = k
    k = (lo+hi)/2
    h,alpha,u,v,res = parameters(k)
    close("root",res)
    close("harmonic", 2*alpha*(alpha+k)/(2*alpha+k), 2*h)
    obs = A1-k*C1
    psd("binary inequality", h*F-binary @ obs @ binary)
    psd("exterior inequality", alpha*JB+k*JC-(I-binary) @ obs @ (I-binary)-2*h*G)
    # For Z the M-N and N-M corners vanish in expectation.
    block = 2*G-F
    psd("Z inequality",block-M @ block @ N-N @ block @ M)
    certificate = (A1+k*C0+alpha*rb)/(1+k+alpha)
    psd("positive", certificate)
    psd("bounded", I-certificate)
    bound = (k+alpha)/(1+k+alpha)
    gap = (4-k)/(14*(1+k+alpha))
    close("commuting margin", mean(certificate,rho)-bound, gap)
    vector = k*V+W-u*(ket(2,2,0)+ket(3,3,0))+v*(ket(0,2,2)+ket(0,3,3))
    close("no M",M @ vector)
    t = 1/(14*(1-2*u*u))
    candidate = t*ray(vector)+2*v*v*t*ray(ket(0,1,0))
    candidate += (1-np.trace(candidate))*ray(U)
    in_z(candidate)
    close("primal equality", local(candidate),gap)
    close("dual equality",mean(certificate,candidate),bound)
    close("leakage",mean(JB,candidate),gap)
    for j in range(64):
        z = rng.uniform(.05,.95)
        sample = z*random_on(I-M)+(1-z)*random_on(I-N)
        epsilon = 10.**(-(j%6)-1)
        sample = (1-epsilon)*candidate+epsilon*sample
        in_z(sample)
        require("robust margin",max(local(sample)) >= gap-tol)
        require("witness margin",mean(certificate,sample) <= bound+tol)
    print("Missing single controls 3, fixed B plane minimum 3/28")
    print("All levels k %.12f, alpha %.12f, sharp local minimum %.12f" % (k,alpha,gap))
    print("Unrestricted support perturbations 64")



def one_pair():
    # Additional analytic control. Only the AB score and B plane are retained.
    rb = I-JB
    x = 2*rb @ P @ rb
    eigenvalues, basis = np.linalg.eigh(rb @ M @ rb)
    f = basis[:,eigenvalues>.1]
    pi = f @ f.T
    close("score projector",x @ x,x)
    close("empty-plane map", rb @ M @ JB @ M @ rb,2*pi/9)
    close("principal overlaps",np.linalg.eigvalsh(x @ pi @ x)[-4:],[.25,.25,.5,.5])
    close("ker M threshold",np.linalg.eigvalsh((rb-pi) @ P @ (rb-pi))[-1],3/8)
    edge = ray((2*U+V+W)/np.sqrt(6))
    in_z(edge)
    close("threshold equality",mean(P,edge),3/8)
    close("sharp plane",mean(pi,rho),1/28)
    close("sharp interference",mean(M @ JB @ M,rho),1/126)
    bc_alt = ray((3*U+W+V+np.sqrt(3)*ket(2,1,0))/np.sqrt(14))
    in_z(bc_alt)
    close("same joint BC",marg(bc_alt,[1,2]),marg(rho,[1,2]))
    print("AB score threshold 3/8, opposite joint BC admits zero odd coherence")

def operator_distances():
    a,b,c = np.array([1,np.sqrt(2),9])/np.sqrt(84)
    m,n,z = M @ psi/a,N @ psi/b,(I-odd) @ psi/c
    frame = np.column_stack([m,n,z])
    close("normalized",frame.T @ frame,np.eye(3))
    D = (np.hypot((1+(a-b)**2)/2,2*np.sqrt(a*b))-(1+(a-b)**2)/2)/2
    y = m+n+z*c*(a+b)/(a*a+b*b+D)
    eta = y/np.linalg.norm(y)
    s,t = m @ eta,z @ eta
    close("two equal components",n @ eta,s)
    weight = (a+(a-b)*D)/(a+b)
    cand = (weight*ray(s*m+t*z)+(1-weight)*ray(s*n+t*z))/(s*s+t*t)
    in_z(cand)
    close("optimal overlap gap",mean(ray(eta),rho)-(s*s+t*t),D)
    close("attaining state",(rho-cand) @ eta,D*eta)
    close("global minimum",distance(rho,cand),D)
    L = M @ JB @ N
    close("intrinsic construction",L,M @ JB @ (I-M))
    close("singular values",L @ L.T,2*M/9)
    sym = (I-3*(L+L.T)/np.sqrt(2))/2
    close("exchange",S @ sym @ S,sym)
    psd("symmetric effect",sym)
    psd("symmetric complement",I-sym)
    close("symmetric margin",mean(sym,rho),.5+a*b)
    close("Z expectation",mean(sym,cand),.5)
    no_m_cross = M @ rho @ M+(I-M) @ rho @ (I-M)
    in_z(no_m_cross)
    diff = rho-no_m_cross
    close("symmetric optimum",distance((diff+S @ diff @ S)/2,0),a*b)
    removed = K @ rho @ K+(I-K) @ rho @ (I-K)
    in_z(removed)
    close("K weight",mean(K,rho),62/105)
    close("full removal",distance(rho,removed),np.sqrt(2666)/105)
    close("blind active matrix",K @ (removed-rho) @ K)
    close("blind inactive matrix",(I-K) @ (removed-rho) @ (I-K))
    for op in (P,Q,P@Q,Q@P,P@Q@P,Q@P@Q):
        close("blind word",mean(op,rho),mean(op,removed))
    print("Missing odd cross term, unrestricted %.12f, symmetric %.12f, P/Q only 0"
          % (D,a*b))
    print("Missing entire active-inactive cross term %.12f" % distance(rho,removed))


if __name__ == "__main__":
    geometry()
    sharp_orthogonal()
    single_bounds()
    one_pair()
    operator_distances()
    print("Maximum absolute residual %.3g" % max(residuals))
    print("PASS")
