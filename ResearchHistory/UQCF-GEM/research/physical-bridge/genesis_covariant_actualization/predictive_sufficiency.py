"""Exact predictive-sufficiency controls for Genesis closure histories.

The active two-dimensional carrier is the e1,e2 plane of the qutrit closure.
A '+' closure uses the forward Lüders amplitude and '-' the reverse one.
"""
from __future__ import annotations

from fractions import Fraction
from math import sqrt
from typing import Iterable, Sequence

F = Fraction
Matrix = tuple[tuple[Fraction, Fraction], tuple[Fraction, Fraction]]
Vector = tuple[Fraction, Fraction]
Density = Matrix

I2: Matrix = ((F(1), F(0)), (F(0), F(1)))
M_PLUS: Matrix = ((F(1, 2), F(-1, 3)), (F(0), F(2, 3)))
M_MINUS: Matrix = ((F(1, 2), F(0)), (F(-1, 3), F(2, 3)))
INITIAL: Vector = (F(0), F(1))
# Restriction of P1=I-|+01><+01| to span{e1,e2}.
P1_EFFECT: Matrix = ((F(1, 2), F(0)), (F(0), F(1)))


def matmul(a: Matrix, b: Matrix) -> Matrix:
    return (
        (
            a[0][0] * b[0][0] + a[0][1] * b[1][0],
            a[0][0] * b[0][1] + a[0][1] * b[1][1],
        ),
        (
            a[1][0] * b[0][0] + a[1][1] * b[1][0],
            a[1][0] * b[0][1] + a[1][1] * b[1][1],
        ),
    )


def matvec(a: Matrix, v: Vector) -> Vector:
    return (
        a[0][0] * v[0] + a[0][1] * v[1],
        a[1][0] * v[0] + a[1][1] * v[1],
    )


def amplitude(symbol: int) -> Matrix:
    if symbol == 1:
        return M_PLUS
    if symbol == -1:
        return M_MINUS
    raise ValueError("closure symbol must be +1 or -1")


def word_amplitude(word: Sequence[int]) -> Matrix:
    """Cumulative amplitude for closures applied left-to-right."""
    out = I2
    for symbol in word:
        out = matmul(amplitude(symbol), out)
    return out


def branch_vector(word: Sequence[int]) -> Vector:
    return matvec(word_amplitude(word), INITIAL)


def norm_squared(v: Vector) -> Fraction:
    return v[0] * v[0] + v[1] * v[1]


def branch_probability(word: Sequence[int]) -> Fraction:
    return norm_squared(branch_vector(word))


def conditioned_density(word: Sequence[int]) -> Density:
    v = branch_vector(word)
    p = norm_squared(v)
    if p == 0:
        raise ValueError("zero-probability history")
    return (
        (v[0] * v[0] / p, v[0] * v[1] / p),
        (v[1] * v[0] / p, v[1] * v[1] / p),
    )


def trace_matrix(a: Matrix) -> Fraction:
    return a[0][0] + a[1][1]


def expectation(effect: Matrix, rho: Density) -> Fraction:
    return trace_matrix(matmul(effect, rho))


def primitive_event_density(effect: Matrix, rho: Density, d: int = 3) -> Fraction:
    """Outcome density d/(d-1) Tr(P rho) for a corank-one event."""
    return F(d, d - 1) * expectation(effect, rho)


def net_holonomy_residue(word: Iterable[int], order: int = 24) -> int:
    return sum(word) % order


def pure_trace_distance_squared(word_a: Sequence[int], word_b: Sequence[int]) -> Fraction:
    va = branch_vector(word_a)
    vb = branch_vector(word_b)
    pa = norm_squared(va)
    pb = norm_squared(vb)
    overlap = va[0] * vb[0] + va[1] * vb[1]
    return F(1) - overlap * overlap / (pa * pb)


def frobenius_difference_squared(word_a: Sequence[int], word_b: Sequence[int]) -> Fraction:
    a = word_amplitude(word_a)
    b = word_amplitude(word_b)
    return sum((a[i][j] - b[i][j]) ** 2 for i in range(2) for j in range(2))


def fraction_text(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}" if value.denominator != 1 else str(value.numerator)


def counterexample() -> dict[str, object]:
    first = (1, 1, -1)
    second = (1, -1, 1)
    rho_first = conditioned_density(first)
    rho_second = conditioned_density(second)
    next_first = primitive_event_density(P1_EFFECT, rho_first)
    next_second = primitive_event_density(P1_EFFECT, rho_second)
    td2 = pure_trace_distance_squared(first, second)
    return {
        "first_word": first,
        "second_word": second,
        "residue": net_holonomy_residue(first),
        "first_probability": branch_probability(first),
        "second_probability": branch_probability(second),
        "probability_gap": branch_probability(first) - branch_probability(second),
        "trace_distance_squared": td2,
        "trace_distance": sqrt(float(td2)),
        "next_event_expectation_first": expectation(P1_EFFECT, rho_first),
        "next_event_expectation_second": expectation(P1_EFFECT, rho_second),
        "next_event_density_gap": next_first - next_second,
        "amplitude_gap_squared": frobenius_difference_squared(first, second),
    }
