#!/usr/bin/env python3
"""Independent exact replication of the common-transport handoff audit.

Reconstructs qutrit projectors and sharp histories with SymPy; does not import
the production audit, archived NumPy implementation, or reviewer experiments.
The final penultimate-event invariant check is explicitly exploratory.
"""
from __future__ import annotations

import json
from pathlib import Path

import sympy as sp


def clean(matrix: sp.Matrix) -> sp.Matrix:
    return matrix.applyfunc(sp.simplify)


def assert_equal(left: sp.Matrix, right: sp.Matrix, name: str) -> None:
    residual = clean(left - right)
    assert residual == sp.zeros(*left.shape), (name, residual)


def ray(vector: list[int]) -> sp.Matrix:
    v = sp.Matrix(vector)
    return v * v.H / (v.H * v)[0]


def history_amplitude(events: list[sp.Matrix]) -> sp.Matrix:
    amplitude = sp.eye(events[0].rows)
    for event in events:
        amplitude = event * amplitude
    return clean(amplitude)


def norm_sq(matrix: sp.Matrix) -> sp.Expr:
    return sp.simplify(sp.trace(matrix.H * matrix))


def sqrt_positive_2x2(matrix: sp.Matrix) -> sp.Matrix:
    """Principal square root by the exact 2x2 trace-determinant identity."""
    assert matrix.shape == (2, 2)
    assert_equal(matrix, matrix.H, "Hermiticity of square-root operand")
    determinant = sp.simplify(matrix.det())
    trace = sp.simplify(sp.trace(matrix))
    assert determinant > 0 and trace > 0
    out = clean(
        (matrix + sp.sqrt(determinant) * sp.eye(2))
        / sp.sqrt(trace + 2 * sp.sqrt(determinant))
    )
    assert_equal(out * out, matrix, "exact positive-root square")
    # The formula has positive denominator and adds a positive scalar to the
    # SPD input, selecting the positive rather than a signed square root.
    return out


def matrix_strings(matrix: sp.Matrix) -> list[list[str]]:
    return [[str(sp.simplify(matrix[i, j])) for j in range(matrix.cols)]
            for i in range(matrix.rows)]


