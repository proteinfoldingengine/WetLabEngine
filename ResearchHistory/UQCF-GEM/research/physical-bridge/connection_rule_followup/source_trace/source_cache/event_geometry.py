"""Basis-free transport and holonomy from ordered rank-one event records."""
from __future__ import annotations

import math
import numpy as np

TOL = 1e-12


def projector(vector) -> np.ndarray:
    vector = np.asarray(vector, dtype=complex)
    vector = vector / np.linalg.norm(vector)
    return np.outer(vector, vector.conj())


def support_projector(p: np.ndarray, q: np.ndarray, tol: float = TOL) -> np.ndarray:
    values, vectors = np.linalg.eigh(p + q)
    support = vectors[:, values > tol]
    return support @ support.conj().T


def overlap(p: np.ndarray, q: np.ndarray) -> float:
    return float(np.trace(p @ q).real)


def fubini_study_distance(p: np.ndarray, q: np.ndarray) -> float:
    w = min(1.0, max(0.0, overlap(p, q)))
    return float(math.acos(math.sqrt(w)))


def canonical_transport(p: np.ndarray, q: np.ndarray, tol: float = TOL) -> np.ndarray:
    w = overlap(p, q)
    if not (tol < w < 1.0 - tol):
        raise ValueError("canonical transport requires distinct nonorthogonal rays")
    support = support_projector(p, q, tol)
    generator = (q @ p - p @ q) / math.sqrt(w * (1.0 - w))
    theta = math.acos(math.sqrt(w))
    identity = np.eye(p.shape[0], dtype=complex)
    return identity - support + math.cos(theta) * support + math.sin(theta) * generator


def bargmann_invariant(p: np.ndarray, q: np.ndarray, r: np.ndarray) -> complex:
    return complex(np.trace(p @ q @ r))


def triangle_holonomy(p: np.ndarray, q: np.ndarray, r: np.ndarray) -> np.ndarray:
    return canonical_transport(r, p) @ canonical_transport(q, r) @ canonical_transport(p, q)
