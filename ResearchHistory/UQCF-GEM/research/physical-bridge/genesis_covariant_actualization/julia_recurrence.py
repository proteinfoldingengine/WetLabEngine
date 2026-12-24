"""Julia/Halmos dilation and exact record-capacity controls for the closure contraction."""
from __future__ import annotations

import math

import numpy as np


def closure_contraction() -> np.ndarray:
    """Exact active-plane closure amplitude used in the Genesis controls."""
    return np.array([[1 / 2, -1 / 3], [0, 2 / 3]], dtype=complex)


def positive_sqrt(matrix: np.ndarray, tolerance: float = 1e-12) -> np.ndarray:
    """Positive square root of a Hermitian positive-semidefinite matrix."""
    matrix = np.asarray(matrix, dtype=complex)
    hermitian = (matrix + matrix.conj().T) / 2.0
    eigenvalues, eigenvectors = np.linalg.eigh(hermitian)
    if float(np.min(eigenvalues)) < -tolerance:
        raise ValueError("matrix is not positive semidefinite")
    eigenvalues = np.maximum(eigenvalues, 0.0)
    return eigenvectors @ np.diag(np.sqrt(eigenvalues)) @ eigenvectors.conj().T


def defect_operators(contraction: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Return D_M=sqrt(I-M* M) and D_M*=sqrt(I-M M*)."""
    contraction = np.asarray(contraction, dtype=complex)
    if contraction.ndim != 2 or contraction.shape[0] != contraction.shape[1]:
        raise ValueError("contraction must be square")
    identity = np.eye(contraction.shape[0], dtype=complex)
    return (
        positive_sqrt(identity - contraction.conj().T @ contraction),
        positive_sqrt(identity - contraction @ contraction.conj().T),
    )


def julia_unitary(contraction: np.ndarray) -> np.ndarray:
    """Canonical Julia/Halmos unitary on H direct-sum H."""
    contraction = np.asarray(contraction, dtype=complex)
    d_m, d_ms = defect_operators(contraction)
    return np.block(
        [
            [contraction, d_ms],
            [d_m, -contraction.conj().T],
        ]
    )


def polar_unitary(operator: np.ndarray) -> np.ndarray:
    """Unitary polar factor for an invertible square matrix."""
    operator = np.asarray(operator, dtype=complex)
    left, singular_values, right_h = np.linalg.svd(operator)
    if float(np.min(singular_values)) <= 1e-14:
        raise ValueError("operator must be invertible")
    return left @ right_h


def record_projector(carrier_dim: int) -> np.ndarray:
    """Projector onto the first sector of H direct-sum H."""
    if carrier_dim < 1:
        raise ValueError("carrier_dim must be positive")
    identity = np.eye(carrier_dim, dtype=complex)
    zero = np.zeros_like(identity)
    return np.block([[identity, zero], [zero, zero]])


def sector_probabilities(state: np.ndarray, carrier_dim: int) -> np.ndarray:
    """Norm-squared weights in the two Julia sectors."""
    state = np.asarray(state, dtype=complex)
    if state.shape != (2 * carrier_dim,):
        raise ValueError("state dimension does not match the two-sector carrier")
    return np.array(
        [
            float(np.linalg.norm(state[:carrier_dim]) ** 2),
            float(np.linalg.norm(state[carrier_dim:]) ** 2),
        ]
    )


def exact_history_capacity(carrier_dim: int, outcomes: int, depth: int) -> dict[str, int]:
    """Minimum direct-sum capacity for exact depth-n histories with full future fibers."""
    if carrier_dim < 1 or outcomes < 1 or depth < 0:
        raise ValueError("carrier_dim/outcomes must be positive and depth nonnegative")
    labels = outcomes**depth
    return {
        "record_labels": labels,
        "minimum_hilbert_dim": carrier_dim * labels,
        "minimum_block_algebra_dim": carrier_dim * carrier_dim * labels,
    }


def result_packet() -> dict[str, object]:
    m = closure_contraction()
    d_m, _ = defect_operators(m)
    u = julia_unitary(m)
    q = record_projector(2)
    carrier = np.array([0.0, 1.0], dtype=complex)
    initial = np.concatenate([carrier, np.zeros(2, dtype=complex)])
    two_cycles = sector_probabilities(u @ (u @ initial), 2)

    first = 0.5 * m
    second = 0.8 * m
    d_first, _ = defect_operators(first)
    d_second, _ = defect_operators(second)

    return {
        "julia_unitarity_error": float(np.linalg.norm(u.conj().T @ u - np.eye(4))),
        "defect_rank": int(np.linalg.matrix_rank(d_m, 1e-12)),
        "defect_min_eigenvalue": float(np.min(np.linalg.eigvalsh(d_m))),
        "defect_polar_identity_error": float(np.linalg.norm(polar_unitary(d_m) - np.eye(2))),
        "first_cycle_success_probability": 5 / 9,
        "first_cycle_defect_probability": 4 / 9,
        "second_cycle_defect_probability": float(two_cycles[1]),
        "record_commutator_norm": math.sqrt(43 / 18),
        "record_projector_change": float(np.linalg.norm(u.conj().T @ q @ u - q)),
        "depth_10_record_labels": exact_history_capacity(2, 2, 10)["record_labels"],
        "depth_10_minimum_hilbert_dim": exact_history_capacity(2, 2, 10)["minimum_hilbert_dim"],
        "same_polar_unitary_error": float(np.linalg.norm(polar_unitary(first) - polar_unitary(second))),
        "same_polar_defect_gap": float(np.linalg.norm(d_first - d_second)),
        "same_polar_julia_gap": float(np.linalg.norm(julia_unitary(first) - julia_unitary(second))),
    }
