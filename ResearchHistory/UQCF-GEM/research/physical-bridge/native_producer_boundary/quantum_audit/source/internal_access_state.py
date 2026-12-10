"""Exact predictive-state and internal-access controls for the qutrit closure carrier."""
from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import sqrt
from typing import Iterable, Sequence

F = Fraction
Matrix2 = tuple[tuple[Fraction, Fraction], tuple[Fraction, Fraction]]
Vector2 = tuple[Fraction, Fraction]
State3 = tuple[Fraction, Fraction, Fraction]

I2: Matrix2 = ((F(1), F(0)), (F(0), F(1)))
M_PLUS: Matrix2 = ((F(1, 2), F(-1, 3)), (F(0), F(2, 3)))
M_MINUS: Matrix2 = ((F(1, 2), F(0)), (F(-1, 3), F(2, 3)))
INITIAL: Vector2 = (F(0), F(1))

# Linear action on q=(x^2,xy,y^2).
T_PLUS = (
    (F(1, 4), F(-1, 3), F(1, 9)),
    (F(0), F(1, 3), F(-2, 9)),
    (F(0), F(0), F(4, 9)),
)
T_MINUS = (
    (F(1, 4), F(0), F(0)),
    (F(-1, 6), F(1, 3), F(0)),
    (F(1, 9), F(-4, 9), F(4, 9)),
)


def matmul(a: Matrix2, b: Matrix2) -> Matrix2:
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


def matvec(a: Matrix2, v: Vector2) -> Vector2:
    return (
        a[0][0] * v[0] + a[0][1] * v[1],
        a[1][0] * v[0] + a[1][1] * v[1],
    )


def amplitude(symbol: int) -> Matrix2:
    if symbol == 1:
        return M_PLUS
    if symbol == -1:
        return M_MINUS
    raise ValueError("symbol must be +1 or -1")


def word_amplitude(word: Sequence[int]) -> Matrix2:
    out = I2
    for symbol in word:
        out = matmul(amplitude(symbol), out)
    return out


def branch_vector(word: Sequence[int]) -> Vector2:
    return matvec(word_amplitude(word), INITIAL)


def subnormalized_state(word: Sequence[int]) -> State3:
    x, y = branch_vector(word)
    return x * x, x * y, y * y


def branch_weight(word: Sequence[int]) -> Fraction:
    q = subnormalized_state(word)
    return q[0] + q[2]


def normalized_state(word: Sequence[int]) -> State3:
    q = subnormalized_state(word)
    weight = q[0] + q[2]
    return tuple(value / weight for value in q)  # type: ignore[return-value]


def state_update(matrix: tuple[tuple[Fraction, Fraction, Fraction], ...], q: State3) -> State3:
    return tuple(
        sum(matrix[row][column] * q[column] for column in range(3))
        for row in range(3)
    )  # type: ignore[return-value]


def net_holonomy_residue(word: Iterable[int], order: int = 24) -> int:
    return sum(word) % order


def _prime_exponent(integer: int, prime: int) -> int:
    value = abs(integer)
    exponent = 0
    while value and value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def history_length_from_vector(vector: Vector2) -> int:
    """Recover word length from the 3-adic denominator of the positive y coordinate."""
    _, y = vector
    if y <= 0:
        raise ValueError("reachable branch vectors have positive y coordinate")
    return _prime_exponent(y.denominator, 3)


def decode_word_from_vector(vector: Vector2) -> tuple[int, ...]:
    """Exactly decode a reachable history from its subnormalized branch vector."""
    length = history_length_from_vector(vector)
    scale = 6 ** length
    scaled_x = vector[0] * scale
    scaled_y = vector[1] * scale
    if scaled_x.denominator != 1 or scaled_y.denominator != 1:
        raise ValueError("vector is not in the reachable rational lattice")
    x, y = int(scaled_x), int(scaled_y)
    reverse_word: list[int] = []

    for _ in range(length):
        if x % 3 == 0:
            # Last map was 6 M_MINUS = [[3,0],[-2,4]].
            symbol = -1
            previous_x = x // 3
            numerator = y + 2 * previous_x
            if numerator % 4:
                raise ValueError("invalid minus predecessor")
            previous_y = numerator // 4
        else:
            # Last map was 6 M_PLUS = [[3,-2],[0,4]].
            symbol = 1
            if y % 4:
                raise ValueError("invalid plus predecessor y")
            previous_y = y // 4
            numerator = x + 2 * previous_y
            if numerator % 3:
                raise ValueError("invalid plus predecessor x")
            previous_x = numerator // 3
        reverse_word.append(symbol)
        x, y = previous_x, previous_y

    if (x, y) != (0, 1):
        raise ValueError("decoded history does not return to the Genesis carrier")
    return tuple(reversed(reverse_word))


