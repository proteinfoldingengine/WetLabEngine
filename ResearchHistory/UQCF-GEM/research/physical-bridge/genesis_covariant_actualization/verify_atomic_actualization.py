#!/usr/bin/env python3
"""Frozen checks for atomic repeatability and singular support loss."""
from __future__ import annotations

import json
import math
import numpy as np

from atomic_actualization import (
    amplitude_damping_state,
    choi_from_kraus,
    grassmannian_average_coefficients,
    map_idempotence_error,
    minimal_face_path,
    normalized_corank_one_density,
    projector,
)


def rf(value: float) -> float:
    return float(f"{value:.12g}")


def main() -> None:
    p = np.diag([1.0, 1.0, 0.0]).astype(complex)
    n = np.eye(3, dtype=complex) - p

    atomic_rank = int(np.linalg.matrix_rank(choi_from_kraus([p]), tol=1e-10))
    split_rank = int(np.linalg.matrix_rank(choi_from_kraus([p, n / math.sqrt(2.0)]), tol=1e-10))

    oblique = np.array([[1.0, 1.0], [0.0, 0.0]], dtype=complex)
    oblique_norm = float(np.linalg.norm(oblique, 2))
    oblique_effect_max = float(np.max(np.linalg.eigvalsh(oblique.conj().T @ oblique)))

    k_half, j_half = minimal_face_path(p, 0.5)
    k_end, j_end = minimal_face_path(p, 1.0)
    path_completeness = float(np.linalg.norm(
        k_half.conj().T @ k_half + j_half.conj().T @ j_half - np.eye(3)
    ))

    c = normalized_corank_one_density(3)
    a, b = grassmannian_average_coefficients(3, 2)

    rho = np.diag([0.4, 0.6]).astype(complex)
    finite = amplitude_damping_state(rho, gamma=1.0, time=10.0)
    asymptotic = amplitude_damping_state(rho, gamma=1.0, time=1000.0)

    k_near, _ = minimal_face_path(p, 1.0 - 1e-6)
    determinant_derivative = float((np.linalg.det(k_near) - np.linalg.det(k_end)).real / 1e-6)

    checks = {
        "atomic_choi_rank": atomic_rank == 1,
        "split_choi_rank": split_rank == 2,
        "projector_branch_idempotent": map_idempotence_error(p) < 1e-12,
        "oblique_idempotent": np.linalg.norm(oblique @ oblique - oblique) < 1e-12,
        "oblique_not_contractive": oblique_norm > 1.0,
        "path_instrument_complete": path_completeness < 1e-12,
        "path_interior_invertible": abs(np.linalg.det(k_half)) > 0.0,
        "path_endpoint_projector": np.linalg.norm(k_end - p) < 1e-12,
        "path_endpoint_complement": np.linalg.norm(j_end - n) < 1e-12,
        "covariant_density_normalized": abs(c * 2.0 / 3.0 - 1.0) < 1e-12,
        "finite_time_faithful": np.min(np.linalg.eigvalsh(finite)) > 0.0,
        "asymptotic_boundary": np.min(np.linalg.eigvalsh(asymptotic)) < 1e-12,
        "transverse_endpoint_corank_one": (
            abs(determinant_derivative - 1.0) < 1e-8
            and np.linalg.matrix_rank(k_end, tol=1e-10) == 2
        ),
    }
    assert all(checks.values()), checks

    result = {
        "status": "PASS",
        "atomic_choi_rank": atomic_rank,
        "non_atomic_choi_rank": split_rank,
        "oblique_idempotent_operator_norm": rf(oblique_norm),
        "oblique_effect_max_eigenvalue": rf(oblique_effect_max),
        "half_strength_determinant": rf(float(np.linalg.det(k_half).real)),
        "half_strength_idempotence_error": rf(map_idempotence_error(k_half)),
        "sharp_endpoint_idempotence_error": rf(map_idempotence_error(k_end)),
        "corank_one_density_factor_d3": rf(c),
        "corank_one_average_rho_coefficient_d3": rf(a),
        "corank_one_average_trace_coefficient_d3": rf(b),
        "finite_time_min_eigenvalue_t10": rf(float(np.min(np.linalg.eigvalsh(finite)))),
        "asymptotic_min_eigenvalue_t1000": rf(float(np.min(np.linalg.eigvalsh(asymptotic)))),
        "transverse_determinant_derivative": rf(determinant_derivative),
        "endpoint_rank": int(np.linalg.matrix_rank(k_end, tol=1e-10)),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
