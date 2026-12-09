"""Common-transport defect handoff and hidden record-multiplicity controls."""
from __future__ import annotations

import numpy as np


def closure_contraction() -> np.ndarray:
    return np.array([[1 / 2, -1 / 3], [0, 2 / 3]], dtype=complex)


def positive_sqrt(matrix: np.ndarray, tolerance: float = 1e-12) -> np.ndarray:
    matrix = np.asarray(matrix, dtype=complex)
    hermitian = (matrix + matrix.conj().T) / 2.0
    values, vectors = np.linalg.eigh(hermitian)
    if float(np.min(values)) < -tolerance:
        raise ValueError("matrix is not positive semidefinite")
    values = np.maximum(values, 0.0)
    return vectors @ np.diag(np.sqrt(values)) @ vectors.conj().T


def polar_factors(operator: np.ndarray, tolerance: float = 1e-14) -> tuple[np.ndarray, np.ndarray]:
    operator = np.asarray(operator, dtype=complex)
    left, singular_values, right_h = np.linalg.svd(operator)
    if float(np.min(singular_values)) <= tolerance:
        raise ValueError("operator must be invertible")
    unitary = left @ right_h
    positive = right_h.conj().T @ np.diag(singular_values) @ right_h
    return unitary, positive


def common_transport_complement(contraction: np.ndarray) -> np.ndarray:
    """Unique complement N=V sqrt(I-|M|^2) sharing M's polar transport V."""
    contraction = np.asarray(contraction, dtype=complex)
    unitary, positive = polar_factors(contraction)
    defect = positive_sqrt(np.eye(contraction.shape[1]) - positive @ positive)
    return unitary @ defect


def minimal_record_multiplicity(archived_operator: np.ndarray, tolerance: float = 1e-12) -> int:
    """Minimum hidden multiplicity for a scalar record sector archiving K* K coherently."""
    archived_operator = np.asarray(archived_operator, dtype=complex)
    return int(np.linalg.matrix_rank(archived_operator.conj().T @ archived_operator, tolerance))


def handoff_isometry(contraction: np.ndarray) -> np.ndarray:
    """Isometry [M;N] with record amplitude M and oriented successor N."""
    contraction = np.asarray(contraction, dtype=complex)
    successor = common_transport_complement(contraction)
    return np.vstack((contraction, successor))


