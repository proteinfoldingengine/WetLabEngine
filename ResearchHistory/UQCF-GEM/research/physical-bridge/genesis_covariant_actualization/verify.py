#!/usr/bin/env python3
"""Exact finite-dimensional checks for the Genesis state-only freeze and ray instrument candidate."""
from __future__ import annotations

import json
import math
import numpy as np

TOL = 1e-12


def projector(vector: np.ndarray) -> np.ndarray:
    vector = np.asarray(vector, dtype=complex)
    vector = vector / np.linalg.norm(vector)
    return np.outer(vector, vector.conj())


def frobenius(matrix: np.ndarray) -> float:
    return float(np.linalg.norm(matrix))


def round_float(value: float) -> float:
    return float(f"{value:.12g}")


def main() -> None:
    d = 3
    identity = np.eye(d, dtype=complex)
    rho = np.diag([0.6, 0.3, 0.1]).astype(complex)
    mixed = identity / d

    # Canonical unconditioned channel of the U(d)-covariant ray instrument.
    average = (rho + identity) / (d + 1)
    average_commutator = average @ rho - rho @ average
    mixed_average = (mixed + identity) / (d + 1)

    # Two explicit realized rays and their qutrit orthogonal-complement record.
    p = projector(np.array([1, 0, 0], dtype=complex))
    q = projector(np.array([1, 1, 0], dtype=complex))
    support_values, support_vectors = np.linalg.eigh(p + q)
    support = support_vectors[:, support_values > 1e-10]
    r = identity - support @ support.conj().T
    r = (r + r.conj().T) / 2

    overlap = float(np.trace(p @ q).real)
    fs_distance = float(math.acos(math.sqrt(overlap)))
    branch_commutator = q @ rho - rho @ q

    # A fixed Fourier unitary checks simultaneous covariance of records and relations.
    omega = np.exp(2j * np.pi / 3)
    unitary = np.array(
        [[omega ** (j * k) for k in range(3)] for j in range(3)],
        dtype=complex,
    ) / math.sqrt(3)
    p_u = unitary @ p @ unitary.conj().T
    q_u = unitary @ q @ unitary.conj().T
    r_u_expected = unitary @ r @ unitary.conj().T
    uv, uw = np.linalg.eigh(p_u + q_u)
    u_support = uw[:, uv > 1e-10]
    r_u = identity - u_support @ u_support.conj().T
    r_u = (r_u + r_u.conj().T) / 2

    rho_u = unitary @ rho @ unitary.conj().T
    average_u = (rho_u + identity) / (d + 1)
    average_covariance_error = frobenius(average_u - unitary @ average @ unitary.conj().T)

    checks = {
        "rho_trace": abs(float(np.trace(rho).real) - 1.0),
        "average_trace": abs(float(np.trace(average).real) - 1.0),
        "average_commutator": frobenius(average_commutator),
        "mixed_fixed": frobenius(mixed_average - mixed),
        "average_covariance": average_covariance_error,
        "p_rank_one": frobenius(p @ p - p),
        "q_rank_one": frobenius(q @ q - q),
        "branch_breaks_state_stabilizer": frobenius(branch_commutator),
        "r_trace": abs(float(np.trace(r).real) - 1.0),
        "r_idempotent": frobenius(r @ r - r),
        "r_orthogonal_p": frobenius(r @ p),
        "r_orthogonal_q": frobenius(r @ q),
        "r_covariance": frobenius(r_u - r_u_expected),
        "overlap_covariance": abs(float(np.trace(p_u @ q_u).real) - overlap),
    }

    for name, value in checks.items():
        if name == "branch_breaks_state_stabilizer":
            assert value > 0.2, (name, value)
        else:
            assert value < TOL, (name, value)

    result = {
        "dimension": d,
        "status": "PASS",
        "average_channel_diagonal": [round_float(x.real) for x in np.diag(average)],
        "average_commutator_norm": round_float(checks["average_commutator"]),
        "average_covariance_error": round_float(checks["average_covariance"]),
        "maximally_mixed_fixed_error": round_float(checks["mixed_fixed"]),
        "realized_branch_commutator_norm": round_float(checks["branch_breaks_state_stabilizer"]),
        "first_relational_overlap": round_float(overlap),
        "fubini_study_distance": round_float(fs_distance),
        "derived_orthogonal_record_trace": round_float(float(np.trace(r).real)),
        "derived_record_idempotence_error": round_float(checks["r_idempotent"]),
        "derived_record_covariance_error": round_float(checks["r_covariance"]),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
