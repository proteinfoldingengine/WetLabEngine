"""Static checks for RELATIONAL_CONSTRAINT.md. Requires Python 3 and NumPy."""
import os
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"
import numpy as np

rng = np.random.default_rng(16122697)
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

idx = [0,1,4,5]
one2 = np.eye(2)
diag = np.diag([9.,5.])/14
zero_c = np.diag([13.,1.])/14
x = np.array([[0.,1.],[1.,0.]])
z = np.diag([1.,-1.])


def pair(t,i,j):
    return marg(t,[i,j])[np.ix_(idx,idx)]


def scores(t):
    return np.array([mean(P,t),mean(Q,t)])


def same_singles(t):
    density(t)
    for i in range(3):
        close("singles",marg(t,[i]),singles[i])
    close("binary coherence",trace_norm(M @ t @ N),np.sqrt(2)*mean(odd,t)/3)


def predict(t,r=.5):
    # Endpoint index first, common factor second. r is a signed amplitude ratio.
    a,b,d = t[:2,:2],t[:2,2:],t[2:,2:]
    return np.block([[a+(1-r*r)*d,r*b],[r*adj(b),r*r*d]])


def corr(t):
    v = t.reshape(2,2,2,2)
    return distance(t,np.kron(v.trace(axis1=1,axis2=3),v.trace(axis1=0,axis2=2)))


def geometry():
    close("reference scores",scores(rho),np.array([25.,16.])/56)
    close("reference odd",mean(odd,rho),1/28)
    prod = triple(*singles)
    same_singles(prod)
    close("product odd",mean(odd,prod),31/196)
    require("compulsory coherence",trace_norm(M @ prod @ N) > 0.01)
    for i,j in ((0,1),(1,2),(0,2)):
        close("no pair correlation",corr(pair(prod,i,j)))
    # All four corners and independently variable phases.
    for a,b in [(0,0),(0,np.pi),(np.pi,0),(np.pi,np.pi),*rng.uniform(-np.pi,np.pi,(64,2))]:
        t = ray((3*U+2*np.exp(1j*a)*V+np.exp(1j*b)*W)/np.sqrt(14))
        same_singles(t)
        close("independent scores",scores(t),np.array([13+12*np.cos(a),10+6*np.cos(b)])/56)
    neg = ray((3*U+2*V-W)/np.sqrt(14))
    close("same AB",pair(neg,0,1),pair(rho,0,1))
    close("different CB",distance(pair(neg,2,1),pair(rho,2,1)),3/7)
    close("other extreme",mean(odd,neg),9/28)
    print("Independent score combinations 68, product control and opposite sign")


def encoded(sign):
    # Two AC vectors, tensored with B, as columns in ABC order.
    return np.column_stack([ket(0,b,0) for b in (0,1)] +
         [(2*ket(1,b,0)+sign*ket(0,b,1))/np.sqrt(5) for b in (0,1)])


def check_edge(t,sign):
    same_singles(t)
    close("edge weight",mean(odd,t),(5-4*sign)/28)
    ab, cb = pair(t,0,1),pair(t,2,1)
    close("predict CB",predict(ab,sign/2),cb)
    close("predict AB",predict(cb,2*sign),ab)
    ca, cc = corr(ab),corr(cb)
    require("correlation interval",ca/4-tol <= cc <= ca/2+tol)
    return ca,cc


def endpoint():
    base = np.kron(diag,diag)
    yy = np.array([[0,-1j],[1j,0]])
    pauli = [x,yy,z]
    products = np.stack([np.kron(t,s) for t in pauli for s in pauli])
    for sign in (1,-1):
        enc = encoded(sign)
        close("isometry",adj(enc) @ enc,np.eye(4))
        ca,cc = check_edge(enc @ base @ adj(enc),sign)
        close("no hidden demand",[ca,cc])
        for op,ratio in [(np.kron(z,z),.25),(np.kron(x,z),.5)]:
            ca,cc = check_edge(enc @ (base+.05*op) @ adj(enc),sign)
            close("sharp factors",cc/ca,ratio)
        # Verify the full linear relation on Hermitian basis matrices.
        mats = [np.kron(t,s) for t in [one2]+pauli for s in [one2]+pauli]
        for m in mats:
            t = enc @ m @ adj(enc)
            close("operator basis",predict(pair(t,0,1),sign/2),pair(t,2,1))
        for j in range(64):
            perturb = np.tensordot(rng.normal(size=9),products,axes=1)
            state = base+rng.uniform(.015,.12)*perturb/np.linalg.norm(perturb,2)
            t = enc @ state @ adj(enc)
            check_edge(t,sign)
    print("Two edges, complex mixed states 128, operator basis 32, ratios 1/4 and 1/2")


def stability():
    outside = I-encoded(1) @ adj(encoded(1))
    perp = sum(ray((ket(1,b,0)-2*ket(0,b,1))/np.sqrt(5)) for b in (0,1))
    both = triple(one,e,one)
    close("outside decomposition",binary @ outside @ binary,perp+binary @ both)
    close("defect identity",binary @ (odd-.25*A1+.5*C1) @ binary,
          binary @ (1.25*perp+.25*both) @ binary)
    prod = triple(*singles)
    for j,angle in enumerate(np.geomspace(1e-4,np.pi,96)):
        ph = ray((3*U+2*V+np.exp(1j*angle)*W)/np.sqrt(14))
        eps = 0 if j%2==0 else rng.uniform(.0001,.9)
        t = (1-eps)*ph+eps*prod
        same_singles(t)
        excess = mean(odd,t)-1/28
        close("excess",excess,1.25*mean(perp,t)+.25*mean(both,t))
        require("projection error",mean(outside,t) <= 4*excess+tol)
        d = distance(pair(t,2,1),predict(pair(t,0,1)))
        require("continuity",d <= 4*np.sqrt(max(0,excess))+tol)
        if eps==0:
            close("same AB after phase",pair(t,0,1),pair(rho,0,1))
            close("phase error",d*d,(9/14)*excess)
    print("Near-boundary comparisons 96, including 48 fixed AB phases")


