"""Reproduce the static checks in COHERENCE_MAINTENANCE.md with NumPy."""
import os
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"
import numpy as np

TOL = 1e-10
SEED = 16122695
rng = np.random.default_rng(SEED)
residuals = []


def close(label, found, expected=0):
    err = float(np.max(np.abs(np.asarray(found) - np.asarray(expected))))
    if not np.isfinite(err) or err >= TOL:
        raise ValueError((label, err))
    residuals.append(err)


def require(label, condition):
    if not condition:
        raise ValueError(label)


def outer(x):
    return np.outer(x, x.conj())


def triple(a, b, c):
    return np.kron(np.kron(a, b), c)


def ket(a, b, c):
    return eye[16*a + 4*b + c]


def mean(m, rho):
    return np.einsum('ij,ji->', m, rho)


def marginal(rho, keep):
    rest = [i for i in range(3) if i not in keep]
    axes = list(keep) + rest
    w = 4**len(keep)
    r = rho.reshape((4,)*6).transpose(axes + [i+3 for i in axes])
    return r.reshape(w, 64//w, w, 64//w).trace(axis1=1, axis2=3)


def support(rho):
    vals, vecs = np.linalg.eigh(rho)
    s = vecs[:, vals > TOL]
    return s @ s.conj().T


def hermitian_basis(d):
    for i in range(d):
        for j in range(i, d):
            m = np.zeros((4, 4), complex)
            m[i, j] = 1
            if i == j:
                yield m
            else:
                yield m + m.T
                yield 1j*(m - m.T)


def real_kernel(columns):
    mat = np.column_stack(columns)
    _, sv, vh = np.linalg.svd(np.vstack((mat.real, mat.imag)), full_matrices=False)
    return vh[sv < TOL].T


def rand_state(d, rank):
    a = rng.normal(size=(d, rank)) + 1j*rng.normal(size=(d, rank))
    return a @ a.conj().T / np.linalg.norm(a)**2


eye = np.eye(64)
i4 = np.eye(4)
r = np.diag([1., 1., 0., 0.])
R = triple(i4, r, i4)
f = np.diag([1., 0., 0., 0.])
FA, FB, FC = triple(f, i4, i4), triple(i4, f, i4), triple(i4, i4, f)
bell = i4.ravel()/2
P, Q = np.kron(outer(bell), i4), np.kron(i4, outer(bell))
X, Y = R @ P @ R, R @ Q @ R
raw, T = 8*P+5*Q, 8*X+5*Y
p, q = 25/56, 16/56
u, v, w, chi = ket(0,0,0), ket(1,1,0), ket(0,1,1), ket(0,1,0)
psi = (3*u+2*v+w)/np.sqrt(14)
rho = outer(psi)
psi1 = (2*ket(0,0,1)+3*ket(1,1,1)+ket(1,0,0))/np.sqrt(14)
W = np.column_stack([psi, psi1])
top = W @ W.T


def compatible():
    close("scores", [mean(op, rho) for op in (P, Q)], [p, q])
    for j, spec in enumerate(([10,4,0,0], [9,5,0,0], [13,1,0,0])):
        close("marginal", marginal(rho, [j]), np.diag(spec)/14)
    ab = support(marginal(rho, [0,1]))
    bc = support(marginal(rho, [1,2]))
    defect = 2*eye - np.kron(ab, i4) - np.kron(i4, bc)
    close("joint support", eye - support(defect), rho + outer(chi))
    close("third support", (np.eye(16)-support(marginal(rho, [0,2])))[:, 0])
    close("competitor scores", [chi @ k @ chi for k in (P, Q)])
    close("X polynomial", X @ X, X/2)
    close("Y polynomial", Y @ Y, Y/2)
    eig, vec = np.linalg.eigh(T)
    close("spectrum", eig, [0]*56 + [1.5]*2 + [2.5]*2 + [4]*2 + [5]*2)
    close("top space", vec[:, -2:] @ vec[:, -2:].T, top)
    close("weighted complement", (8*(eye/2-X)+5*(eye/2-Y)) @ W, 1.5*W)
    k = X @ Y - Y @ X
    close("commutator square", W.T @ k.T @ k @ W, 3*np.eye(2)/256)
    close("wrong weights", np.linalg.norm((X+Y-(p+q)*eye) @ psi)**2, 27/3136)
    close("raw leakage", np.linalg.norm((eye-R) @ raw @ psi)**2, 125/7)
    for j in range(64):
        sigma = rand_state(2, 1+j%2)
        state = W @ sigma @ W.T
        a = np.zeros((4,4), complex)
        a[:2,:2] = sigma.T
        close("middle", marginal(state, [1]), (5*r+4*a)/14)
        close("both scores", [mean(m, state) for m in (P,Q)], [p,q])
        # A factor F with FF* = state gives the same covariance and residual norms.
        ev, evec = np.linalg.eigh(sigma)
        fac = W @ (evec*np.sqrt(np.maximum(ev, 0)))
        dx, dy = (X-p*eye) @ fac, (Y-q*eye) @ fac
        close("cancellation", 8*dx+5*dy)
        close("covariance", [np.vdot(dx,dx), np.vdot(dx,dy), np.vdot(dy,dy)],
              np.array([75, -120, 192])/3136)
        h, l = rng.normal(size=2)
        close("variance", np.linalg.norm(h*dx+l*dy)**2, 3*(5*h-8*l)**2/3136)
        wrong = R @ rand_state(64, 3) @ R
        wrong /= np.trace(wrong)
        epsilon = 10**rng.uniform(-7., -0.01)
        noisy = (1-epsilon)*state + epsilon*wrong
        t = mean(T, noisy).real
        outside = mean(eye-top, noisy).real
        var = mean(T@T, noisy).real - t*t
        require("perturbed weight", -TOL <= outside <= 5-t+TOL)
        require("perturbed variance", -TOL <= var <= t*(5-t)+TOL)
    print("Top-space states 64, perturbed controls 64, pair support intersection 2")


def phases():
    # Product symmetries, including the parity from the one-site marginals.
    Z = 2*f - i4
    close("parity", triple(Z,Z,Z) @ psi, psi)
    close("one flip", [abs(psi @ m @ psi)**2 for m in
          (triple(Z,i4,i4), triple(i4,Z,i4), triple(i4,i4,Z))], np.array([9,4,36])/49)
    error = triple(i4,Z,i4) @ psi
    close("wrong phase", [error @ m @ error for m in (P,Q)], np.array([1,4])/56)
    diagonal = np.diag(np.diag(rho))
    close("dephased", [mean(m, diagonal) for m in (P,Q)], np.array([13,10])/56)
    for j in range(3):
        close("same singles", marginal(diagonal, [j]), marginal(rho, [j]))
        close("sign singles", marginal(outer(error), [j]), marginal(rho, [j]))
    kraus = []
    weights = rng.dirichlet(np.ones(32))
    for weight, angle in zip(weights, rng.uniform(0, 2*np.pi, 32)):
        d = np.diag([1, np.exp(1j*angle), 1, 1])
        m = triple(d, d.conj(), d)
        close("unitary", m.conj().T @ m, eye)
        close("matched", m @ psi, psi)
        for op in (P,Q):
            close("projector", m @ op - op @ m)
        kraus.append(np.sqrt(weight)*m)
    close("trace preserving", sum(a.conj().T @ a for a in kraus), eye)
    for space in (np.column_stack([u,v,w]), np.column_stack(
            [ket(0,0,1), ket(1,0,0), ket(1,1,1)])):
        for j in range(8):
            state = space @ rand_state(3, 1+j%3) @ space.T
            close("sector", sum(a @ state @ a.conj().T for a in kraus), state)
    close("unrepaired", sum(a @ outer(error) @ a.conj().T for a in kraus), outer(error))
    print("Product symmetries 32, channel checks 16, middle flip fidelity 4/49")


def linear_data():
    for plane, d, expected in ((eye,4,5), (R,2,2)):
        mats = [P,Q] + [triple(i4,m,i4) for m in hermitian_basis(d)]
        ker = real_kernel([(plane-rho) @ m @ psi for m in mats])
        close("null dimension", ker.shape[1], expected)
        for coeff in ker.T:
            if d == 4:
                close("no raw weights", coeff[:2])
            else:
                close("raw ratio", 5*coeff[0]-8*coeff[1])
            op = sum(c*m for c, m in zip(coeff, mats))
            close("degeneracy", plane @ op @ W, (psi @ op @ psi)*W)
    close("last split", W.T @ FB @ W, np.diag([9,5])/14)
    # Additional diagnostic using products of the original observables.
    C = R @ raw + raw @ R - raw
    D = P-(5/3)*(P @ FB + FB @ P)+(25/36)*FB
    require("positive penalty", np.linalg.eigvalsh(D)[0] > -TOL)
    close("penalty", D @ psi)
    require("companion penalty", psi1 @ D @ psi1 > TOL)
    close("product witness", (C-D) @ psi, 5*psi)
    eig = np.linalg.eigvalsh(C-D)
    require("unique product witness", eig[-2] < 5-TOL)
    print("Raw nullities 5 and 2, product witness gap %.9f" % (eig[-1]-eig[-2]))


def inspect_pair(A, B, gap):
    H = A+B
    val = psi @ H @ psi
    close("joint eigenstate", H @ psi, val*psi)
    e = np.linalg.eigvalsh(H)
    close("gap", e[-2:], [val-gap,val])
    da = A @ psi - (psi @ A @ psi)*psi
    db = B @ psi - (psi @ B @ psi)*psi
    close("opposed pair terms", da+db)
    spread = np.linalg.norm(da)
    require("spread bound", spread+TOL >= 2*gap/np.sqrt(70))
    comm = A @ B - B @ A
    close("commutator", comm @ psi, (val*eye-H) @ da)
    require("commutator bound", np.linalg.norm(comm @ psi)+TOL >= gap*spread)
    x, y = u @ A @ v, u @ B @ w
    b, c = 1.5*x, 3*y
    require("both links", b > 5*gap/7 and c > 13*gap/14)
    require("joint inequality", (b-5*gap/7)*(c-13*gap/14)+TOL >= gap**2/49)
    require("other sector", b+c > 2*gap)
    return spread


def construct(b, c, g):
    """Return pair terms for any admissible b=3x/2, c=3y, gap g."""
    if not (g > 0 and b > 5*g/7 and c > 13*g/14 and b+c > 2*g
            and (b-5*g/7)*(c-13*g/14)+TOL >= g*g/49):
        raise ValueError("inadmissible")
    x, y = 2*b/3, c/3
    a = (2*x+y)/3
    m = g+a+(x*x+y*y)/(b+c-2*g)
    left = np.zeros((4,4))
    right = np.zeros((4,4))
    left[:2,:2] = [[a, g],[m, b]]
    right[:2,:2] = [[0, m-a],[0, c-g]]
    exchange = np.zeros((16,16))
    exchange[0,5] = exchange[5,0] = 1
    A = np.kron(x*exchange-np.diag(left.ravel()), i4)
    B = np.kron(i4, y*exchange-np.diag(right.ravel()))
    penalty = 2*g+np.linalg.norm(A, 2)+np.linalg.norm(B, 2)
    A -= penalty*(2*eye-triple(r,i4,i4)-R)
    B -= penalty*(eye-triple(i4,i4,r))
    return A, B


def stronger_premise():
    A, B = 8*X+4*FA-(38/15)*FB, 5*Y+4*FC-(22/15)*FB
    close("sharp spread", inspect_pair(A,B,1), 2/np.sqrt(70))
    close("sharp vector", A @ psi - 24*psi/5, (2*v-4*w)/(5*np.sqrt(14)))
    for s in (-3, -1, 0.1, 1, 3):
        require("redistribution", inspect_pair(A+s*FB, B-s*FB, 1) > 2/np.sqrt(70))
    for term in (A,B):
        eig = np.linalg.eigvalsh(term)
        close("missing link", eig[-1], eig[-2])
    commuting = FA-FB+FC
    close("commuting controls", (FA-FB) @ FC, FC @ (FA-FB))
    close("local eigenstate", commuting @ psi, psi)
    require("local degeneracy", np.count_nonzero(np.diag(commuting)==1) > 1)
    # Half on the boundary hyperbola, half strictly inside the feasible region.
    for j in range(64):
        g = rng.uniform(.25, 2.)
        t = rng.uniform(.035,.06) if j % 4 < 2 else rng.uniform(.35, 1.)
        b = g*(5/7+t)
        c = g*(13/14+1/(49*t)+(j%2)*rng.uniform(.05,.4))
        inspect_pair(*construct(b,c,g),g)
    for b,c in [(0.,4.), (4.,0.), (.75,1.30), (.87,1.08)]:
        try:
            construct(b,c,1.)
        except ValueError as ex:
            if str(ex) != "inadmissible":
                raise
        else:
            raise ValueError("invalid link data admitted")
    print("Spread minimum %.9f at unit gap, 5 redistributions" % (2/np.sqrt(70)))
    print("Feasible pair constructions 64, rejected parameter controls 4")


if __name__ == "__main__":
    compatible()
    phases()
    linear_data()
    stronger_premise()
    print("Maximum absolute residual %.3g" % max(residuals))
    print("PASS")
