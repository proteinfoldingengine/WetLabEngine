"""Positive defects computed from one SVD of a finite square contraction."""

from __future__ import annotations

import numpy as np

GAP_TOLERANCE = 1e-12


def _nonnegative_gap(gap):
    """Preserve every positive gap, including representable subnormal values."""
    if gap < -GAP_TOLERANCE:
        raise ValueError("matrix is not a contraction")
    return max(gap, 0)


def _from_numpy(matrix):
    left, singular, right_h = np.linalg.svd(matrix, full_matrices=False)
    gaps = (1.0 - singular) * (1.0 + singular)
    coeff = np.sqrt([_nonnegative_gap(gap) for gap in gaps])
    input_root = (right_h.conj().T * coeff) @ right_h
    output_root = (left * coeff) @ left.conj().T
    return input_root, output_root


def _from_mp80(matrix):
    from mpmath import mp

    def exact_float(value):
        numerator, denominator = float(value).as_integer_ratio()
        return mp.mpf(numerator) / denominator

    def binary_components(value):
        return mp.mpc(exact_float(value.real), exact_float(value.imag))

    def final_array(root):
        return np.array(root.tolist(), dtype=np.complex128)

    with mp.workdps(80):
        working = mp.matrix([[binary_components(z) for z in row] for row in matrix])
        left, singular, right_h = mp.svd(working, full_matrices=False)
        gaps = [(1 - s) * (1 + s) for s in singular]
        coeff = mp.diag([mp.sqrt(_nonnegative_gap(gap)) for gap in gaps])
        input_root = right_h.H * coeff * right_h
        output_root = left * coeff * left.H
        return final_array(input_root), final_array(output_root)


def paired_defects(contraction: np.ndarray, *, backend: str = "numpy"):
    """Return both positive defects while coupling the two singular frames."""
    matrix = np.asarray(contraction, dtype=np.complex128)
    if matrix.ndim != 2 or matrix.shape[0] != matrix.shape[1]:
        raise ValueError("contraction must be square")
    if not matrix.shape[0] or not np.isfinite(matrix).all():
        raise ValueError("expected a finite nonempty contraction")
    if backend == "numpy":
        return _from_numpy(matrix)
    if backend == "mp80":
        return _from_mp80(matrix)
    raise ValueError("expected backend numpy or mp80")