def score_region():
    # A and C outside the aligned plane are allowed in the upper-bound test.
    a = [(ket(0,0,i)+ket(1,1,i))/np.sqrt(2) for i in range(4)]
    b = [S @ t for t in a]
    close("principal overlaps",np.array(a) @ np.array(b).T,np.diag([.5,.5,0,0]))
    v = (b[0]-.5*a[0])*2/np.sqrt(3)
    y = (a[0]-.5*b[0])*2/np.sqrt(3)
    blind = ket(0,1,0)
    for p in [*np.linspace(0,.5,101),25/56,3/8-1e-6,3/8+1e-6]:
        high = .5 if p<=.125 else (np.sqrt(p)+np.sqrt(3*(.5-p)))**2/4
        low = 0 if p<=.375 else (np.sqrt(p)-np.sqrt(3*(.5-p)))**2/4
        hi = (np.sqrt(8*p)*b[0]+np.sqrt(1-8*p)*b[2] if p<=.125 else
              np.sqrt(2*p)*a[0]+np.sqrt(1-2*p)*v)
        lo = (np.sqrt(8*p/3)*y+np.sqrt(1-8*p/3)*blind if p<=.375 else
              np.sqrt(2*p)*a[0]-np.sqrt(1-2*p)*v)
        free = np.sqrt(2*p)*a[2]+np.sqrt(1-2*p)*ket(0,1,2)
        for state,q in ((hi,high),(lo,low),(free,0)):
            close("unit",state @ state,1)
            close("middle support",JB @ state)
            close("predicted boundary",scores(ray(state)),[p,q])
        close("C aligned",JC @ lo)
        if p<=.375:
            even = np.sqrt(8*p/3)*(a[0]+b[0])/np.sqrt(3)+np.sqrt(1-8*p/3)*blind
            close("optional equality",scores(ray(even)),[p,p])
            close("no odd amplitude",odd @ even)
        else:
            require("strict gap",high < p and low>0)
    # With singles fixed, keeping the exact AB density also allows product BC.
    prod = np.kron(marg(rho,[0,1]),singles[2])
    same_singles(prod)
    close("fixed AB product",scores(prod),[25/56,61/392])
    close("independence",corr(pair(prod,1,2)))
    print("Support-only score grid 104, both limits and unaligned zero controls")


def on_ab_edge(w,r):
    # w is the conditional population, r is the real Gram entry.
    # Orthogonal labels in a Gram factor are only a representation of a mixture.
    coeff = np.zeros((64,4))
    coeff[:,0] = np.sqrt(1-w)*(3*U+2*V)+r/np.sqrt(1-w)*W
    coeff[:,1] = np.sqrt(max(0,1-13*w-r*r/(1-w)))*W
    coeff[:,2] = np.sqrt(w)*(3*ket(0,0,1)+2*ket(1,1,1))
    coeff[:,3] = np.sqrt(13*w)*ket(0,1,0)
    return coeff @ coeff.T/14


def region_and_entanglement():
    flip = np.kron(x,one2)
    wc = (9-np.sqrt(77))/4
    rc = np.sqrt(wc*(4+9*wc))
    interval = [(5-8*wc+s*4*rc)/28 for s in (-1,1)]
    for w in [*np.linspace(0,1/13,65),wc]:
        f = np.sqrt(max(0,(1-w)*(1-13*w)))
        for r in (-f,.17*f,f):
            t = on_ab_edge(w,r)
            same_singles(t)
            close("fixed AB",marg(t,[0,1]),marg(rho,[0,1]))
            close("third relation",predict(flip @ pair(t,1,2) @ flip,2/3),pair(t,0,2))
            q, tau = mean(Q,t),mean(odd,t)
            close("conditional pair region",[56*q,28*tau],[10-18*w+6*r,5-8*w-4*r])
            close("residual relation",q+.75*tau,5/16-15*w/28)
            bc = pair(t,1,2)
            pt = bc.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
            close("partial transpose minor",np.linalg.det(pt[1:3,1:3]),
                  9*(w*(4+9*w)-r*r)/196)
            if tau<interval[0]-tol or tau>interval[1]+tol:
                require("forced entanglement",np.linalg.eigvalsh(pt)[0]<0)
    for s in (-1,1):
        t = on_ab_edge(wc,s*rc)
        a,b,c,d = np.diag(pair(t,1,2))
        close("PPT equality",rc**2,(1-wc)*(1-13*wc))
        sep = np.zeros((4,4),complex)
        for zeta in np.exp(2j*np.pi*np.arange(3)/3):
            sep += ray(np.kron([np.sqrt(a),zeta*np.sqrt(c)],
                               [1,s*zeta.conjugate()*np.sqrt(b/a)]))/3
        require("remainder",d>=b*c/a-tol)
        sep[3,3] += d-b*c/a
        close("explicit separable edge",sep,pair(t,1,2))
    print("Fixed AB region 198, separable BC interval [%.10f, %.10f]" % tuple(interval))


if __name__ == "__main__":
    geometry()
    endpoint()
    stability()
    score_region()
    region_and_entanglement()
    print("Maximum absolute residual %.3g" % max(residuals))
    print("PASS")
