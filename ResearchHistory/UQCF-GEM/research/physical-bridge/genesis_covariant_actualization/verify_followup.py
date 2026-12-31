#!/usr/bin/env python3
"""Exact/numerical checks for the same-object unsharp covariant ray instrument."""
from __future__ import annotations

import json
import math
import numpy as np

from weak_ray import branch_update, kraus, projector, sequential_update

TOL = 1e-12


def round_float(value: float) -> float:
    return float(f"{value:.12g}")


def partial_transpose_second(rho: np.ndarray, d: int) -> np.ndarray:
    return rho.reshape(d, d, d, d).transpose(0, 3, 2, 1).reshape(d * d, d * d)


def main() -> None:
    d = 3
    eta = 0.5
    rho = np.eye(d, dtype=complex) / d
    p = projector(np.array([1.0, 0.0, 0.0], dtype=complex))
    q = projector(np.array([1.0, 1.0, 0.0], dtype=complex))
    r = projector(np.array([0.0, 0.0, 1.0], dtype=complex))

    density_p, sigma_p = branch_update(rho, p, eta)
    density_q, sigma_q = branch_update(rho, q, eta)
    record_commutator = sigma_p @ sigma_q - sigma_q @ sigma_p

    _, sigma_pq = sequential_update(rho, [p, q], eta)
    _, sigma_qp = sequential_update(rho, [q, p], eta)
    order_distance = float(np.linalg.norm(sigma_pq - sigma_qp))

    density_r_pq, sigma_pqr = branch_update(sigma_pq, r, eta)
    density_r_qp, sigma_qpr = branch_update(sigma_qp, r, eta)
    same_last_distance = float(np.linalg.norm(sigma_pqr - sigma_qpr))
    next_p_pqr, _ = branch_update(sigma_pqr, p, eta)
    next_p_qpr, _ = branch_update(sigma_qpr, p, eta)

    # Conditional branch on half of a Bell pair remains entangled for eta < 1.
    d2 = 2
    p2 = projector(np.array([1.0, 0.0], dtype=complex))
    bell = np.array([1.0, 0.0, 0.0, 1.0], dtype=complex) / math.sqrt(2)
    rho_bell = np.outer(bell, bell.conj())
    k2 = kraus(p2, eta)
    local_filter = np.kron(k2, np.eye(d2, dtype=complex))
    filtered = local_filter @ rho_bell @ local_filter.conj().T
    filtered /= np.trace(filtered).real
    pt_eigenvalues = np.linalg.eigvalsh(partial_transpose_second(filtered, d2))
    negativity = float(-pt_eigenvalues[0])

    # Direct joint density equals the classical hidden-state factorization.
    source = np.diag([0.6, 0.3, 0.1]).astype(complex)
    eta_joint = 0.35
    density_first, conditioned = branch_update(source, p, eta_joint)
    density_second, _ = branch_update(conditioned, q, eta_joint)
    kp = kraus(p, eta_joint)
    kq = kraus(q, eta_joint)
    direct_joint = float(np.trace(kq @ kp @ source @ kp.conj().T @ kq.conj().T).real)
    factorization_error = abs(density_first * density_second - direct_joint)

    alpha = math.sqrt(1.0 + eta * (d - 1))
    beta = math.sqrt(1.0 - eta)
    average_lambda = 1.0 - (alpha - beta) ** 2 / (d + 1)

    checks = {
        "uniform_first_density": abs(density_p - 1.0) + abs(density_q - 1.0),
        "record_min_eigenvalue": abs(float(np.min(np.linalg.eigvalsh(sigma_p))) - 1.0 / 6.0),
        "record_commutator": abs(float(np.linalg.norm(record_commutator)) - math.sqrt(2.0) / 8.0),
        "order_distance": abs(order_distance - 1.0 / 9.0),
        "common_last_density": abs(density_r_pq - 11.0 / 18.0) + abs(density_r_qp - 11.0 / 18.0),
        "same_last_distance": abs(same_last_distance - 1.0 / 11.0),
        "next_consumer_gap": abs((next_p_qpr - next_p_pqr) - 3.0 / 44.0),
        "branch_negativity": abs(negativity - math.sqrt(3.0) / 4.0),
        "joint_factorization": factorization_error,
        "average_lambda": abs(average_lambda - 7.0 / 8.0),
    }
    for name, value in checks.items():
        assert value < TOL, (name, value)

    result = {
        "average_channel_lambda": round_float(average_lambda),
        "branch_bell_negativity": round_float(negativity),
        "classical_hidden_state_factorization_error": round_float(factorization_error),
        "common_latest_event_density": round_float(density_r_pq),
        "dimension": d,
        "eta": eta,
        "next_consumer_density_gap": round_float(next_p_qpr - next_p_pqr),
        "one_event_record_commutator_norm": round_float(float(np.linalg.norm(record_commutator))),
        "one_event_record_min_eigenvalue": round_float(float(np.min(np.linalg.eigvalsh(sigma_p)))),
        "order_sensitive_state_distance": round_float(order_distance),
        "same_latest_event_state_distance": round_float(same_last_distance),
        "status": "PASS",
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
