"""Approximate holonomy descent and fixed-capacity cumulative-holonomy compression."""
from __future__ import annotations

import math
from collections.abc import Iterable

import numpy as np

TOL = 1e-10


def projector(vector: np.ndarray) -> np.ndarray:
    vector = np.asarray(vector, dtype=complex)
    norm = float(np.linalg.norm(vector))
    if norm <= TOL:
        raise ValueError("projector requires a nonzero vector")
    vector = vector / norm
    return np.outer(vector, vector.conj())


def qutrit_holonomy() -> np.ndarray:
    """Exact control holonomy 1 direct-sum R(pi/12)."""
    theta = math.pi / 12.0
    return np.array(
        [
            [1.0, 0.0, 0.0],
            [0.0, math.cos(theta), -math.sin(theta)],
            [0.0, math.sin(theta), math.cos(theta)],
        ],
        dtype=complex,
    )


def closure_projectors() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    identity = np.eye(3, dtype=complex)
    e0 = np.array([1.0, 0.0, 0.0], dtype=complex)
    n1 = np.array([1.0, 1.0, 0.0], dtype=complex) / math.sqrt(2.0)
    n2 = np.array([1.0, 1.0, 1.0], dtype=complex) / math.sqrt(3.0)
    return identity - projector(e0), identity - projector(n1), identity - projector(n2)


def _spectral_projectors(unitary: np.ndarray, tol: float = TOL) -> list[np.ndarray]:
    unitary = np.asarray(unitary, dtype=complex)
    values, vectors = np.linalg.eig(unitary)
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
        subspace = vectors[:, group]
        q, _ = np.linalg.qr(subspace)
        projectors.append(q @ q.conj().T)
    return projectors


def spectral_pinching(unitary: np.ndarray, observable: np.ndarray) -> np.ndarray:
    observable = np.asarray(observable, dtype=complex)
    return sum(r @ observable @ r for r in _spectral_projectors(unitary))


def soft_descent(unitary: np.ndarray, observable: np.ndarray, eta: float) -> np.ndarray:
    """Phi_eta = eta*id + (1-eta)*E_V for 0 <= eta <= 1."""
    if not 0.0 <= eta <= 1.0:
        raise ValueError("eta must lie in [0,1]")
    observable = np.asarray(observable, dtype=complex)
    pinched = spectral_pinching(unitary, observable)
    return eta * observable + (1.0 - eta) * pinched


def orientation_operator(unitary: np.ndarray, tol: float = TOL) -> np.ndarray:
    """Normalize the anti-Hermitian part by its nonzero operator norm."""
    skew = (unitary - unitary.conj().T) / (2j)
    norm = float(np.linalg.norm(skew, ord=2))
    if norm <= tol:
        raise ValueError("unitary has no orientation-sensitive anti-Hermitian part")
    return skew / norm


def superoperator_spectrum(unitary: np.ndarray, eta: float) -> np.ndarray:
    """Numerical eigenvalues of Phi_eta on matrix space."""
    d = unitary.shape[0]
    columns = []
    for row in range(d):
        for col in range(d):
            basis = np.zeros((d, d), dtype=complex)
            basis[row, col] = 1.0
            columns.append(soft_descent(unitary, basis, eta).reshape(-1))
    matrix = np.stack(columns, axis=1)
    values = np.linalg.eigvals(matrix)
    values = np.real_if_close(values, tol=1000)
    return np.sort(values.astype(complex).real)


def holonomy_order(unitary: np.ndarray, max_order: int = 256, tol: float = TOL) -> int | None:
    identity = np.eye(unitary.shape[0], dtype=complex)
    power = np.eye(unitary.shape[0], dtype=complex)
    for order in range(1, max_order + 1):
        power = power @ unitary
        if float(np.linalg.norm(power - identity)) <= tol:
            return order
    return None


def cumulative_residue(orientations: Iterable[int], order: int) -> int:
    if order <= 0:
        raise ValueError("order must be positive")
    total = 0
    for orientation in orientations:
        if orientation not in (-1, 1):
            raise ValueError("orientations must be +/-1")
        total += orientation
    return total % order


def reachable_residues(order: int, max_depth: int) -> set[int]:
    if order <= 0 or max_depth < 0:
        raise ValueError("invalid order or depth")
    reachable = {0}
    frontier = {0}
    for _ in range(max_depth):
        frontier = {(value + step) % order for value in frontier for step in (-1, 1)}
        reachable.update(frontier)
    return reachable


def archive_dimensions(order: int, fiber_dimension: int) -> dict[str, int]:
    if order <= 0 or fiber_dimension <= 0:
        raise ValueError("dimensions must be positive")
    return {
        "center": order,
        "hilbert": order * fiber_dimension,
        "algebra": order * fiber_dimension * fiber_dimension,
    }
