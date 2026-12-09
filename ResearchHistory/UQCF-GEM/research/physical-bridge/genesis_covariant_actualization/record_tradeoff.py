"""Exact controls for operational algebra descent and record/holonomy tradeoffs."""
from __future__ import annotations

import numpy as np

TOL = 1e-12


def projector(vector: np.ndarray) -> np.ndarray:
    vector = np.asarray(vector, dtype=complex)
    norm = float(np.linalg.norm(vector))
    if norm <= TOL:
        raise ValueError("projector requires a nonzero vector")
    vector = vector / norm
    return np.outer(vector, vector.conj())


def pinch(record: np.ndarray, observable: np.ndarray) -> np.ndarray:
    record = np.asarray(record, dtype=complex)
    observable = np.asarray(observable, dtype=complex)
    identity = np.eye(record.shape[0], dtype=complex)
    complement = identity - record
    return record @ observable @ record + complement @ observable @ complement


def idempotence_defect(matrix: np.ndarray) -> float:
    matrix = np.asarray(matrix, dtype=complex)
    return float(np.linalg.norm(matrix @ matrix - matrix))


def qutrit_holonomy_records() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    e0 = np.array([1.0, 0.0, 0.0], dtype=complex)
    e1 = np.array([0.0, 1.0, 0.0], dtype=complex)
    e2 = np.array([0.0, 0.0, 1.0], dtype=complex)
    normals = (
        e0,
        (e0 + e1) / np.sqrt(2.0),
        (e0 + e1 + e2) / np.sqrt(3.0),
    )
    identity = np.eye(3, dtype=complex)
    return tuple(identity - projector(normal) for normal in normals)


def block_algebra_dimension(d: int, rank: int) -> int:
    if d < 2 or not 0 < rank < d:
        raise ValueError("require d >= 2 and 0 < rank < d")
    return rank * rank + (d - rank) * (d - rank)


def central_completion_dimension(history_count: int, fiber_dimension: int) -> tuple[int, int]:
    if history_count < 1 or fiber_dimension < 1:
        raise ValueError("dimensions must be positive")
    return history_count * fiber_dimension, history_count * fiber_dimension * fiber_dimension


def nested_history_amplitude(projectors: list[np.ndarray]) -> np.ndarray:
    if not projectors:
        raise ValueError("at least one projector is required")
    amplitude = np.eye(projectors[0].shape[0], dtype=complex)
    for current in projectors:
        amplitude = np.asarray(current, dtype=complex) @ amplitude
    return amplitude
