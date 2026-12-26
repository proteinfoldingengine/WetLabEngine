"""Batch 45. Test the pairwise construction and witnesses with archived writer legs."""
import contextlib
import io
import json
from math import sqrt
from pathlib import Path
import sys
import numpy as np


def check(a, b):
    np.testing.assert_allclose(a, b, atol=1e-12, rtol=0)


def proj(v):
    return np.outer(v, v.conj())


def act(v, rho):
    return v @ rho @ v.conj().T


def distance(a, b):
    return np.abs(np.linalg.eigvalsh(a - b)).sum() / 2


def rotation(c):
    a, b = sqrt((1 + c) / 2), sqrt((1 - c) / 2)
    return np.array([[a, b, 0], [-b, a, 0], [0, 0, 1]])


def main(root):
    sys.path.insert(0, str(root / "writer_failure_control"))
    with contextlib.redirect_stdout(io.StringIO()):
        import replay as old
    k = np.kron
    I, J = np.eye(3), np.eye(5)
    z, x, u = I
    a, b, c, d, e = J
    E = proj(a) + proj(d)
    W = np.vstack(old.m.legs)
    check(W @ z, k(a, z))
    check(W @ x, (k(b, z+x) - k(d, z) + k(e, x))/2)
    check(W @ u, (k(c, z+x+u) - k(d, z) + k(e, 2*u-x))/3)
    r = (2*x-3*u)/sqrt(13)
    wr = (W @ r).reshape(5, 3)
    check(wr * sqrt(13), np.array([0*z, z+x, -z-x-u, 0*z, 2*(x-u)]))
    check(abs(np.linalg.det(wr[[1, 2, 4]] * sqrt(13))), 2)
    check(np.linalg.matrix_rank(W.reshape(5, 9)), 5)

    cosines = [1/sqrt(2), 1/sqrt(3), 1]
    phi = [(z-x)/sqrt(2), (z-sqrt(2)*x)/sqrt(3), z]
    half = sum(k(proj(p), rotation(t)) for p, t in zip(I, cosines))
    T = k(J, half)
    D = np.eye(45) - 2*k(E, k(I, proj(x)))
    for v in (T, D):
        check(v.conj().T @ v, np.eye(45))
    V = T @ D @ T.conj().T @ old.writer
    check(V, old.target)
    check(V, old.contact @ old.writer)

    def output(p, y):
        joint = (V @ k(p, y)).reshape(5, 3, 3)
        w = np.einsum("ijk,j->ik", joint, p)
        check(joint, np.einsum("ik,j->ijk", w, p))
        return w

    def record(w):
        return w @ w.conj().T

    for p, f in zip(I, phi):
        check(output(p, z), np.outer(a, f))
        check(output(p, r), wr)
        check(record(output(p, x))[3, 4], -f[1]/4)
    delta = [k(label, f-z) for f in phi[:2] for label in (a, d)]
    check(np.linalg.matrix_rank(delta), 4)

    plus, minus = (z+r)/sqrt(2), (z-r)/sqrt(2)
    def gap(p):
        return distance(record(output(p, plus)), record(output(p, minus)))
    # Pointer u yields the unchanged writer on every input.
    check(gap(u)**2, 2/13)
    check(gap(x)**2, (14-4*sqrt(2))/39)
    assert gap(x) > gap(u)
    tau = wr.T @ wr.conj()
    for f, constant in [(z, 269), (phi[0], 360)]:
        check(np.poly(proj(f)-tau), [1, 0, -105/169, -constant/2197])
    assert distance(proj(phi[0]), tau) > distance(proj(z), tau)

    # Compare the four-preparation study's two diagnostic inputs.
    def before(name):
        return act(old.run.unitary, old.run.conditions[name])
    quiet = before("quiet_x")
    initial = act(old.writer, quiet)
    active = act(V, quiet)
    ptr = old.m.pointer(quiet)
    check(initial, k(proj(a), k(ptr, proj(z))))
    check(np.diag(ptr), [0, 36/41, 5/41])
    check(np.trace(k(J, k(I, old.m.p0)) @ active), 24/41)
    check(np.trace((np.eye(45)-old.writer@old.writer.conj().T) @ active), 24/41)
    check(np.trace(k(J, k(I, proj(u)/3)) @ active), 0)
    h = sqrt(2/3)
    select = k(proj(a), proj(x))
    obs = k(select, (proj(phi[1])-proj(z))/h) - h*k(np.eye(15)-select, I)
    check(np.linalg.norm(obs, 2), 1)
    check(old.writer.conj().T @ obs @ old.writer, -h*np.eye(9))
    check(np.trace(obs @ (active-initial))/2, 12*sqrt(6)/41)
    check(distance(proj(phi[1]), proj(z)), h)
    assert 5*h/41 > 10/123

    plane = before("quiet_in_plane")
    block = plane.reshape(3, 3, 3, 3)[1, :, 1, :]
    f = phi[1]
    check(block, (81*proj(z)+5*proj(f)-6*sqrt(3)*(np.outer(z, f)+np.outer(f, z)))/116)
    diff = (act(V, plane)-act(old.writer, plane)).reshape(5, 9, 5, 9)
    reduced = np.trace(diff, axis1=1, axis2=3)
    cross = np.outer(13*sqrt(2)*a - 5*d, (1-sqrt(2)-sqrt(3))*b-sqrt(2)*e)/(696*sqrt(3))
    check(reduced, cross + cross.T)
    check(distance(reduced, 0), 11*sqrt((1-sqrt(2)-sqrt(3))**2+2)/696)

    return dict(
        amplitude_shape=list(V.shape),
        order=["PC inverse half rotation", "RC reflection", "PC half rotation"],
        independent_record_differences=4,
        record_distance_squared=["2/13", "(14-4 sqrt(2))/39"],
        carrier_characteristic_constants=["-269/2197", "-360/2197"],
        quiet_x=dict(next_gate="24/41", outside_range="24/41", hit="0"),
        distance_lower_bounds=dict(
            omit_carrier_or_preprocess_only="12 sqrt(6)/41",
            omit_pointer="5 sqrt(2/3)/41",
            omit_record="11 sqrt((1-sqrt(2)-sqrt(3))^2 + 2)/696"),
        absolute_tolerance=1e-12)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print(json.dumps(main(Path(sys.argv[1]).resolve()), indent=2))
