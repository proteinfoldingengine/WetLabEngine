"""Gauge-invariant phase synchronization and local-correlation resource controls."""
from __future__ import annotations

import math
from collections.abc import Sequence

import numpy as np


def _normalize(vector: np.ndarray) -> np.ndarray:
    vector = np.asarray(vector, dtype=complex)
    return vector / np.linalg.norm(vector)


def ordered_triangle(orientation: int = 1) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Return the +/- oriented Pancharatnam qubit triangle."""
    if orientation not in (-1, 1):
        raise ValueError("orientation must be +1 or -1")
    p = np.array([1.0, 0.0], dtype=complex)
    q = _normalize(np.array([1.0, 1.0], dtype=complex))
    r = _normalize(np.array([1.0, 1j * orientation], dtype=complex))
    return p, q, r


def gauge_states(states: Sequence[np.ndarray], phases: Sequence[float]) -> tuple[np.ndarray, ...]:
    if len(states) != len(phases):
        raise ValueError("one phase is required per state")
    return tuple(
        np.exp(1j * phase) * np.asarray(state, dtype=complex)
        for state, phase in zip(states, phases)
    )


def bargmann_invariant(states: Sequence[np.ndarray]) -> complex:
    if len(states) < 3:
        raise ValueError("at least three states are required")
    product = 1.0 + 0.0j
    for index, state in enumerate(states):
        following = states[(index + 1) % len(states)]
        product *= np.vdot(state, following)
    return complex(product)


def residual_pancharatnam_phase(states: Sequence[np.ndarray]) -> tuple[tuple[float, ...], float]:
    """Parallelize the first n-1 edges and return the unavoidable closing phase."""
    if len(states) < 3:
        raise ValueError("at least three states are required")
    phases = [0.0]
    for index in range(len(states) - 1):
        overlap = np.vdot(states[index], states[index + 1])
        if abs(overlap) == 0.0:
            raise ValueError("adjacent states must be nonorthogonal")
        phases.append(phases[-1] - float(np.angle(overlap)))
    gauged = gauge_states(states, phases)
    edge_phases = tuple(
        float(np.angle(np.vdot(gauged[index], gauged[(index + 1) % len(gauged)])))
        for index in range(len(gauged))
    )
    return edge_phases[:-1], edge_phases[-1]


def active_holonomy(angle: float = math.pi / 12.0) -> np.ndarray:
    cosine, sine = math.cos(angle), math.sin(angle)
    return np.array(
        [
            [1.0, 0.0, 0.0],
            [0.0, cosine, -sine],
            [0.0, sine, cosine],
        ],
        dtype=complex,
    )


def synchronization_defect(holonomy: np.ndarray) -> float:
    """Frobenius mismatch of the transported active frame after one closed loop."""
    holonomy = np.asarray(holonomy, dtype=complex)
    if holonomy.shape != (3, 3):
        raise ValueError("the qutrit holonomy must be 3 by 3")
    return float(np.linalg.norm(holonomy[1:, 1:] - np.eye(2)))


def canonical_defect(contraction: np.ndarray, tolerance: float = 1e-12) -> np.ndarray:
    """Positive defect sqrt(I-M^dagger M) in the canonical two-branch completion."""
    contraction = np.asarray(contraction, dtype=complex)
    metric = np.eye(contraction.shape[1], dtype=complex) - contraction.conj().T @ contraction
    metric = (metric + metric.conj().T) / 2.0
    eigenvalues, eigenvectors = np.linalg.eigh(metric)
    if float(np.min(eigenvalues)) < -tolerance:
        raise ValueError("operator is not a contraction")
    eigenvalues = np.maximum(eigenvalues, 0.0)
    return eigenvectors @ np.diag(np.sqrt(eigenvalues)) @ eigenvectors.conj().T


def bell_branch_probability(kraus: np.ndarray) -> float:
    kraus = np.asarray(kraus, dtype=complex)
    return float(np.trace(kraus.conj().T @ kraus).real / 2.0)


def bell_branch_concurrence(kraus: np.ndarray) -> float:
    kraus = np.asarray(kraus, dtype=complex)
    trace = float(np.trace(kraus.conj().T @ kraus).real)
    if trace <= 0.0:
        raise ValueError("zero branch has no normalized concurrence")
    return float(2.0 * abs(np.linalg.det(kraus)) / trace)


def average_bell_concurrence(kraus_operators: Sequence[np.ndarray]) -> float:
    return float(
        sum(
            bell_branch_probability(kraus) * bell_branch_concurrence(kraus)
            for kraus in kraus_operators
        )
    )
