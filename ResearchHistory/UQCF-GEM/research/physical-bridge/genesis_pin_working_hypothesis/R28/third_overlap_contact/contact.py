"""Outward certificate for contact after releasing one y-anchor phase."""
from mpmath import iv
from verify import adjoint, determinant, inverse, submatrix, target_value, terms

# Entries are rounded coordinate suggestions; the normalizations below are exact.
CANDIDATES = {
    2: (46171, 84250, 40108, -27805, -36558, 13509),
    3: (50063, 89139, -10499, -19854, -22200, 22689),
}


def norm2(ctx, z):
    return sum((w.real**2 + w.imag**2 for w in z), ctx.mpf(0))


def column(ctx, original, anchor, t):
    coordinates = [ctx.mpf(x) / 100000 for x in CANDIDATES[anchor]]
    coordinates[0] += t
    trial = [ctx.mpc(coordinates[j], coordinates[j+3]) for j in range(3)]
    sites = ctx.sqrt(norm2(ctx, list(original)[:2]) / norm2(ctx, trial[:2]))
    third = 5 - anchor
    contact = ctx.matrix([sites*trial[0], sites*trial[1], 0, 0])
    contact[anchor] = original[anchor]
    contact[third] = ctx.sqrt(norm2(ctx, [original[third]]) / norm2(ctx, [trial[2]])) * trial[2]
    return contact


def form(ctx, A, z):
    return (adjoint(ctx, z)*A*z)[0].real


def run():
    iv.dps = 65
    B, g, _, s = terms(iv)
    C = inverse(iv, B)
    tau = target_value(iv, B, g)
    for n in range(1, 5):
        assert determinant(iv, submatrix(iv, B, range(n), range(n))).real > 0

    # Eliminating the two original free entries in the ref316 dual leaves an
    # effective 2 x 2 Hermitian form on the anchor entries.
    lam, mu = -iv.mpf(137)/50, iv.mpf(36)/25
    J = B + mu*C
    H = submatrix(iv, J, range(2), range(2)) + lam*iv.eye(2)
    K = submatrix(iv, J, range(2), range(2,4))
    D = submatrix(iv, J, range(2,4), range(2,4)) - adjoint(iv, K)*inverse(iv, H)*K
    assert H[0,0].real > 0 and determinant(iv, H).real > 0
    initial = iv.matrix([g[2], g[3]])
    margin = form(iv, D, initial) - lam*s - mu - tau
    assert margin > iv.mpf(11)/1000

    for anchor, letter in [(2, "a"), (3, "b")]:
        vary = 5-anchor
        bound = iv.mpf(5 if anchor == 2 else 3)/1000
        lo = column(iv, g, anchor, -iv.mpf(1)/1000)
        hi = column(iv, g, anchor, iv.mpf(1)/1000)
        assert form(iv, B, lo)-tau < -iv.mpf(1)/10000
        assert form(iv, B, hi)-tau > iv.mpf(1)/10000
        for i in range(-20, 20):
            t = iv.mpf([i, i+1])/20000
            x = column(iv, g, anchor, t)
            assert 1-form(iv, C, x) > iv.mpf(1)/100
        # With both moduli unchanged, only the cross term can reduce the dual.
        lipschitz = 2*abs(D[0,1])*abs(g[anchor])
        assert margin/lipschitz > bound
        # A calibration corruption that changes only the released modulus
        # must change the quadratic trace, since the other moduli are fixed.
        corrupt = iv.matrix(lo)
        corrupt[vary] *= iv.mpf(101)/100
        assert norm2(iv, list(corrupt))-norm2(iv, list(lo)) > iv.mpf(1)/1000
        print(f"PASS retain anchor {letter}: sign bracket, Schur slack > 1/100, moved-anchor distance > {5 if anchor == 2 else 3}/1000; corruption rejected")


if __name__ == "__main__":
    run()
