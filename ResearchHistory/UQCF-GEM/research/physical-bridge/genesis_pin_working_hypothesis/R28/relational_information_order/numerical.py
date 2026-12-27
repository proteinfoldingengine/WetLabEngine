"""Finite checks of the five-ray restrictions. No extrapolation to other realizations."""
from itertools import combinations

import numpy as np

SEED, TRIALS, TOL = 20261227, 100, 1e-9
H, A, Y, B, Z = range(5)
W = np.array([
    [1, 4/5, 1/2, 1/3, 1/3],
    [4/5, 1, 2/5, 1/3, 1/3],
    [1/2, 2/5, 1, 1/3, 1/3],
    [1/3, 1/3, 1/3, 1, 1/9],
    [1/3, 1/3, 1/3, 1/9, 1],
])


def normalize(x):
    return x / np.linalg.norm(x, axis=0)


def complex_frame(last):
    return normalize(np.array([[1, 0, 0], [2, 1, 0], [1, 0, 1],
                               [1, 1j, 1j], [1, -1j, last]], complex).T)


def distance(delta):
    return np.abs(np.linalg.eigvalsh(delta)).sum() / 2


def check(v, order):
    """Columns are rephased and permuted. Labels enter only in validation."""
    gram = v.conj().T @ v
    weights = np.abs(gram)**2
    if not np.allclose(weights, W[np.ix_(order, order)], atol=TOL, rtol=0):
        raise ValueError("wrong squared overlaps")
    d = len(v)
    eye = np.eye(d)
    vals, vecs = np.linalg.eigh(v @ v.conj().T)
    assert vals[-1] > 2.5 + TOL and vals[-2] < 2.5 - TOL
    p = np.outer(vecs[:, -1], vecs[:, -1].conj())
    q = eye - p
    residual = v.conj().T @ q @ v
    prob = 1 - residual.diagonal().real
    rays = [np.outer(x, x.conj()) for x in v.T]
    dist = np.zeros((5, 5, 4))
    for i, j in combinations(range(5), 2):
        x = rays[i] - rays[j]
        coarse = np.trace(p @ x) * p + np.trace(q @ x) * q / (d - 1)
        block = p @ x @ p + q @ x @ q
        direct = [distance(np.trace(x) * eye / d), distance(coarse),
                  distance(block), distance(x)]
        gap = abs(prob[i] - prob[j])
        det = (1 - prob[i]) * (1 - prob[j]) - abs(residual[i, j])**2
        assert det >= -TOL
        analytic = [0, gap, (gap + np.sqrt(gap**2 + 4 * max(0, det))) / 2,
                    np.sqrt(1 - weights[i, j])]
        np.testing.assert_allclose(direct, analytic, atol=TOL, rtol=0)
        dist[i, j] = dist[j, i] = direct

    inv = np.argsort(order)
    dist = dist[inv][:, inv]
    gains = np.diff(dist, axis=2)
    assert gains.min() >= -TOL
    assert gains[H, B, 0] > 1/10
    assert gains[B, :, 1].max() > 1/320
    assert gains[H, Y, 2] > (np.sqrt(2) - 1) / 2
    D = np.sqrt(2/3)
    last = (np.sqrt((1 + D)/2) / 3 - np.sqrt((1 - D)/2))**2 / D
    assert any(gains[i, j, 0] > 1/16 and gains[i, j, 1] > 1/2720
               and gains[i, j, 2] >= last - TOL
               for i in (H, A) for j in (B, Z))
    return dist


if __name__ == "__main__":
    rng = np.random.default_rng(SEED)
    frames = [complex_frame(1j), complex_frame(-1j),
              normalize(np.linalg.cholesky(np.sqrt(W)).T)]
    for v in frames:
        ref = check(v, np.arange(5))
        for _ in range(TRIALS):
            shape = (len(v), len(v))
            u, _ = np.linalg.qr(rng.normal(size=shape) + 1j * rng.normal(size=shape))
            phase = np.exp(2j * np.pi * rng.random(5))
            order = rng.permutation(5)
            actual = check(((u @ v) * phase)[:, order], order)
            np.testing.assert_allclose(actual, ref, atol=TOL, rtol=0)
        for col, other in [(H, A), (B, Z)]:
            bad = v.copy()
            bad[:, col] += 0.1 * v[:, other]
            try:
                check(normalize(bad), np.arange(5))
            except ValueError as exc:
                assert str(exc) == "wrong squared overlaps"
            else:
                raise AssertionError("accepted altered overlaps")
    print(f"PASS 3 frames, {3 * TRIALS} transformed frames, 6 rejected perturbations")
    print(f"seed={SEED}, absolute tolerance={TOL:g}, finite checks only")
