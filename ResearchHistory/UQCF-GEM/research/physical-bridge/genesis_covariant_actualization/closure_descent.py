"""Closure-triggered holonomy descent helpers.

Finite-dimensional utilities used to test whether a completed projector loop
can derive a basis-free record algebra from its own holonomy.
"""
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


def _positive_inverse_sqrt(matrix: np.ndarray, tol: float = TOL) -> np.ndarray:
    matrix = np.asarray(matrix, dtype=complex)
    matrix = (matrix + matrix.conj().T) / 2.0
    values, vectors = np.linalg.eigh(matrix)
    if float(np.min(values)) <= tol:
        raise ValueError("matrix is not positive definite")
    return vectors @ np.diag(values ** -0.5) @ vectors.conj().T


def direct_rotation(p: np.ndarray, q: np.ndarray, tol: float = TOL) -> np.ndarray:
    """Kato direct rotation carrying ran(p) to ran(q)."""
    p = np.asarray(p, dtype=complex)
    q = np.asarray(q, dtype=complex)
    if p.shape != q.shape or p.ndim != 2 or p.shape[0] != p.shape[1]:
        raise ValueError("p and q must be square matrices of the same size")
    if np.linalg.norm(p @ p - p) > 100 * tol or np.linalg.norm(q @ q - q) > 100 * tol:
        raise ValueError("p and q must be projectors")
    if abs(float(np.trace(p).real) - float(np.trace(q).real)) > 100 * tol:
        raise ValueError("p and q must have equal rank")
    identity = np.eye(p.shape[0], dtype=complex)
    intertwiner = q @ p + (identity - q) @ (identity - p)
    metric = identity - (p - q) @ (p - q)
    return intertwiner @ _positive_inverse_sqrt(metric, tol)


def loop_holonomy(projectors: list[np.ndarray]) -> np.ndarray:
    """Canonical direct-rotation holonomy around an ordered closed loop."""
    if len(projectors) < 2:
        raise ValueError("a closed loop requires at least two records")
    result = np.eye(projectors[0].shape[0], dtype=complex)
    for index, p in enumerate(projectors):
        q = projectors[(index + 1) % len(projectors)]
        result = direct_rotation(p, q) @ result
    return result


def holonomy_noncentrality(unitary: np.ndarray, support: np.ndarray) -> float:
    """Frobenius distance of the support-restricted holonomy from a scalar."""
    unitary = np.asarray(unitary, dtype=complex)
    support = np.asarray(support, dtype=complex)
    rank = int(round(float(np.trace(support).real)))
    if rank <= 0:
        raise ValueError("support must be nonzero")
    restricted = support @ unitary @ support
    scalar = np.trace(restricted) / rank
    return float(np.linalg.norm(restricted - scalar * support))


def _spectral_projectors(normal: np.ndarray, tol: float = 1e-10) -> list[np.ndarray]:
    """Spectral projectors of a normal matrix, grouped by equal eigenvalue."""
    normal = np.asarray(normal, dtype=complex)
    if np.linalg.norm(normal @ normal.conj().T - normal.conj().T @ normal) > 100 * tol:
        raise ValueError("spectral pinching requires a normal operator")
    values, vectors = np.linalg.eig(normal)
    groups: list[list[int]] = []
    representatives: list[complex] = []
    for index, value in enumerate(values):
        for group_index, representative in enumerate(representatives):
            if abs(value - representative) <= tol:
                groups[group_index].append(index)
                break
        else:
            representatives.append(value)
            groups.append([index])

    projectors: list[np.ndarray] = []
    for group in groups:
        columns = vectors[:, group]
        q, _ = np.linalg.qr(columns)
        projectors.append(q @ q.conj().T)
    return projectors


def spectral_pinching(normal: np.ndarray, matrix: np.ndarray, tol: float = 1e-10) -> np.ndarray:
    """Trace-preserving conditional expectation onto the commutant of normal."""
    matrix = np.asarray(matrix, dtype=complex)
    return sum(r @ matrix @ r for r in _spectral_projectors(normal, tol))


def commutant_dimension(matrix: np.ndarray, tol: float = 1e-10) -> int:
    """Complex dimension of {X : XA = AX}."""
    matrix = np.asarray(matrix, dtype=complex)
    d = matrix.shape[0]
    coefficient = np.kron(matrix.T, np.eye(d)) - np.kron(np.eye(d), matrix)
    rank = int(np.linalg.matrix_rank(coefficient, tol))
    return d * d - rank


def hermitian_part(unitary: np.ndarray) -> np.ndarray:
    unitary = np.asarray(unitary, dtype=complex)
    return (unitary + unitary.conj().T) / 2.0


def orientation_operator(unitary: np.ndarray, tol: float = TOL) -> np.ndarray:
    """Normalized self-adjoint orientation operator from a nontrivial unitary."""
    unitary = np.asarray(unitary, dtype=complex)
    raw = (unitary - unitary.conj().T) / (2.0j)
    scale = float(np.max(np.abs(np.linalg.eigvalsh(raw))))
    if scale <= tol:
        raise ValueError("unitary has no nontrivial orientation component")
    return raw / scale
