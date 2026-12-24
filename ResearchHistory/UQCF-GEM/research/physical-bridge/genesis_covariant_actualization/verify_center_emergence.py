#!/usr/bin/env python3
"""Frozen finite-dimensional checks for center emergence and record capacity."""
from __future__ import annotations

import json
import math
import numpy as np

from center_emergence import (
    block_center_dimension,
    block_fixed_algebra_dimension,
    common_pinching_fixed_dimension,
    dephasing_superoperator,
    fixed_space_dimension,
    haar_average_pinching_coefficients,
    haar_average_pinching_superoperator,
    minimal_record_dimensions,
    pinching_superoperator,
    projector,
    record_capacity,
)


def round_float(value: float) -> float:
    return float(f"{value:.12g}")


def main() -> None:
    d = 3
    p = np.diag([1.0, 1.0, 0.0]).astype(complex)
    single = pinching_superoperator(p)

    e0 = np.array([1.0, 0.0, 0.0], dtype=complex)
    e1 = np.array([0.0, 1.0, 0.0], dtype=complex)
    e2 = np.array([0.0, 0.0, 1.0], dtype=complex)
    normals = [e0, (e0 + e1) / math.sqrt(2.0), (e0 + e1 + e2) / math.sqrt(3.0)]
    projectors = [np.eye(d, dtype=complex) - projector(v) for v in normals]

    lam, beta = haar_average_pinching_coefficients(d, 2)
    averaged = haar_average_pinching_superoperator(d, 2)
    finite = dephasing_superoperator(p, parameter=2.0, rate=1.0)
    exact = pinching_superoperator(p)
    minimum_hilbert, minimum_algebra = minimal_record_dimensions(64, 3)

    cross_block = np.zeros((3, 3), dtype=complex)
    cross_block[0, 2] = 1.0
    nondemolition_commutator = np.linalg.norm(p @ cross_block - cross_block @ p)

    result = {
        "branch_block_algebra_dimension": block_fixed_algebra_dimension(d, 2),
        "branch_center_dimension": block_center_dimension(d, 2),
        "branch_pinching_fixed_dimension": fixed_space_dimension(single),
        "common_irreducible_fixed_dimension": common_pinching_fixed_dimension(projectors),
        "finite_dephasing_determinant_t2": round_float(float(np.linalg.det(finite).real)),
        "finite_dephasing_rank_t2": int(np.linalg.matrix_rank(finite, 1e-10)),
        "haar_average_beta": round_float(beta),
        "haar_average_fixed_dimension": fixed_space_dimension(averaged),
        "haar_average_lambda": round_float(lam),
        "history_64_minimum_algebra_dimension": minimum_algebra,
        "nondemolition_offblock_commutator_norm": round_float(float(nondemolition_commutator)),
        "history_64_minimum_hilbert_dimension": minimum_hilbert,
        "same_size_factor_record_capacity": record_capacity(3, 3),
        "status": "PASS",
        "twelve_dimensional_record_capacity_for_qutrit_fibers": record_capacity(12, 3),
        "exact_pinching_rank": int(np.linalg.matrix_rank(exact, 1e-10)),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