def defect_operators(contraction: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    contraction = np.asarray(contraction, dtype=complex)
    identity = np.eye(contraction.shape[0], dtype=complex)
    return (
        positive_sqrt(identity - contraction.conj().T @ contraction),
        positive_sqrt(identity - contraction @ contraction.conj().T),
    )


def handoff_unitary(contraction: np.ndarray) -> np.ndarray:
    """Canonical 4D unitary whose first input sector realizes the handoff isometry."""
    contraction = np.asarray(contraction, dtype=complex)
    d_m, d_mstar = defect_operators(contraction)
    julia = np.block(
        [
            [contraction, d_mstar],
            [d_m, -contraction.conj().T],
        ]
    )
    unitary, _ = polar_factors(contraction)
    output_transport = np.block(
        [
            [np.eye(contraction.shape[0], dtype=complex), np.zeros_like(contraction)],
            [np.zeros_like(contraction), unitary],
        ]
    )
    return output_transport @ julia


def accessible_handoff_state(contraction: np.ndarray, state: np.ndarray) -> tuple[float, np.ndarray]:
    """Restriction of W rho W* to C I_record direct-sum M_2(successor)."""
    contraction = np.asarray(contraction, dtype=complex)
    state = np.asarray(state, dtype=complex)
    successor = common_transport_complement(contraction)
    record_weight = float(np.trace(contraction @ state @ contraction.conj().T).real)
    active_state = successor @ state @ successor.conj().T
    return record_weight, active_state


def canonical_qutrit_lift(tau: np.ndarray, tolerance: float = 1e-12) -> np.ndarray:
    tau = np.asarray(tau, dtype=complex)
    if tau.shape != (2, 2):
        raise ValueError("tau must be 2 by 2")
    if np.linalg.norm(tau - tau.conj().T) > tolerance:
        raise ValueError("tau must be Hermitian")
    if float(np.min(np.linalg.eigvalsh(tau))) < -tolerance:
        raise ValueError("tau must be positive semidefinite")
    trace = float(np.trace(tau).real)
    if trace < -tolerance or trace > 1.0 + tolerance:
        raise ValueError("tau must have trace in [0,1]")
    lifted = np.zeros((3, 3), dtype=complex)
    lifted[0, 0] = 1.0 - trace
    lifted[1:, 1:] = tau
    return lifted


def defect_handoff_channel_kraus(contraction: np.ndarray, tolerance: float = 1e-12) -> tuple[np.ndarray, ...]:
    """Qutrit channel with common-transport defect as active successor.

    The complementary success effect M* M is routed to the scalar anchor through
    two Kraus rows. The resulting state-level map is open-system dynamics.
    """
    contraction = np.asarray(contraction, dtype=complex)
    if contraction.shape != (2, 2):
        raise ValueError("contraction must be 2 by 2")
    successor = common_transport_complement(contraction)
    effect = contraction.conj().T @ contraction
    values, vectors = np.linalg.eigh((effect + effect.conj().T) / 2.0)

    active = np.zeros((3, 3), dtype=complex)
    active[0, 0] = 1.0
    active[1:, 1:] = successor
    kraus = [active]

    for index, value in enumerate(values):
        if float(value) <= tolerance:
            continue
        row = np.sqrt(float(value)) * vectors[:, index].conj()
        archive = np.zeros((3, 3), dtype=complex)
        archive[0, 1:] = row
        kraus.append(archive)
    return tuple(kraus)


def apply_channel(kraus_operators: tuple[np.ndarray, ...], state: np.ndarray) -> np.ndarray:
    state = np.asarray(state, dtype=complex)
    return sum(k @ state @ k.conj().T for k in kraus_operators)


def record_projector(carrier_dim: int) -> np.ndarray:
    identity = np.eye(carrier_dim, dtype=complex)
    zero = np.zeros_like(identity)
    return np.block([[identity, zero], [zero, zero]])


def kraus_linear_rank(kraus_operators: tuple[np.ndarray, ...], tolerance: float = 1e-12) -> int:
    if not kraus_operators:
        return 0
    columns = np.column_stack(
        [np.asarray(k, dtype=complex).reshape(-1, order="F") for k in kraus_operators]
    )
    return int(np.linalg.matrix_rank(columns, tolerance))


def result_packet() -> dict[str, object]:
    m = closure_contraction()
    v, _ = polar_factors(m)
    n = common_transport_complement(m)
    w = handoff_isometry(m)
    u = handoff_unitary(m)
    q = record_projector(2)
    carrier = np.array([[0.0, 0.0], [0.0, 1.0]], dtype=complex)
    record_weight, active = accessible_handoff_state(m, carrier)

    tau = np.array([[0.19, -0.07], [-0.07, 0.31]], dtype=complex)
    lifted = canonical_qutrit_lift(tau)
    kraus = defect_handoff_channel_kraus(m)
    evolved = apply_channel(kraus, lifted)
    expected = canonical_qutrit_lift(n @ tau @ n.conj().T)

    return {
        "minimum_scalar_record_multiplicity": minimal_record_multiplicity(m),
        "minimum_coherent_handoff_dimension": 2 + minimal_record_multiplicity(m),
        "predictive_record_algebra_dimension": 1 + 2 * 2,
        "predictive_record_center_dimension": 2,
        "polar_transport_angle": float(np.angle(v[0, 0] + 1j * v[1, 0])),
        "common_transport_completeness_error": float(
            np.linalg.norm(m.conj().T @ m + n.conj().T @ n - np.eye(2))
        ),
        "common_transport_polar_error": float(np.linalg.norm(polar_factors(n)[0] - v)),
        "handoff_isometry_error": float(np.linalg.norm(w.conj().T @ w - np.eye(2))),
        "handoff_unitarity_error": float(np.linalg.norm(u.conj().T @ u - np.eye(4))),
        "record_weight_for_carrier": record_weight,
        "successor_weight_for_carrier": float(np.trace(active).real),
        "record_reuse_commutator_norm": float(np.linalg.norm(u @ q - q @ u)),
        "qutrit_handoff_kraus_count": len(kraus),
        "qutrit_handoff_kraus_rank": kraus_linear_rank(kraus),
        "qutrit_handoff_tp_error": float(
            np.linalg.norm(sum(k.conj().T @ k for k in kraus) - np.eye(3))
        ),
        "qutrit_handoff_update_error": float(np.linalg.norm(evolved - expected)),
        "example_archived_weight": float(np.trace(m.conj().T @ m @ tau).real),
        "example_successor_weight": float(np.trace(n.conj().T @ n @ tau).real),
    }
