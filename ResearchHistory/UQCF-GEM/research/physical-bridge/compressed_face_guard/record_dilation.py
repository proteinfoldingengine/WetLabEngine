"""Minimal record dilation controls for a three-outcome qutrit instrument."""
from __future__ import annotations

import numpy as np


def coordinate_plane_instrument() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """K_i = P_i/sqrt(2), where P_i removes coordinate i in C^3."""
    identity = np.eye(3, dtype=complex)
    kraus = []
    for index in range(3):
        projector = identity.copy()
        projector[index, index] = 0.0
        kraus.append(projector / np.sqrt(2.0))
    return tuple(kraus)  # type: ignore[return-value]


def isometry_from_kraus(kraus: tuple[np.ndarray, ...]) -> np.ndarray:
    """Stack Kraus operators to realize V|psi> = sum_i K_i|psi> tensor |i>."""
    return np.vstack(kraus)


def kraus_span_rank(kraus: tuple[np.ndarray, ...], tol: float = 1e-12) -> int:
    vectors = np.column_stack([operator.reshape(-1) for operator in kraus])
    return int(np.linalg.matrix_rank(vectors, tol))


def pointer_state(kraus: tuple[np.ndarray, ...], rho: np.ndarray) -> np.ndarray:
    """Reduced state of the coherent outcome register in the Kraus-label basis."""
    outcome_count = len(kraus)
    state = np.zeros((outcome_count, outcome_count), dtype=complex)
    for i, left in enumerate(kraus):
        for j, right in enumerate(kraus):
            state[i, j] = np.trace(left @ rho @ right.conj().T)
    return state


def instrument_channel(kraus: tuple[np.ndarray, ...], rho: np.ndarray) -> np.ndarray:
    return sum((operator @ rho @ operator.conj().T for operator in kraus), np.zeros_like(rho, dtype=complex))


def fourier_matrix(dimension: int) -> np.ndarray:
    root = np.exp(2j * np.pi / dimension)
    return np.array(
        [[root ** (row * column) / np.sqrt(dimension) for column in range(dimension)] for row in range(dimension)],
        dtype=complex,
    )


def dephase_pointer(pointer: np.ndarray) -> np.ndarray:
    return np.diag(np.diag(pointer))


def pointer_probabilities(pointer: np.ndarray, basis: np.ndarray) -> np.ndarray:
    """Probabilities for projectors onto the columns of `basis`."""
    transformed = basis.conj().T @ pointer @ basis
    return np.real_if_close(np.diag(transformed)).astype(float)


def record_projectors(outcomes: int) -> tuple[np.ndarray, ...]:
    projectors = []
    for index in range(outcomes):
        projector = np.zeros((outcomes, outcomes), dtype=complex)
        projector[index, index] = 1.0
        projectors.append(projector)
    return tuple(projectors)


def max_record_commutator_norm(operation: np.ndarray) -> float:
    return max(
        float(np.linalg.norm(operation @ projector - projector @ operation))
        for projector in record_projectors(operation.shape[0])
    )


def classical_record_profile(system_dim: int, outcomes: int) -> dict[str, int]:
    hilbert_dim = system_dim * outcomes
    return {
        "pointer_dim": outcomes,
        "hilbert_dim": hilbert_dim,
        "full_algebra_dim": hilbert_dim * hilbert_dim,
        "classical_record_algebra_dim": outcomes * system_dim * system_dim,
        "record_center_dim": outcomes,
    }


def reversal_permutation(outcomes: int) -> np.ndarray:
    permutation = np.zeros((outcomes, outcomes), dtype=complex)
    for index in range(outcomes):
        target = (-index) % outcomes
        permutation[target, index] = 1.0
    return permutation
