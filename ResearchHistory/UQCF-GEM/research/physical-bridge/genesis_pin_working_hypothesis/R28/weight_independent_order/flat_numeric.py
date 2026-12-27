"""Finite numerical checks only. Run with Python, NumPy and assertions enabled."""
from itertools import combinations, product
import numpy as np

TOL = 1e-9
PAIRS = list(combinations(range(5), 2))
H, A, Y, B, Z = range(5)


def frame(last):
    v = np.array([[1, 0, 0], [2, 1, 0], [1, 0, 1],
                  [1, 1j, 1j], [1, -1j, last]], complex).T
    return v / np.linalg.norm(v, axis=0)


def overlaps(v):
    return abs(v.conj().T @ v)**2


def weights(matrix, target, top):
    b = np.linalg.solve(matrix, target)
    w = b / target if top else b
    assert min(w) > TOL
    return w / sum(w)


def matches(x, labels):
    for i, j in PAIRS:
        delta = x[i] - x[j]
        if labels[i] == labels[j]:
            if abs(delta) > TOL:
                return False
        elif delta * np.sign(labels[i] - labels[j]) <= TOL:
            return False
    return True


def top_sector(v, w):
    f = (v * w) @ v.conj().T
    t, u = np.linalg.eigh(f)
    assert t[-1] > 0.5 + TOL
    return np.outer(u[:, -1], u[:, -1].conj())


def distance(x):
    return abs(np.linalg.eigvalsh(x)).sum() / 2


def gains(v, p, i, j):
    q = np.eye(len(p)) - p
    x = np.outer(v[:, i], v[:, i].conj()) - np.outer(v[:, j], v[:, j].conj())
    g = abs(np.trace(p @ x))
    block = distance(p @ x @ p + q @ x @ q)
    return g, block - g, distance(x) - block


if __name__ == '__main__':
    src, mirror = frame(1j), frame(-1j)
    W = overlaps(src)
    G = np.sqrt(W)
    v = np.linalg.cholesky(G).T
    count = tied = 0
    for labels in product(range(5), repeat=5):
        if set(labels) != set(range(max(labels) + 1)):
            continue
        target = 1 + 1e-4 * np.array(labels)
        w = weights(W, target, False)
        m = np.diag(v.T @ ((v * w) @ v.T) @ v)
        assert matches(m, labels)
        p = top_sector(v, weights(G, target, True))
        probs = np.diag(v.T @ p @ v)
        assert matches(probs, labels)
        assert min(probs) > 1 / np.sqrt(3) + TOL
        for i, j in PAIRS:
            g, mid, last = gains(v, p, i, j)
            assert abs(g - abs(probs[i] - probs[j])) <= TOL
            assert mid > TOL and last > TOL
        count += 1
        tied += labels[B] == labels[Z]
    assert (count, tied) == (541, 75)
    print('PASS 541 weak orders per construction, 75 with b=z, 5410 pair checks')

    for x in (src, mirror, v):
        assert np.max(abs(overlaps(x) - W)) <= TOL
        p = np.outer(x[:, H], x[:, H].conj())
        for j in (B, Z):
            g, mid, last = gains(x, p, A, j)
            assert abs(g - 7/15) <= TOL
            assert mid > 1/600 + TOL
            assert last >= np.sqrt(2/3) - 2/3 - TOL
    print('PASS 3 frames, 6 anchored pairs')

    for matrix, top in [(W, False), (G, True)]:
        w = weights(matrix, np.ones(5), top)
        w[H] += 0.01
        w /= sum(w)
        values = np.diag(v.T @ top_sector(v, w) @ v) if top else W @ w
        assert not matches(values, (0,) * 5)
    print('PASS 2 perturbed flat orders rejected, tolerance 1e-9')