def main() -> dict[str, object]:
    r = sp.Rational
    eye2 = sp.eye(2)
    eye3 = sp.eye(3)
    p0 = eye3 - ray([1, 0, 0])
    p1 = eye3 - ray([1, 1, 0])
    p2 = eye3 - ray([1, 1, 1])
    for p in (p0, p1, p2):
        assert_equal(p * p, p, "sharp-event idempotence")
        assert sp.trace(p) == 2

    original_events = [p0, p1, p2, p0]
    original_full = history_amplitude(original_events)
    m = original_full[1:, 1:]
    expected_m = sp.Matrix([[r(1, 2), -r(1, 3)], [0, r(2, 3)]])
    assert_equal(m, expected_m, "reconstructed active closure")

    a = sqrt_positive_2x2(m.H * m)
    v = clean(m * a.inv())
    expected_v = sp.Matrix([[7, -2], [2, 7]]) / sp.sqrt(53)
    assert_equal(v, expected_v, "exact polar transport")
    assert_equal(v.H * v, eye2, "polar unitarity")
    vhat = sp.diag(1, v)
    assert_equal(vhat * p0 * vhat.H, p0, "common anchor")

    alternate_events = [clean(vhat * p * vhat.H)
                        for p in reversed(original_events)]
    alternate_full = history_amplitude(alternate_events)
    mp = alternate_full[1:, 1:]
    expected_mp = sp.Matrix([[r(191, 318), -r(1, 53)],
                            [-r(56, 159), r(30, 53)]])
    assert_equal(mp, expected_mp, "reconstructed alternate closure")
    assert_equal(mp, v * m.H * v.H, "conjugated reversed product")

    t = clean(m * m.H)
    assert_equal(mp * mp.H, t, "equal output Gram matrices")
    sigma = clean(t / sp.trace(t))
    expected_sigma = sp.Matrix([[13, -8], [-8, 16]]) / 29
    assert_equal(sigma, expected_sigma, "common normalized active state")
    assert norm_sq(m - mp) == r(116, 477)
    assert norm_sq(m.H * m - mp.H * mp) == r(490, 4293)

    # Independently reconstruct both common-transport writers using the exact
    # 2x2 principal-root identity, then verify the complete coherent state.
    d = sqrt_positive_2x2(eye2 - m.H * m)
    n = clean(v * d)
    w = m.col_join(n)
    assert_equal(w.H * w, eye2, "original handoff isometry")
    h = clean(w * w.H / 2)

    ap = sqrt_positive_2x2(mp.H * mp)
    vp = clean(mp * ap.inv())
    dp = sqrt_positive_2x2(eye2 - mp.H * mp)
    np_ = clean(vp * dp)
    wp = mp.col_join(np_)
    assert_equal(wp.H * wp, eye2, "alternate handoff isometry")
    hp = clean(wp * wp.H / 2)

    s = sqrt_positive_2x2(clean(t * (eye2 - t)))
    block_formula = t.row_join(s).col_join(s.row_join(eye2 - t)) / 2
    assert_equal(h, block_formula, "complete original coherent block formula")
    assert_equal(hp, block_formula, "complete alternate coherent block formula")
    assert_equal(h, hp, "equal complete coherent handoff states")
    assert_equal(n * n.H, eye2 - t, "successor Gram complement")
    assert_equal(np_ * np_.H, eye2 - t, "alternate successor Gram complement")
    q = sp.diag(1, 1, 0, 0)
    comm_norm = norm_sq(h * q - q * h)
    assert comm_norm == r(491, 2592)
    assert comm_norm > 0

    # This relationship follows from the equal output Gram matrices and is
    # input-specific: W(MR)=W(M)R, while R(I/2)R*=I/2.
    right_unitary = clean(m.inv() * mp)
    assert_equal(right_unitary * right_unitary.H, eye2, "right-unitary ambiguity")
    assert_equal(wp, w * right_unitary, "right covariance of both writer blocks")

    # Explicitly exploratory extra: the exact same final anchor need not
    # preserve the relationship to the actual penultimate sharp event.
    sigma3 = sp.diag(0, sigma)
    actual_penultimate_a = original_events[-2]
    actual_penultimate_b = alternate_events[-2]
    overlap_a = sp.simplify(sp.trace(actual_penultimate_a * sigma3))
    overlap_b = sp.simplify(sp.trace(actual_penultimate_b * sigma3))
    assert overlap_a == r(74, 87)
    assert overlap_b == r(49, 58)
    overlap_gap = sp.simplify(overlap_a - overlap_b)
    assert overlap_gap == r(1, 174)
    comm_a = norm_sq(actual_penultimate_a * sigma3 - sigma3 * actual_penultimate_a)
    comm_b = norm_sq(actual_penultimate_b * sigma3 - sigma3 * actual_penultimate_b)
    assert comm_a == r(196, 7569)
    assert comm_b == r(153, 1682)

    return {
        "status": "PASS",
        "method": "Independent SymPy exact reconstruction from qutrit ray projectors",
        "source_commit": "33710b92f7d89e6bdc73c31d49f0fe50c6010c38",
        "preregistration_commit": "3bdb298852406ec680eb0ad461823bf46d3ec2f7",
        "sympy_version": sp.__version__,
        "M": matrix_strings(m),
        "M_prime": matrix_strings(mp),
        "polar_V": matrix_strings(v),
        "T": matrix_strings(t),
        "sigma": matrix_strings(sigma),
        "right_unitary_R": matrix_strings(right_unitary),
        "contraction_difference_frobenius_squared": str(norm_sq(m - mp)),
        "input_effect_difference_frobenius_squared": str(norm_sq(m.H * m - mp.H * mp)),
        "output_gram_equal": True,
        "full_coherent_block_formula_exact": True,
        "full_coherent_handoff_states_equal": True,
        "writer_right_covariance_exact": True,
        "record_weight_for_isotropic_input": str(sp.trace(t) / 2),
        "successor_weight_for_isotropic_input": str(sp.trace(eye2 - t) / 2),
        "sector_commutator_frobenius_squared": str(comm_norm),
        "scope": "Maximally mixed active input I/2; no claim for arbitrary common input state",
        "exploratory_penultimate_event_relation": {
            "registration_status": "EXPLORATORY: additional to frozen primary exact quantities",
            "final_anchor_is_same": True,
            "overlap_a": str(overlap_a),
            "overlap_b": str(overlap_b),
            "overlap_difference": str(overlap_gap),
            "commutator_frobenius_squared_a": str(comm_a),
            "commutator_frobenius_squared_b": str(comm_b),
            "interpretation": "The common output does not fix its joint-unitary invariant with the actual penultimate event. The event operand is not claimed internally retained or required for fixed-law prediction."
        }
    }


if __name__ == "__main__":
    result = main()
    payload = json.dumps(result, indent=2, sort_keys=True) + "\n"
    Path(__file__).with_name("exact_results.json").write_text(payload)
    print(payload, end="")
