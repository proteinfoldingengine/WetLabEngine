"""Coordinator supplement. Run next to verify.py with Python 3 and SymPy."""
from sympy import Matrix, eye, sqrt, expand, expand_complex
from verify import w, frames, kron, clean, eq


def enumerate_symmetries(rays):
    # All overlaps are nonzero here. Take the first ray as phase reference.
    # Preserving triangles through it is necessary and sufficient for a
    # permutation to preserve the complex Gram matrix up to rephasing.
    n = len(rays)
    coordinates = Matrix.hstack(*rays)
    gram = clean(coordinates.H * coordinates)
    assert all(gram)
    colors = [Matrix(n, n, lambda i, j:
                     expand(gram[a, i] * gram[i, j] * gram[j, a]))
              for a in range(n)]

    def extend(p):
        k = len(p)
        if k == n:
            yield tuple(p)
            return
        for j in range(n):
            if j in p:
                continue
            if k and any(colors[0][l, k] != colors[p[0]][t, j]
                         for l, t in enumerate(p + [j])):
                continue
            yield from extend(p + [j])

    return gram, list(extend([]))


def rectangular(z):
    return expand(expand_complex(z))


def check(partner):
    rays = [clean((sqrt(3) * kron(U[:, 0], eye(2)[:, 0])
                   + w**k * kron(U[:, partner], eye(2)[:, 1])) / 2)
            for U in frames for k in range(3)]
    gram, symmetries = enumerate_symmetries(rays)
    ids = [0, 1, 3, 4]  # a spanning basis, used only for reconstruction
    inverse = Matrix.hstack(*[rays[i] for i in ids]).inv().applyfunc(rectangular)
    # On reordering, a new permutation p must be the old one in the
    # new coordinates. Also rephase to test the choice of Gram gauge.
    order = [7, 2, 9, 4, 0, 11, 1, 8, 3, 6, 5, 10]
    modified = [clean(w**(j % 3) * rays[i]) for j, i in enumerate(order)]
    _, renamed = enumerate_symmetries(modified)
    assert {tuple(order.index(p[i]) for i in order)
            for p in symmetries} == set(renamed)
    for p in symmetries:
        # Fix phase on the first ray. Reconstruct every other phase by
        # matching its overlap against the first ray.
        images = []
        for i, j in enumerate(p):
            z = gram[p[0], j]
            phase = expand(gram[0, i] * z.conjugate() / expand(z * z.conjugate()))
            eq(phase * phase.conjugate(), 1)
            images.append(clean(phase * rays[j]))
        U = clean(Matrix.hstack(*[images[i] for i in ids]) * inverse)
        eq(U.H * U, eye(4))
        eq(U * Matrix.hstack(*rays), Matrix.hstack(*images))
        # Regroup the two first-factor indices into one row index.
        # The resulting matrix has rank one precisely for a simple tensor.
        reshaped = Matrix(4, 4, lambda i, j:
                          U[2*(i//2) + j//2, 2*(i%2) + j%2])
        assert reshaped.rank() == 1
    assert len(symmetries) == 36
    print(("Orthogonal" if partner else "Equal") +
          " partners: 36 projective unitary symmetries, all products. Relabeling and rephasing passed.")


if __name__ == '__main__':
    from verify import R, S, marginal, kron, diag, trace, zeros
    CZ = diag(1, 1, 1, -1)
    eq(CZ * kron(R, eye(2)) * CZ, kron(R, eye(2)))
    for op, mixed in [(R, False), (S, True)]:
        U = clean(CZ * kron(op, eye(2)) * CZ)
        part = clean(U - kron(eye(2), marginal(U, 1))/2
                     - kron(marginal(U, 0), eye(2))/2 + trace(U)*eye(4)/4)
        assert (part != zeros(4)) == mixed
    print("Under CZ only S tensor I has a mixed component of the two tested generators.")
    check(0)
    check(1)
    e = [eye(4)[:, i] for i in range(4)]
    five = [clean((e[0] + w**i * e[1])/sqrt(2)) for i in range(3)]
    five += [(e[0] + e[i])/sqrt(2) for i in (2, 3)]
    _, group = enumerate_symmetries(five)
    assert len(group) == 6 and (1, 2, 0, 3, 4) in group
    print("Five rays: 6 permutations, including the obstructing three-cycle.")
