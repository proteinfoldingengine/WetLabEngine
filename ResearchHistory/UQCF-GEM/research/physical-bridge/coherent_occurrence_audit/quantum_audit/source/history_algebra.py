"""Factorization-free history-algebra completion for finite quantum instruments."""
from __future__ import annotations

import itertools
import math
from typing import Iterable, Sequence

import numpy as np

TOL = 1e-12


def _projector(vector: Sequence[complex]) -> np.ndarray:
    value = np.asarray(vector, dtype=complex)
    norm = float(np.linalg.norm(value))
    if norm <= TOL:
        raise ValueError("projector vector must be nonzero")
    value = value / norm
    return np.outer(value, value.conj())


def tetrahedral_projectors() -> list[np.ndarray]:
    """Return four noncommuting rank-two qutrit projectors from a tight frame."""
    normals = (
        (1.0, 1.0, 1.0),
        (1.0, -1.0, -1.0),
        (-1.0, 1.0, -1.0),
        (-1.0, -1.0, 1.0),
    )
    identity = np.eye(3, dtype=complex)
    return [identity - _projector(vector) for vector in normals]


def tetrahedral_weight() -> float:
    """Normalization c for branches E_a(rho)=c P_a rho P_a."""
    return 3.0 / 8.0


def branch_amplitude(
    projectors: Sequence[np.ndarray],
    word: Sequence[int],
    weight: float,
) -> np.ndarray:
    if weight <= 0.0:
        raise ValueError("weight must be positive")
    if not projectors:
        raise ValueError("at least one projector is required")
    dimension = projectors[0].shape[0]
    amplitude = np.eye(dimension, dtype=complex)
    scale = math.sqrt(weight)
    for index in word:
        amplitude = scale * np.asarray(projectors[index], dtype=complex) @ amplitude
    return amplitude


def branch_unnormalized_state(
    rho: np.ndarray,
    projectors: Sequence[np.ndarray],
    word: Sequence[int],
    weight: float,
) -> np.ndarray:
    amplitude = branch_amplitude(projectors, word, weight)
    rho = np.asarray(rho, dtype=complex)
    return amplitude @ rho @ amplitude.conj().T


def branch_probability(
    rho: np.ndarray,
    projectors: Sequence[np.ndarray],
    word: Sequence[int],
    weight: float,
) -> float:
    return float(np.trace(branch_unnormalized_state(rho, projectors, word, weight)).real)


def branch_state(
    rho: np.ndarray,
    projectors: Sequence[np.ndarray],
    word: Sequence[int],
    weight: float,
) -> np.ndarray:
    value = branch_unnormalized_state(rho, projectors, word, weight)
    probability = float(np.trace(value).real)
    if probability <= TOL:
        raise ValueError("history has zero probability")
    return value / probability


def history_distribution(
    rho: np.ndarray,
    projectors: Sequence[np.ndarray],
    depth: int,
    weight: float,
) -> dict[tuple[int, ...], float]:
    if depth < 0:
        raise ValueError("depth must be nonnegative")
    outcomes = range(len(projectors))
    return {
        tuple(word): branch_probability(rho, projectors, word, weight)
        for word in itertools.product(outcomes, repeat=depth)
    }


def parent_probability_from_children(
    distribution: dict[tuple[int, ...], float],
    prefix: Sequence[int],
) -> float:
    prefix_tuple = tuple(prefix)
    target_length = len(prefix_tuple) + 1
    return sum(
        probability
        for word, probability in distribution.items()
        if len(word) == target_length and word[: len(prefix_tuple)] == prefix_tuple
    )


def transition_matrix(projectors: Sequence[np.ndarray], weight: float) -> np.ndarray:
    if not projectors:
        raise ValueError("at least one projector is required")
    ranks = [int(round(float(np.trace(projector).real))) for projector in projectors]
    if len(set(ranks)) != 1:
        raise ValueError("projectors must have a common rank")
    rank = ranks[0]
    count = len(projectors)
    matrix = np.zeros((count, count), dtype=float)
    for source, source_projector in enumerate(projectors):
        conditioned = np.asarray(source_projector, dtype=complex) / rank
        for target, target_projector in enumerate(projectors):
            matrix[source, target] = weight * float(
                np.trace(np.asarray(target_projector) @ conditioned).real
            )
    return matrix


def conditioned_trace_distance(left: np.ndarray, right: np.ndarray) -> float:
    difference = np.asarray(left, dtype=complex) - np.asarray(right, dtype=complex)
    difference = (difference + difference.conj().T) / 2.0
    return 0.5 * float(np.sum(np.abs(np.linalg.eigvalsh(difference))))


def algebra_dimension_lower_bound(system_dimension: int, records: int) -> int:
    """Minimum complex algebra dimension for exact central records with full M_d fibers."""
    if system_dimension < 1 or records < 1:
        raise ValueError("system_dimension and records must be positive")
    return records * system_dimension * system_dimension


def canonical_history_dimensions(
    system_dimension: int,
    outcomes: int,
    depth: int,
) -> dict[str, int]:
    if system_dimension < 1 or outcomes < 1 or depth < 0:
        raise ValueError("invalid history dimensions")
    histories = outcomes**depth
    return {
        "histories": histories,
        "center_dimension": histories,
        "hilbert_dimension": system_dimension * histories,
        "algebra_dimension": system_dimension * system_dimension * histories,
    }


def history_tree_counts(outcomes: int, depth: int) -> dict[str, int]:
    if outcomes < 1 or depth < 0:
        raise ValueError("invalid tree dimensions")
    if outcomes == 1:
        nodes = depth + 1
    else:
        nodes = (outcomes ** (depth + 1) - 1) // (outcomes - 1)
    leaves = outcomes**depth
    return {"nodes": nodes, "edges": nodes - 1, "leaves": leaves}
