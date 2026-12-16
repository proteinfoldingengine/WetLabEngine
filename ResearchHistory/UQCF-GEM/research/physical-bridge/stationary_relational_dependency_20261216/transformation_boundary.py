"""Run with Python 3 and NumPy. Standalone checks for TRANSFORMATION_BOUNDARY.md."""
import os
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"
from itertools import product
import numpy as np

TOL = 1e-10
rng = np.random.default_rng(16122694)
errors = {}
rejected = []


def adj(a):
    return a.conj().T


def pure(a):
    return np.outer(a, a.conj())


def compare(label, actual, target=0):
    error = float(np.max(np.abs(np.asarray(actual) - np.asarray(target))))
    if not np.isfinite(error) or error >= TOL:
        raise ValueError((label, error))
    errors[label] = max(errors.get(label, 0.), error)


def reject(name, test):
    try:
        test()
    except ValueError as failure:
        if failure.args[0][0] != name:
            raise
        rejected.append(name)
        return
    raise RuntimeError("Accepted incorrect control " + name)


def density(x):
    compare("Hermiticity", x, adj(x))
    compare("normalization", np.trace(x), 1)
    compare("positivity", min(0., np.linalg.eigvalsh(x)[0]))


def prob(m, rho):
    return float(np.einsum("ij,ji->", m, rho).real)


def distance(x, y):
    return np.abs(np.linalg.eigvalsh(x-y)).sum() / 2


def middle(x, d):
    return np.einsum("abcadc->bd", x.reshape((d,)*6))


def embed(b):
    one = np.eye(len(b))
    return np.kron(one, np.kron(b, one))


def random_frame(d):
    return np.linalg.qr(rng.standard_normal((d, d)) + 1j*rng.standard_normal((d, d)))[0]


class Model:
    def __init__(self, d):
        self.d = d
        self.I = np.eye(d**3)
        phi = np.eye(d).ravel() / np.sqrt(d)
        self.P = np.kron(pure(phi), np.eye(d))
        self.Q = np.kron(np.eye(d), pure(phi))
        self.S = self.I.reshape(d, d, d, -1).swapaxes(0, 2).reshape(self.I.shape)
        # Production projectors by spectral decomposition. Verify by direct contraction.
        ev, vec = np.linalg.eigh(self.P + self.Q)
        self.E, self.N = [], []
        for sign in (1, -1):
            basis = vec[:, np.abs(ev - (1+sign/d)) < 1e-8]
            compare("sector rank", basis.shape[1], d)
            active = basis @ adj(basis)
            direct = np.zeros((d**3, d))
            for i, k in product(range(d), repeat=2):
                direct[:, k] += self.ket(i, i, k) + sign*self.ket(k, i, i)
            direct /= np.sqrt(2*(d+sign))
            compare("spectral vs tensor", active, direct @ direct.T)
            null = (self.I + sign*self.S)/2 - active
            compare("null P", self.P @ null)
            compare("null Q", self.Q @ null)
            self.E.append(active)
            self.N.append(null)
        self.K = sum(self.E)
        compare("complete", self.K+sum(self.N), self.I)

    def ket(self, a, b, c):
        return self.I[(a*self.d+b)*self.d+c]

    def gate(self, phases):
        # Order is active even, active odd, null even, null odd.
        return sum(np.exp(1j*theta)*F for theta, F in zip(phases, self.E+self.N, strict=True))

    def weights(self, x, J):
        return np.array([prob(J, A@x@A) for A in self.E])


