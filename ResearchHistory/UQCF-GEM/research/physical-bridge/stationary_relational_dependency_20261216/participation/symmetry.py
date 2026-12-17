"""Exact three-qubit checks for symmetric pair supports and static commutators."""
from fractions import Fraction as F
from math import comb


def matrix(n, entry):
    return [[entry(i, j) for j in range(n)] for i in range(n)]


def symmetric_state(bits):
    # Average the orthogonal rank-one projectors onto the uniform weight classes.
    def entry(i, j):
        w = i.bit_count()
        return F(int(w == j.bit_count()), (bits + 1) * comb(bits, w))
    return matrix(2**bits, entry)


def discard(rho, bit):
    # Bit positions in ASB are 2, 1, 0.
    def insert(i, b):
        low = i % (1 << bit)
        return 2 * (i - low) + (b << bit) + low
    return matrix(4, lambda i, j: sum(rho[insert(i, b)][insert(j, b)] for b in (0, 1)))


def generator(x, z):
    # (xX + zZ) on the first qubit plus the same operator on the second.
    def entry(i, j):
        if i == j:
            return z * (2 - 2 * i.bit_count())
        return x * int((i ^ j).bit_count() == 1)
    return matrix(4, entry)


def commutator(rho, g):
    return [sum(rho[i][k] * g[k][j] - g[i][k] * rho[k][j] for k in range(4))
            for i in range(4) for j in range(4)]


def rank(rows):
    pivots = {}
    for row in rows:
        for i in range(len(row)):
            x = row[i]
            if not x:
                continue
            if i not in pivots:
                pivots[i] = [F(y, x) for y in row]
                break
            row = [a - x * b for a, b in zip(row, pivots[i])]
    return len(pivots)


def constraint_rank(bits, second):
    # The two swaps generate all permutations, so a jointly allowed vector has
    # constant amplitudes within each weight class. Use unnormalized classes.
    # Since both generators are real, the symmetric real and skew imaginary
    # parts of a Hermitian matrix give independent systems of equations.
    total = 0
    for sign in (1, -1):
        rows = []
        for u in range(bits + 1):
            for v in range(u + (sign < 0), bits + 1):
                def entry(i, j):
                    w = i.bit_count(), j.bit_count()
                    return int(w == (u, v)) + sign * int(w == (v, u))
                rho = matrix(2**bits, entry)
                left, right = (rho, rho) if bits == 2 else (discard(rho, 0), discard(rho, 2))
                rows.append(commutator(left, generator(0, 1)) + commutator(right, second))
        total += rank(rows)
    return total


def run():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    pair = symmetric_state(2)
    joint = symmetric_state(3)
    for bit in range(3):
        assert discard(joint, bit) == pair
    # In the 000,111 block the new eigenvalues are 1/4 +/- 1/8.
    other = [row[:] for row in joint]
    other[0][7] = other[7][0] = F(1, 8)
    assert other != joint and all(discard(other, i) == pair for i in range(3))
    z = generator(0, 1)
    assert not any(commutator(pair, z))
    for second in (generator(1, 0), generator(3, 4)):
        assert not any(commutator(pair, second))
        # After trace normalization these ranks leave dimensions 0 and 7.
        assert [constraint_rank(n, second) for n in (2, 3)] == [8, 8]
    print("Nonparallel axes | Hermitian ranks 8/9 and 8/16 | two states, all pairs P_sym/3")

    zero = matrix(4, lambda i, j: int(i == j == 0))
    plus = matrix(4, lambda i, j: F(1, 4))
    x = generator(1, 0)
    assert not any(commutator(plus, x)) and not any(commutator(zero, z))
    assert any(commutator(zero, x)) and any(commutator(plus, z))
    assert [constraint_rank(n, z) for n in (2, 3)] == [6, 6]
    product = matrix(8, lambda i, j: int(i == j == 0))
    assert all(discard(product, i) == zero for i in range(3))
    print("Parallel axes | Hermitian ranks 6/9 and 6/16 | product 000 allowed")


if __name__ == "__main__":
    run()
