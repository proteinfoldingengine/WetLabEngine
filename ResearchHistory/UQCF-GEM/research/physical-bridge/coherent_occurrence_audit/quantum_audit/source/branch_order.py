"""Finite-dimensional controls for intrinsic branch ancestry and actualization no-go results."""
from __future__ import annotations

from collections.abc import Sequence
import numpy as np

TOL = 1e-12


def projector(vector: np.ndarray) -> np.ndarray:
    vector = np.asarray(vector, dtype=complex)
    norm = float(np.linalg.norm(vector))
    if norm <= TOL:
        raise ValueError("projector requires a nonzero vector")
    vector = vector / norm
    return np.outer(vector, vector.conj())


def is_projector(matrix: np.ndarray, tol: float = TOL) -> bool:
    matrix = np.asarray(matrix, dtype=complex)
    return (
        matrix.ndim == 2
        and matrix.shape[0] == matrix.shape[1]
        and np.linalg.norm(matrix - matrix.conj().T) < tol
        and np.linalg.norm(matrix @ matrix - matrix) < tol
    )


def selector_mixture_defect(p: np.ndarray, q: np.ndarray, weight: float) -> float:
    """Largest idempotence defect of an affine mixture of two projector outputs."""
    if not 0.0 <= weight <= 1.0:
        raise ValueError("weight must lie in [0,1]")
    mixture = (1.0 - weight) * np.asarray(p, dtype=complex) + weight * np.asarray(q, dtype=complex)
    eigenvalues = np.linalg.eigvalsh((mixture + mixture.conj().T) / 2.0)
    return float(np.max(np.abs(eigenvalues * (1.0 - eigenvalues))))


def swap_covariance_defect(p: np.ndarray, unitary: np.ndarray) -> float:
    p = np.asarray(p, dtype=complex)
    unitary = np.asarray(unitary, dtype=complex)
    return float(np.linalg.norm(p - unitary @ p @ unitary.conj().T))


def _same_event(left: np.ndarray, right: np.ndarray, tol: float = TOL) -> bool:
    return left.shape == right.shape and np.linalg.norm(left - right) < tol


def prefix_precedes(prefix: Sequence[np.ndarray], history: Sequence[np.ndarray], tol: float = TOL) -> bool:
    if len(prefix) >= len(history):
        return False
    return all(_same_event(np.asarray(a), np.asarray(b), tol) for a, b in zip(prefix, history))


def cumulative_amplitude(history: Sequence[np.ndarray]) -> np.ndarray:
    if not history:
        raise ValueError("history must contain at least one event")
    amplitude = np.asarray(history[0], dtype=complex)
    for event in history[1:]:
        amplitude = np.asarray(event, dtype=complex) @ amplitude
    return amplitude


def branch_update(rho: np.ndarray, history: Sequence[np.ndarray], tol: float = TOL) -> tuple[float, np.ndarray]:
    state = np.asarray(rho, dtype=complex)
    total_probability = 1.0
    for event in history:
        event = np.asarray(event, dtype=complex)
        unnormalized = event @ state @ event
        probability = float(np.trace(unnormalized).real)
        if probability <= tol:
            raise ValueError("history has zero branch probability")
        total_probability *= probability
        state = unnormalized / probability
    return total_probability, state
