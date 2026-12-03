"""Branch-weight access no-go controls for the Genesis closure model."""
from __future__ import annotations

from fractions import Fraction
from math import sqrt
from typing import Sequence

from internal_access_state import (
    F,
    M_MINUS,
    M_PLUS,
    Matrix2,
    State3,
    branch_weight,
    subnormalized_state,
)


def trace_state(state: State3) -> Fraction:
    return state[0] + state[2]


def apply_kraus(kraus: Matrix2, state: State3) -> State3:
    """Apply K tau K^T to a real symmetric state encoded as (a,b,d)."""
    a, b, d = state
    k00, k01 = kraus[0]
    k10, k11 = kraus[1]
    out00 = k00 * k00 * a + 2 * k00 * k01 * b + k01 * k01 * d
    out01 = k00 * k10 * a + (k00 * k11 + k01 * k10) * b + k01 * k11 * d
    out11 = k10 * k10 * a + 2 * k10 * k11 * b + k11 * k11 * d
    return out00, out01, out11


def normalized(state: State3) -> State3:
    weight = trace_state(state)
    if weight <= 0:
        raise ValueError("state must have positive trace")
    return tuple(value / weight for value in state)  # type: ignore[return-value]


def conditional_kraus_probability(kraus: Matrix2, state: State3) -> Fraction:
    return trace_state(apply_kraus(kraus, state)) / trace_state(state)


def cp_scale_control(kraus: Matrix2, state: State3, scale: Fraction) -> dict[str, object]:
    if scale <= 0:
        raise ValueError("scale must be positive")
    scaled = tuple(scale * value for value in state)
    output = apply_kraus(kraus, state)
    scaled_output = apply_kraus(kraus, scaled)  # type: ignore[arg-type]
    return {
        "probability_equal": conditional_kraus_probability(kraus, state)
        == conditional_kraus_probability(kraus, scaled),  # type: ignore[arg-type]
        "normalized_output_equal": normalized(output) == normalized(scaled_output),
        "output_scales_linearly": scaled_output
        == tuple(scale * value for value in output),
    }


def apply_kraus_sequence(sequence: Sequence[Matrix2], state: State3) -> State3:
    out = state
    for kraus in sequence:
        out = apply_kraus(kraus, out)
    return out


def sequence_scale_control(sequence: Sequence[Matrix2], state: State3, scale: Fraction) -> bool:
    scaled = tuple(scale * value for value in state)
    first = apply_kraus_sequence(sequence, state)
    second = apply_kraus_sequence(sequence, scaled)  # type: ignore[arg-type]
    return normalized(first) == normalized(second)


def reverse_weight(depth: int) -> Fraction:
    if depth < 0:
        raise ValueError("depth must be nonnegative")
    return F(4, 9) ** depth


def coherent_overlap(weight_a: Fraction, weight_b: Fraction) -> float:
    """Overlap of sqrt(p)|0>+sqrt(1-p)|1> amplitude-reference states."""
    pa, pb = float(weight_a), float(weight_b)
    if not (0.0 <= pa <= 1.0 and 0.0 <= pb <= 1.0):
        raise ValueError("weights must lie in [0,1]")
    return sqrt(pa * pb) + sqrt((1.0 - pa) * (1.0 - pb))


def helstrom_error(overlap: float, copies: int = 1) -> float:
    """Minimum equal-prior binary error for two pure states with given overlap."""
    if copies < 1:
        raise ValueError("copies must be positive")
    effective_squared = overlap ** (2 * copies)
    return (1.0 - sqrt(max(0.0, 1.0 - effective_squared))) / 2.0


def result_packet() -> dict[str, object]:
    tau = subnormalized_state((1, -1, 1))
    one_step = cp_scale_control(M_PLUS, tau, F(7, 13))
    sequence = sequence_scale_control((M_PLUS, M_MINUS, M_PLUS), tau, F(11, 17))

    p0 = reverse_weight(0)
    p1 = reverse_weight(1)
    overlap = coherent_overlap(p0, p1)

    all_positive = True
    for n in range(9):
        for m in range(n + 1, 9):
            if coherent_overlap(reverse_weight(n), reverse_weight(m)) <= 0.0:
                all_positive = False

    return {
        "cp_probability_scale_invariant": one_step["probability_equal"],
        "cp_output_scale_invariant": one_step["normalized_output_equal"],
        "cp_output_linear": one_step["output_scales_linearly"],
        "adaptive_sequence_scale_invariant": sequence,
        "reverse_weight_0": p0,
        "reverse_weight_1": p1,
        "coherent_overlap_0_1": overlap,
        "one_copy_helstrom_error": helstrom_error(overlap, 1),
        "ten_copy_helstrom_error": helstrom_error(overlap, 10),
        "finite_family_overlaps_positive": all_positive,
        "exact_single_copy_discrimination": overlap == 0.0,
        "minimum_orthogonal_labels_for_25_histories": 25,
    }
