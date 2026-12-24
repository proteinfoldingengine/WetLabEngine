"""Finite-dimensional controls for operational centers and exact history records."""
from __future__ import annotations

import math
import numpy as np

TOL = 1e-12


def projector(vector: np.ndarray) -> np.ndarray:
    vector = np.asarray(vector, dtype=complex)
    norm = float(np.linalg.norm(vector))
    if norm <= TOL:
        raise ValueError("projector requires a nonzero vector")
    vector = vector / norm
    return np.outer(vector, vector.conj())


def _validate_projector(p: np.ndarray) -> np.ndarray:
    p = np.asarray(p, dtype=complex)
    if p.ndim != 2 or p.shape[0] != p.shape[1]:
        raise ValueError("projector must be square")
    if np.linalg.norm(p @ p - p) > 100 * TOL or np.linalg.norm(p - p.conj().T) > 100 * TOL:
        raise ValueError("matrix is not an orthogonal projector")
    return p


def _superoperator_from_map(map_fn, dimension: int) -> np.ndarray:
    columns: list[np.ndarray] = []
    for row in range(dimension):
        for column in range(dimension):
            basis = np.zeros((dimension, dimension), dtype=complex)
            basis[row, column] = 1.0
            columns.append(np.asarray(map_fn(basis), dtype=complex).reshape(-1))
    return np.stack(columns, axis=1)


def pinching_superoperator(p: np.ndarray) -> np.ndarray:
    p = _validate_projector(p)
    identity = np.eye(p.shape[0], dtype=complex)
    q = identity - p
    return _superoperator_from_map(lambda x: p @ x @ p + q @ x @ q, p.shape[0])


def fixed_space_dimension(superoperator: np.ndarray, tol: float = 1e-10) -> int:
    superoperator = np.asarray(superoperator, dtype=complex)
    identity = np.eye(superoperator.shape[0], dtype=complex)
    return int(superoperator.shape[0] - np.linalg.matrix_rank(superoperator - identity, tol))


def common_pinching_fixed_dimension(projectors: list[np.ndarray], tol: float = 1e-10) -> int:
    if not projectors:
        raise ValueError("at least one projector is required")
    operators = [pinching_superoperator(p) for p in projectors]
    identity = np.eye(operators[0].shape[0], dtype=complex)
    constraints = np.vstack([operator - identity for operator in operators])
    return int(constraints.shape[1] - np.linalg.matrix_rank(constraints, tol))


def block_fixed_algebra_dimension(dimension: int, rank: int) -> int:
    if not 0 < rank < dimension:
        raise ValueError("rank must be proper")
    return rank * rank + (dimension - rank) * (dimension - rank)


def block_center_dimension(dimension: int, rank: int) -> int:
    if not 0 < rank < dimension:
        raise ValueError("rank must be proper")
    return 2


def haar_average_pinching_coefficients(dimension: int, rank: int) -> tuple[float, float]:
    if not 0 < rank < dimension:
        raise ValueError("rank must be proper")
    denominator = dimension * dimension - 1
    lam = 1.0 - 2.0 * rank * (dimension - rank) / denominator
    beta = (1.0 - lam) / dimension
    return lam, beta


def haar_average_pinching_superoperator(dimension: int, rank: int) -> np.ndarray:
    lam, beta = haar_average_pinching_coefficients(dimension, rank)
    identity = np.eye(dimension, dtype=complex)
    return _superoperator_from_map(
        lambda x: lam * x + beta * np.trace(x) * identity,
        dimension,
    )


def dephasing_superoperator(p: np.ndarray, parameter: float, rate: float = 1.0) -> np.ndarray:
    if parameter < 0 or rate < 0:
        raise ValueError("parameter and rate must be nonnegative")
    p = _validate_projector(p)
    identity = np.eye(p.shape[0], dtype=complex)
    q = identity - p
    attenuation = math.exp(-rate * parameter)

    def dephase(x: np.ndarray) -> np.ndarray:
        diagonal = p @ x @ p + q @ x @ q
        return diagonal + attenuation * (x - diagonal)

    return _superoperator_from_map(dephase, p.shape[0])


def record_capacity(ambient_hilbert_dimension: int, future_fiber_dimension: int) -> int:
    if ambient_hilbert_dimension < 1 or future_fiber_dimension < 1:
        raise ValueError("dimensions must be positive")
    return ambient_hilbert_dimension // future_fiber_dimension


def minimal_record_dimensions(number_of_records: int, future_fiber_dimension: int) -> tuple[int, int]:
    if number_of_records < 1 or future_fiber_dimension < 1:
        raise ValueError("arguments must be positive")
    return (
        number_of_records * future_fiber_dimension,
        number_of_records * future_fiber_dimension * future_fiber_dimension,
    )
