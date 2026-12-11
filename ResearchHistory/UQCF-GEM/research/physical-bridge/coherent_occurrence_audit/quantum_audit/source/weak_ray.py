"""Basis-free unsharp covariant ray instrument on one finite-dimensional system."""
from __future__ import annotations

from collections.abc import Iterable
import numpy as np


def projector(vector: np.ndarray) -> np.ndarray:
    vector = np.asarray(vector, dtype=complex)
    norm = np.linalg.norm(vector)
    if norm == 0:
        raise ValueError("projector vector must be nonzero")
    vector = vector / norm
    return np.outer(vector, vector.conj())


def _validate_projector(p: np.ndarray) -> np.ndarray:
    p = np.asarray(p, dtype=complex)
    if p.ndim != 2 or p.shape[0] != p.shape[1]:
        raise ValueError("projector must be a square matrix")
    if not np.allclose(p, p.conj().T, atol=1e-12):
        raise ValueError("projector must be Hermitian")
    if not np.allclose(p @ p, p, atol=1e-12):
        raise ValueError("projector must be idempotent")
    if not np.isclose(np.trace(p).real, 1.0, atol=1e-12):
        raise ValueError("projector must have rank one")
    return p


def _validate_eta(eta: float) -> float:
    eta = float(eta)
    if not 0.0 <= eta <= 1.0:
        raise ValueError("eta must lie in [0, 1]")
    return eta


def effect(p: np.ndarray, eta: float) -> np.ndarray:
    p = _validate_projector(p)
    eta = _validate_eta(eta)
    d = p.shape[0]
    return (1.0 - eta) * np.eye(d, dtype=complex) + eta * d * p


def kraus(p: np.ndarray, eta: float) -> np.ndarray:
    p = _validate_projector(p)
    eta = _validate_eta(eta)
    d = p.shape[0]
    along = np.sqrt(1.0 + eta * (d - 1))
    across = np.sqrt(1.0 - eta)
    return along * p + across * (np.eye(d, dtype=complex) - p)


def branch_update(rho: np.ndarray, p: np.ndarray, eta: float) -> tuple[float, np.ndarray]:
    rho = np.asarray(rho, dtype=complex)
    p = _validate_projector(p)
    if rho.shape != p.shape:
        raise ValueError("rho and projector must have the same dimension")
    k = kraus(p, eta)
    unnormalized = k @ rho @ k.conj().T
    density = float(np.trace(unnormalized).real)
    if density <= 0.0:
        raise ValueError("branch has zero probability density")
    sigma = unnormalized / density
    sigma = (sigma + sigma.conj().T) / 2
    return density, sigma


def sequential_update(
    rho: np.ndarray,
    outcomes: Iterable[np.ndarray],
    eta: float,
) -> tuple[float, np.ndarray]:
    density = 1.0
    state = np.asarray(rho, dtype=complex)
    for outcome in outcomes:
        conditional_density, state = branch_update(state, outcome, eta)
        density *= conditional_density
    return density, state