def tests():
    count = 0
    for d in range(3, 7):
        m = Model(d)
        P, Q, S, I = m.P, m.Q, m.S, m.I
        for r in range(1, d-1):
            h = d-r
            kappa = min(h/(d+1), (h-1)/(d-1))
            B = random_frame(d)
            J = embed(B[:, r:] @ adj(B[:, r:]))
            eig = np.linalg.eigvalsh(m.K @ J @ m.K)[-2*d:]
            compare("compression", eig[0], kappa)
            for rank in [1, 4]:
                shape = (d**3, rank)
                X = (I-J) @ (rng.normal(size=shape) + 1j*rng.normal(size=shape))
                X /= np.linalg.norm(X)
                x = X @ adj(X)
                density(x)
                compare("initial support", J@x)
                p, q = prob(P, x), prob(Q, x)
                if abs(p-q) < 1e-9:
                    raise RuntimeError("Degenerate random data")
                t = m.weights(x, J)
                bounds = (np.sqrt(p)-np.sqrt(q))**2 * d/2 * np.array(
                    [h/(d+1)**2, (h-1)/(d-1)**2])
                compare("two lower bounds", np.minimum(t-bounds, 0))
                twin = (x+S@x@S)/2
                compare("balance", prob(P-Q, twin))
                for E, N in zip(m.E, m.N):
                    compare("forced cancellation", J@E@X, -J@N@X)
                    compare("same interference", E@twin@N, E@x@N)
                # Skew information from an SVD of X, independent of the spectral gate.
                L, vals, _ = np.linalg.svd(X, full_matrices=False)
                root = (L*vals) @ adj(L)
                comm = root@(P+Q) - (P+Q)@root
                floor = (h*(p+q)-2*np.sqrt(p*q))/d
                compare("skew floor", max(0., floor-np.linalg.norm(comm)**2/2))
                for z in [(0, 0, 0, 0), (0, np.pi, 0, np.pi), (.23, 0, 0, 0),
                          (0, -.43, 0, 0), (.71, .71, 0, 0), rng.uniform(-3, 3, 4)]:
                    U = m.gate(z)
                    compare("unitarity", adj(U)@U, I)
                    compare("exchange", U@S, S@U)
                    out = U@x@adj(U)
                    gaps = np.array(z[:2])-np.array(z[2:])
                    compare("phase response", prob(J, out), 4*t@np.sin(gaps/2)**2)
                    compare("balanced middle", middle(out, d), middle(U@twin@adj(U), d))
                    if not np.any(gaps):
                        compare("unchanged middle", middle(out, d), middle(x, d))
                    count += 1
                # General algebra checks include noncommuting ordered gates and a channel.
                gate = (I+(1j-1)*P) @ (I-2*Q)
                for family in [[gate], [P, I-P]]:
                    compare("trace preserving", sum(adj(a)@a for a in family), I)
                    moved = sum(a@x@adj(a) for a in family)
                    # Obtain the complex scalar independently on the common nullspace.
                    scalars = [np.trace((I-m.K)@a)/(d**3-2*d) for a in family]
                    residual = sum(np.linalg.norm((a-z*I)@X)**2 for a,z in zip(family,scalars))
                    compare("general lower bound", max(0., kappa*residual-prob(J,moved)))
                    for noise in (0, 1e-4):
                        y = (1-noise)*x+noise*I/d**3
                        out = sum(a@y@adj(a) for a in family)
                        limit = sum(np.sqrt(max(0, prob(J,v))/kappa) for v in (y,out))
                        compare("noisy bound", max(0., distance(y,out)-limit))
    return count

