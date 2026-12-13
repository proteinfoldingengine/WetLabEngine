"""Exact helpers for atomic repeatability, sharp actualization, and singular support loss."""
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


def choi_from_kraus(kraus: list[np.ndarray]) -> np.ndarray:
    """Choi matrix using column-vectorization."""
    if not kraus:
        raise ValueError("at least one Kraus operator is required")
    vectors = [np.asarray(k, dtype=complex).reshape(-1, order="F") for k in kraus]
    return sum(np.outer(v, v.conj()) for v in vectors)


def apply_branch(k: np.ndarray, rho: np.ndarray) -> np.ndarray:
    k = np.asarray(k, dtype=complex)
    rho = np.asarray(rho, dtype=complex)
    return k @ rho @ k.conj().T


def map_idempotence_error(k: np.ndarray) -> float:
    """Frobenius error between Ad_K composed with itself and Ad_K at Choi level."""
    first = choi_from_kraus([np.asarray(k, dtype=complex)])
    second = choi_from_kraus([np.asarray(k, dtype=complex) @ np.asarray(k, dtype=complex)])
    return float(np.linalg.norm(second - first))


def minimal_face_path(p: np.ndarray, strength: float) -> tuple[np.ndarray, np.ndarray]:
    """Two-outcome contraction path from identity to the sharp face projector p.

    K_s = P + (1-s)(I-P)
    J_s = sqrt(2s-s^2)(I-P)
    """
    p = np.asarray(p, dtype=complex)
    if p.ndim != 2 or p.shape[0] != p.shape[1]:
        raise ValueError("p must be square")
    if not 0.0 <= strength <= 1.0:
        raise ValueError("strength must lie in [0,1]")
    identity = np.eye(p.shape[0], dtype=complex)
    n = identity - p
    k = p + (1.0 - strength) * n
    j = math.sqrt(max(0.0, 2.0 * strength - strength * strength)) * n
    return k, j


def grassmannian_average_coefficients(d: int, rank: int) -> tuple[float, float]:
    """Coefficients of the normalized rank-r Grassmannian Lüders average channel.

    Phi_r(rho) = a rho + b Tr(rho) I.
    """
    if d < 2:
        raise ValueError("dimension must be at least two")
    if not 1 <= rank < d:
        raise ValueError("rank must be proper")
    denominator = float(d * d - 1)
    return (d * rank - 1) / denominator, (d - rank) / denominator


def normalized_corank_one_density(d: int) -> float:
    """Normalization c in G_P(rho)=c P rho P for Haar corank-one P."""
    if d < 2:
        raise ValueError("dimension must be at least two")
    return d / (d - 1)


def amplitude_damping_state(rho: np.ndarray, gamma: float, time: float) -> np.ndarray:
    """Exact qubit amplitude-damping semigroup control for finite-time faithfulness."""
    if gamma < 0.0 or time < 0.0:
        raise ValueError("gamma and time must be nonnegative")
    eta = math.exp(-gamma * time)
    e0 = np.array([[1.0, 0.0], [0.0, math.sqrt(eta)]], dtype=complex)
    e1 = np.array([[0.0, math.sqrt(1.0 - eta)], [0.0, 0.0]], dtype=complex)
    return apply_branch(e0, rho) + apply_branch(e1, rho)


def determinant_derivative_control(epsilon: float) -> tuple[float, int]:
    """Control family diag(1,1,epsilon), returning derivative and endpoint rank."""
    k = np.diag([1.0, 1.0, epsilon]).astype(complex)
    # det = epsilon, so derivative with respect to epsilon is one.
    return 1.0, int(np.linalg.matrix_rank(k, tol=1e-10))