def words_up_to(depth: int) -> list[tuple[int, ...]]:
    return [
        word
        for length in range(depth + 1)
        for word in product((1, -1), repeat=length)
    ]


def _fraction_rank(rows: list[list[Fraction]]) -> int:
    matrix = [row[:] for row in rows]
    if not matrix:
        return 0
    row_count, column_count = len(matrix), len(matrix[0])
    rank = 0
    column = 0
    while rank < row_count and column < column_count:
        pivot = next(
            (index for index in range(rank, row_count) if matrix[index][column]),
            None,
        )
        if pivot is None:
            column += 1
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        pivot_value = matrix[rank][column]
        matrix[rank] = [value / pivot_value for value in matrix[rank]]
        for index in range(row_count):
            if index == rank or not matrix[index][column]:
                continue
            factor = matrix[index][column]
            matrix[index] = [
                matrix[index][j] - factor * matrix[rank][j]
                for j in range(column_count)
            ]
        rank += 1
        column += 1
    return rank


def hankel_rank(depth: int) -> int:
    words = words_up_to(depth)
    rows = [
        [branch_weight(prefix + suffix) for suffix in words]
        for prefix in words
    ]
    return _fraction_rank(rows)


def rank_three_minor() -> Fraction:
    prefixes = ((), (1,), (1, 1))
    suffixes = ((), (1,), (-1,))
    matrix = [
        [branch_weight(prefix + suffix) for suffix in suffixes]
        for prefix in prefixes
    ]
    # 3x3 determinant.
    a, b, c = matrix[0]
    d, e, f = matrix[1]
    g, h, i = matrix[2]
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def conditioned_effect_probability(effect: Matrix2, word: Sequence[int]) -> Fraction:
    q = normalized_state(word)
    # Tr(E rho) for real symmetric matrices encoded as (rho00,rho01,rho11).
    return effect[0][0] * q[0] + (effect[0][1] + effect[1][0]) * q[1] + effect[1][1] * q[2]


def scale_invariant_probability(effect: Matrix2, tau: State3, scale: Fraction) -> tuple[Fraction, Fraction]:
    def conditional(state: State3) -> Fraction:
        trace = state[0] + state[2]
        numerator = (
            effect[0][0] * state[0]
            + (effect[0][1] + effect[1][0]) * state[1]
            + effect[1][1] * state[2]
        )
        return numerator / trace

    scaled = tuple(scale * value for value in tau)
    return conditional(tau), conditional(scaled)  # type: ignore[arg-type]


def geometry_probe_gap() -> float:
    """Probe gap between residue 0 and residue -1 for H=R(pi/12) on the active plane."""
    return (2.0 - sqrt(3.0)) / 4.0


def result_packet(decoder_depth: int = 10) -> dict[str, object]:
    checked = 0
    for length in range(decoder_depth + 1):
        for word in product((1, -1), repeat=length):
            if decode_word_from_vector(branch_vector(word)) != word:
                raise AssertionError("history decoder failed")
            checked += 1

    empty: tuple[int, ...] = ()
    reverse = (-1,)
    reverse_24 = (-1,) * 24
    effect = ((F(1, 2), F(0)), (F(0), F(1)))
    p0, p1 = scale_invariant_probability(effect, subnormalized_state(empty), F(4, 9))

    return {
        "hankel_rank_depth_2": hankel_rank(2),
        "hankel_rank_depth_3": hankel_rank(3),
        "rank_three_minor": rank_three_minor(),
        "decoded_words_checked": checked,
        "empty_normalized_state": normalized_state(empty),
        "reverse_normalized_state": normalized_state(reverse),
        "reverse_weight": branch_weight(reverse),
        "reverse_residue": net_holonomy_residue(reverse),
        "reverse_24_same_normalized_state": normalized_state(reverse_24) == normalized_state(empty),
        "reverse_24_same_residue": net_holonomy_residue(reverse_24) == net_holonomy_residue(empty),
        "reverse_24_weight": branch_weight(reverse_24),
        "scale_invariant_effect_probability": p0 == p1,
        "effect_probability": p0,
        "geometry_probe_gap": geometry_probe_gap(),
    }