def qutrits():
    m = Model(3)
    x, y = m.ket(0,0,1), m.ket(1,0,0)
    plus, minus = [pure((3*x+s*y)/np.sqrt(10)) for s in (1,-1)]
    b = np.diag([1.,0.,0.])
    prod = np.kron(np.diag([.9,.1,0.]), np.kron(b, np.diag([.1,.9,0.])))
    J = m.I-embed(b)
    U = m.gate([0, np.pi, 0, 0])
    def pairs(rho):
        z = rho.reshape((3,)*6)
        return np.trace(z, axis1=2, axis2=5), np.trace(z, axis1=0, axis2=3)
    ans = []
    for state, expected in zip((plus,minus,(plus+minus)/2,prod), (.2,.8,.5,.41)):
        density(state)
        compare("full pair match", pairs(state), pairs(plus))
        compare("support", J@state)
        compare("scores", [prob(m.P, state),prob(m.Q, state)], [.3,1/30])
        response = prob(J,U@state@adj(U))
        compare("fixed response", response, expected)
        ans.append(round(response, 8))
    H = m.P+m.Q
    compare("sharp skew", prob(H@H,minus)-prob(H,minus)**2, 7/45)
    # Scan the extremal qutrit sign with the same action on K in every completion.
    angles = np.linspace(0, 2*np.pi, 17)
    for separate, target in [(False,[.15,.8]), (True,[0,.95])]:
        values = []
        for a in angles:
            for c in (angles if separate else [a]):
                V = m.gate([0,np.pi,a,c])
                compare("same active operation", (V-U)@m.K)
                values.append(prob(J, V@minus@adj(V)))
        compare("attainable endpoints", [min(values),max(values)], target)
    compare("pure exchange", m.gate([0,np.pi,0,np.pi]), m.S)
    balanced = [pure((x+s*y)/np.sqrt(2)) for s in (1,-1)]
    for vec, expected in zip(balanced,[0,1]):
        compare("balanced control", prob(m.P-m.Q,vec))
        compare("balanced response", prob(J,U@vec@adj(U)), expected)
    # One empty level permits a hidden change at fixed AB and BC.
    a = (m.ket(0,0,2)+m.ket(1,1,2))/np.sqrt(2)
    b1 = m.S@a
    alpha = np.pi/3
    def ray(t):
        return ((a+b1)+np.exp(1j*t)*(a-b1))/2
    before = pure(ray(alpha))
    after = pure(m.gate([0,-2*alpha,0,0])@ray(alpha))
    compare("one empty rank", np.linalg.eigvalsh(middle(before,3)), [0,.5,.5])
    compare("one empty score", [prob(m.P,before),prob(m.Q,before)], [.5,1/6])
    compare("hidden change", pairs(before), pairs(after))
    compare("hidden distance", distance(before,after), np.sqrt(3)/2)
    reject("positivity", lambda: density(1.1*pure(x)-.1*pure(y)))
    reject("support", lambda: compare("support", J@pure(m.ket(0,1,0))))
    reject("phase substitution", lambda: compare("phase substitution", m.S@minus@m.S, U@minus@adj(U)))
    reject("wrong probability", lambda: compare("wrong probability", prob(J,U@prod@adj(U)), .50))
    return ans


def entangled():
    m = Model(4)
    R = np.diag([1.,1.,0.,0.])
    L = embed(R)
    J = m.I-L
    A = L@(8*m.P+5*m.Q)@L
    val, vec = np.linalg.eigh(A)
    compare("compressed spectrum", val, [0]*56 + [1.5,1.5,2.5,2.5,4,4,5,5])
    W = np.column_stack([sum(2*m.ket(i,i,k)+m.ket(k,i,i) for i in (0,1))/np.sqrt(14)
                         for k in (0,1)])
    compare("top space", W@adj(W), vec[:,-2:]@adj(vec[:,-2:]))
    for i,j in product(range(2),repeat=2):
        expected = 5*float(i==j)*R
        expected[j,i] += 4
        compare("marginal inverse", middle(np.outer(W[:,i],W[:,j]),4),expected/14)
    states = [np.diag([1.,0.]), np.eye(2)/2, pure(np.array([3,1j])/np.sqrt(10))]
    frame = random_frame(4)
    G = np.kron(frame, np.kron(frame.conj(),frame))
    count = 0
    for sig, g in product(states,[m.I,G]):
        rho = g@W@sig@adj(W)@adj(g)
        jr = g@J@adj(g)
        density(rho)
        compare("entangled scores", [prob(m.P,rho),prob(m.Q,rho)], [25/56,16/56])
        compare("identity", m.I@rho@m.I, rho)
        compare("entangled weights", 4*m.weights(rho,jr), [162/175,2/63])
        for a,b,c,e in product([0.,.71,np.pi],repeat=4):
            U = m.gate([a,b,c,e])
            out = U@rho@adj(U)
            u,v = a-c,b-e
            expected = 162/175*np.sin(u/2)**2+2/63*np.sin(v/2)**2
            compare("rank-two response", prob(jr,out), expected)
            # Compute spectrum independently in a frame diagonalizing the logical density.
            D = abs(1.2+1.8*np.exp(1j*u))**2
            F = abs(2/3+np.exp(1j*v)/3)**2
            old = [((1-w)*(D+F)/2 + w*D)/14 for w in np.linalg.eigvalsh(sig)]
            spectrum = np.linalg.eigvalsh(middle(out,4))
            compare("spectrum", spectrum, sorted(old+[expected/2]*2))
            compare("output rank", sum(spectrum > 1e-10), 2 if a==c and b==e else 4)
            if a==0 and c==0:
                compare("odd trace distance",distance(middle(out,4),middle(rho,4)),expected)
            count += 1
    return count


