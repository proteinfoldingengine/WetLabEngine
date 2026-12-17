"""Blind component checks on the inherited 33-site model. Python and NumPy.

The classifier receives an unordered collection of pair matrices and opaque
site tokens for their endpoints. It does not receive occupations, original
indices, group membership, component count, phases, or global-state labels.
Local qubit factors and repeated identification of each endpoint are inputs.
No inference from a bare abstract four-dimensional density is claimed.
"""
from itertools import combinations
import numpy as np

SEED, TRIALS, TOL = 16122704, 24, 1e-10


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def close(actual, expected):
    err = np.max(np.abs(np.asarray(actual) - expected))
    require(np.isfinite(err) and err < TOL, ("residual", err))


def blind(edges, rho):
    """Find connected components using only rank-two pair support."""
    eig = np.linalg.eigvalsh(rho)
    require(eig.min() >= -TOL, "nonpositive pair")
    close(eig.sum(axis=1), 1.)
    ranks = np.sum(eig > TOL, axis=1)
    adj = {v: set() for v in np.unique(edges)}
    for (i, j), rank in zip(edges, ranks):
        if rank == 2:
            adj[i].add(j)
            adj[j].add(i)
    parts = set()
    free = set(adj)
    while free:
        todo = {free.pop()}
        group = set()
        while todo:
            v = todo.pop()
            group.add(v)
            todo.update(adj[v] & free)
            free.difference_update(adj[v])
        parts.add(frozenset(group))
    # Independent diagnostic of deviations from the product of the singles.
    tensor = rho.reshape(-1, 2, 2, 2, 2)
    first = np.trace(tensor, axis1=2, axis2=4)
    second = np.trace(tensor, axis1=1, axis2=3)
    prod = np.einsum("nij,nkl->nikjl", first, second).reshape(-1, 4, 4)
    distance = np.abs(np.linalg.eigvalsh(rho - prod)).sum(axis=1)/2
    return parts, ranks, distance, first, second


def random_frames(rng, n):
    """Independent complex qubit bases, consistent only at the same site."""
    v = rng.normal(size=(n, 2)) + 1j*rng.normal(size=(n, 2))
    v /= np.linalg.norm(v, axis=1, keepdims=True)
    U = np.stack((v, v[:, ::-1].conj()*[-1, 1]), axis=2)
    close(U.conj().transpose(0, 2, 1) @ U, np.eye(2))
    return U


def main():
    rng = np.random.default_rng(SEED)
    sites = np.arange(1, 34)
    weights = sites**2 / np.sum(sites**2)
    a, b = weights[:16].sum(), weights[16:].sum()
    close([a, b], [8/67, 59/67])
    u = a*b
    # Logical order 00,01,10,11. d=P(11)=P(00), z=rho[00,11],
    # w=rho[01,10]. The last control relaxes all internal W constraints.
    cases = [
        ("product", u, 0., 0., 4),
        ("diagonal", .119, 0., 0., 4),
        ("exchange", u, 0., 1j*u/2, 4),
        ("joint", .119, .050, 0., 4),
        ("sharp-mixture", 0., 0., 0., 3),
        ("sharp-pure", 0., 0., np.sqrt(u), 2),
        ("singles-only", u, 0., 0., 4),
    ]
    all_edges = np.array(list(combinations(range(len(sites)), 2)))
    require(len(all_edges) == 528, "pair count")
    summaries = {}
    for _ in range(TRIALS):
        # Secret map from new opaque tokens to old indices (0 through 32).
        source = rng.permutation(len(sites))
        expected = {frozenset(np.flatnonzero(source < 16)),
                    frozenset(np.flatnonzero(source >= 16))}
        edges = rng.permutation(all_edges)
        i, j = edges.T
        U = random_frames(rng, len(sites))
        W = np.einsum("nij,nkl->nikjl", U[i], U[j]).reshape(-1, 4, 4)
        p, q = weights[source[i]], weights[source[j]]
        same = (source[i] < 16) == (source[j] < 16)
        require(same.sum() == 256, "internal count")
        for name, d, z, w, cross_rank in cases:
            # Direct partial traces of the two vacuum/one-excitation codes.
            # Physical pairs have diagonal 1-p-q+t,q-t,p-t,t.
            require(abs(z) <= d+TOL and abs(w)**2 <= (a-d)*(b-d)+TOL,
                    "logical positivity")
            internal = same & (name != "singles-only")
            t = np.where(internal, 0., p*q*d/u)
            even = np.where(internal, 0., np.sqrt(p*q/u)*z)
            oriented = np.where(source[i] < 16, w, np.conj(w))
            odd = np.where(internal, np.sqrt(p*q), np.sqrt(p*q/u)*oriented)
            M = np.zeros((len(edges), 4, 4), dtype=complex)
            M[:, range(4), range(4)] = np.stack((1-p-q+t, q-t, p-t, t), axis=1)
            M[:, 0, 3], M[:, 3, 0] = even, even.conj()
            M[:, 1, 2], M[:, 2, 1] = odd, odd.conj()
            rotated = W @ M @ W.conj().transpose(0, 2, 1)
            parts, ranks, dist, first, second = blind(edges, rotated)
            # Use hidden labels only to verify the returned answers.
            close(np.linalg.eigvalsh(first)[:, 0], p)
            close(np.linalg.eigvalsh(second)[:, 0], q)
            require(np.all(ranks == np.where(internal, 2, cross_rank)), "ranks")
            diff = np.abs(t-p*q)
            close(dist, np.maximum(diff, np.abs(even))+np.maximum(diff, np.abs(odd)))
            if name == "singles-only":
                require(len(parts) == 33, "no connected pairs")
                close(dist, 0.)
            elif name == "sharp-pure":
                require(parts == {frozenset(range(33))}, "pure W ambiguity")
            else:
                require(parts == expected, "blind recovery failed")
            if name == "product":
                close(dist[~same], 0.)
                close(dist[same].min(), 2/12529+4/12529**2)
            elif name != "singles-only":
                require(np.all(dist[~same] > TOL), "missed dependence")
            if name == "exchange":
                close(t[~same], (p*q)[~same])
            sizes = sorted(map(len, parts))
            summaries[name] = ("33 singletons" if len(parts) == 33 else str(sizes),
                               int(np.sum(dist[~same] > TOL)))
    print(f"seed={SEED} trials={TRIALS} tolerance={TOL:g}")
    print("Each trial uses 33 independent frames, one site permutation and all 528 pairs.")
    for name, (sizes, dep) in summaries.items():
        print(f"{name:14s} component sizes {sizes}, dependent cross pairs {dep}/272")
    print("PASS")


if __name__ == "__main__":
    main()
