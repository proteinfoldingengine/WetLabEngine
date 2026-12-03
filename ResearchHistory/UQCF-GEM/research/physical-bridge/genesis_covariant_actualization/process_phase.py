"""Exact helpers for phase-bearing Genesis event histories."""
from __future__ import annotations

import math
from collections.abc import Iterable

import numpy as np


def projector(vector: np.ndarray) -> np.ndarray:
    vector = np.asarray(vector, dtype=complex)
    norm = np.linalg.norm(vector)
    if norm == 0:
        raise ValueError("projector vector must be nonzero")
    vector = vector / norm
    return np.outer(vector, vector.conj())


def _matrix_rank(matrices: list[np.ndarray], tol: float) -> int:
    if not matrices:
        return 0
    columns = np.column_stack([matrix.reshape(-1) for matrix in matrices])
    return int(np.linalg.matrix_rank(columns, tol=tol))


def algebra_rank(generators: Iterable[np.ndarray], tol: float = 1e-10) -> int:
    """Return the complex-vector-space dimension of the generated unital *-algebra."""
    generators = [np.asarray(item, dtype=complex) for item in generators]
    if not generators:
        raise ValueError("at least one generator is required")
    dimension = generators[0].shape[0]
    if any(item.shape != (dimension, dimension) for item in generators):
        raise ValueError("all generators must be square matrices of the same size")

    basis: list[np.ndarray] = [np.eye(dimension, dtype=complex)]

    def add_if_independent(candidate: np.ndarray) -> bool:
        prior_rank = _matrix_rank(basis, tol)
        next_rank = _matrix_rank([*basis, candidate], tol)
        if next_rank > prior_rank:
            basis.append(candidate)
            return True
        return False

    for item in generators:
        add_if_independent(item)
        add_if_independent(item.conj().T)

    changed = True
    while changed:
        changed = False
        snapshot = list(basis)
        for left in snapshot:
            for right in snapshot:
                if add_if_independent(left @ right):
                    changed = True
                    if len(basis) == dimension * dimension:
                        return len(basis)
                if add_if_independent((left @ right).conj().T):
                    changed = True
                    if len(basis) == dimension * dimension:
                        return len(basis)
    return len(basis)


def loop_amplitude(p: np.ndarray, q: np.ndarray, r: np.ndarray) -> np.ndarray:
    """Cumulative ideal-filter amplitude for P -> Q -> R -> P."""
    return p @ r @ q @ p


def branch_cp_superoperator(amplitude: np.ndarray) -> np.ndarray:
    """Liouville matrix of rho -> amplitude rho amplitude^dagger."""
    amplitude = np.asarray(amplitude, dtype=complex)
    return np.kron(amplitude.conj(), amplitude)


def coherent_port(
    first: np.ndarray,
    second: np.ndarray,
    relative_phase: float,
) -> np.ndarray:
    """Equal-weight coherent recombination of two history amplitudes."""
    return (first + np.exp(1.0j * relative_phase) * second) / math.sqrt(2.0)
