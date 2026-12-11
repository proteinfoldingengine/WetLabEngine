"""Phase-gauge and inherited-correlation controls for Genesis record writers."""
from __future__ import annotations

import math
from collections.abc import Sequence

import numpy as np


def coordinate_plane_instrument() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """K_i=P_i/sqrt(2), with P_i the qutrit coordinate-plane projectors."""
    identity = np.eye(3, dtype=complex)
    operators: list[np.ndarray] = []
    for index in range(3):
        projector = identity.copy()
        projector[index, index] = 0.0
        operators.append(projector / math.sqrt(2.0))
    return tuple(operators)  # type: ignore[return-value]


def phase_gauge(
    kraus: Sequence[np.ndarray], phases: Sequence[float]
) -> tuple[np.ndarray, ...]:
    """Apply the independent rank-one branch gauge K_i -> exp(i theta_i) K_i."""
    if len(kraus) != len(phases):
        raise ValueError("one phase is required for each branch")
    return tuple(np.exp(1j * phase) * operator for operator, phase in zip(kraus, phases))


def branch_map_difference(
    first: np.ndarray, second: np.ndarray, state: np.ndarray
) -> float:
    """Frobenius difference between K rho K† for two branch representatives."""
    left = first @ state @ first.conj().T
    right = second @ state @ second.conj().T
    return float(np.linalg.norm(left - right))


def pointer_state(kraus: Sequence[np.ndarray], state: np.ndarray) -> np.ndarray:
    """Complementary state sigma_ij=Tr(K_i rho K_j†)."""
    count = len(kraus)
    output = np.zeros((count, count), dtype=complex)
    for i, left in enumerate(kraus):
        for j, right in enumerate(kraus):
            output[i, j] = np.trace(left @ state @ right.conj().T)
    return output


def fourier_matrix(dimension: int) -> np.ndarray:
    root = np.exp(2j * np.pi / dimension)
    return np.array(
        [
            [root ** (row * column) / math.sqrt(dimension) for column in range(dimension)]
            for row in range(dimension)
        ],
        dtype=complex,
    )


def pointer_probabilities(pointer: np.ndarray, basis: np.ndarray) -> np.ndarray:
    transformed = basis.conj().T @ pointer @ basis
    return np.real_if_close(np.diag(transformed)).astype(float)


def diagonal_record_probabilities(pointer: np.ndarray) -> np.ndarray:
    return np.real_if_close(np.diag(pointer)).astype(float)


def closure_power(count: int) -> np.ndarray:
    """Exact closed-form power of M+ on the active qutrit carrier plane."""
    if count < 0:
        raise ValueError("count must be nonnegative")
    if count == 0:
        return np.eye(2)
    a = (1.0 / 2.0) ** count
    d = (2.0 / 3.0) ** count
    return np.array([[a, 2.0 * (a - d)], [0.0, d]], dtype=float)


def closure_concurrence(count: int) -> float:
    """Pure-state concurrence after applying M+^count to one half of a Bell pair."""
    if count < 1:
        raise ValueError("count must be positive")
    ratio = (3.0 / 4.0) ** count
    denominator = 5.0 * ratio * ratio - 8.0 * ratio + 5.0
    return 2.0 * ratio / denominator


def closure_entanglement_entropy(count: int) -> float:
    """Entanglement entropy in bits for the normalized postselected two-party state."""
    concurrence = closure_concurrence(count)
    larger = (1.0 + math.sqrt(max(0.0, 1.0 - concurrence * concurrence))) / 2.0
    smaller = 1.0 - larger
    terms = [value for value in (larger, smaller) if value > 0.0]
    return -sum(value * math.log2(value) for value in terms)


def closure_survival_weight(count: int) -> float:
    """Postselection weight from a maximally entangled active-plane input."""
    if count < 0:
        raise ValueError("count must be nonnegative")
    matrix = closure_power(count)
    return 0.5 * float(np.linalg.norm(matrix, "fro") ** 2)