def non_symmetric():
    # Additional diagnostic after the initial run. Construct a rank-three witness
    # using a real reflection restricted to the two-dimensional active coordinates.
    m = Model(4)
    x = (1 + np.sqrt(7))/3
    bases = []
    for k in range(4):
        a = sum(m.ket(i,i,k) for i in range(4))/2
        b = m.S@a
        bases.append(np.column_stack(((a+b)/np.sqrt(2.5), (a-b)/np.sqrt(1.5))))
    psi = (3*m.ket(0,0,0)+2*m.ket(1,1,0)+m.ket(0,1,1))/np.sqrt(14)
    target = psi + sum((x-2)*m.ket(i,i,0)-(x+1)*m.ket(0,i,i)
                       for i in range(4))/np.sqrt(14)
    compare("target norm", np.vdot(target,target), 1)
    direction = adj(bases[0])@(psi-target)
    direction /= np.linalg.norm(direction)
    V = m.I - 2*sum(pure(B@direction) for B in bases)
    compare("rank three gate", adj(V)@V, m.I)
    compare("rank three vector", V@psi, target)
    compare("rank three", np.linalg.matrix_rank(middle(pure(V@psi),4), tol=1e-10), 3)
    if np.linalg.norm(V@m.S-m.S@V) < .01:
        raise RuntimeError("Expected broken exchange symmetry")
    # The repeated 2-by-2 matrix is in the two-projector algebra. Verify by fitting.
    spanning = np.column_stack([A.ravel() for A in [m.I,m.P,m.Q,m.P@m.Q,m.Q@m.P]])
    fit = np.linalg.lstsq(spanning,V.ravel(),rcond=None)[0]
    compare("in algebra", spanning@fit,V.ravel())
    # Balanced mixture as an input to a nonunitary exchange-covariant channel.
    state = pure(psi)
    avg = (state+m.S@state@m.S)/2
    def channel(rho):
        return sum(F@rho@F for F in [m.P,m.I-m.P,m.Q,m.I-m.Q])/2
    compare("balanced channel", middle(channel(state),4),middle(channel(avg),4))
    compare("balanced q4", prob(m.P-m.Q,avg))
    compare("rank after channel", np.linalg.matrix_rank(middle(channel(state),4),tol=1e-10),4)


if __name__ == "__main__":
    n = tests()
    values = qutrits()
    n4 = entangled()
    non_symmetric()
    print("Two-sector comparisons", n)
    print("Qutrit probabilities (+, -, equal mixture, product)", values)
    print("Four-level spectral comparisons", n4)
    print("Additional controls: asymmetric unitary rank 3, averaged channel rank 4")
    print("Rejected controls", ", ".join(rejected))
    print("Maximum absolute residual %.3g" % max(errors.values()))
    print("PASS")
