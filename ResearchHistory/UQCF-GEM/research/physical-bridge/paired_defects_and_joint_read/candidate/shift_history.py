"""Finite-depth power dilation and resolved-history controls for the Genesis closure."""
from __future__ import annotations

import itertools
from typing import Any

import numpy as np

from .paired_defects import paired_defects


def closure_contraction() -> np.ndarray:
    return np.array([[1 / 2, -1 / 3], [0.0, 2 / 3]], dtype=complex)


def _positive_sqrt(matrix: np.ndarray, tolerance: float = 1e-12) -> np.ndarray:
    matrix = np.asarray(matrix, dtype=complex)
    hermitian = (matrix + matrix.conj().T) / 2.0
    eigenvalues, eigenvectors = np.linalg.eigh(hermitian)
    if float(np.min(eigenvalues)) < -tolerance:
        raise ValueError("matrix is not positive semidefinite")
    eigenvalues = np.maximum(eigenvalues, 0.0)
    return eigenvectors @ np.diag(np.sqrt(eigenvalues)) @ eigenvectors.conj().T


def defect_operator(contraction: np.ndarray) -> np.ndarray:
    contraction = np.asarray(contraction, dtype=complex)
    identity = np.eye(contraction.shape[1], dtype=complex)
    return _positive_sqrt(identity - contraction.conj().T @ contraction)


def _adjoint_defect_operator(contraction: np.ndarray) -> np.ndarray:
    contraction = np.asarray(contraction, dtype=complex)
    identity = np.eye(contraction.shape[0], dtype=complex)
    return _positive_sqrt(identity - contraction @ contraction.conj().T)


def finite_cyclic_power_dilation(
    contraction: np.ndarray,
    tail_slots: int,
    *, backend: str = "numpy",
) -> tuple[np.ndarray, int]:
    """Return a finite cyclic Schaeffer-style unitary exact through power 2*tail_slots.

    Blocks are ordered L_N,...,L_1,H,R_1,...,R_N.  The Julia block couples
    H and R_1 into H and L_1; the remaining blocks shift, with L_N wrapping
    into R_N.  Starting in H, wraparound cannot return to H until power
    2*tail_slots+1.
    """
    contraction = np.asarray(contraction, dtype=complex)
    if contraction.ndim != 2 or contraction.shape[0] != contraction.shape[1]:
        raise ValueError("contraction must be square")
    if tail_slots < 1:
        raise ValueError("tail_slots must be positive")

    dimension = contraction.shape[0]
    defect, adjoint_defect = paired_defects(contraction, backend=backend)
    block_count = 2 * tail_slots + 1
    unitary = np.zeros((block_count * dimension, block_count * dimension), dtype=complex)

    def block(index: int) -> slice:
        return slice(index * dimension, (index + 1) * dimension)

    carrier = tail_slots

    def left(slot: int) -> int:
        return tail_slots - slot

    def right(slot: int) -> int:
        return tail_slots + slot

    unitary[block(carrier), block(carrier)] = contraction
    unitary[block(carrier), block(right(1))] = adjoint_defect
    unitary[block(left(1)), block(carrier)] = defect
    unitary[block(left(1)), block(right(1))] = -contraction.conj().T

    identity = np.eye(dimension, dtype=complex)
    for slot in range(1, tail_slots):
        unitary[block(left(slot + 1)), block(left(slot))] = identity
        unitary[block(right(slot)), block(right(slot + 1))] = identity

    unitary[block(right(tail_slots)), block(left(tail_slots))] = identity
    return unitary, carrier


def _carrier_embedding(total_dimension: int, carrier_block: int, carrier_dim: int) -> np.ndarray:
    embedding = np.zeros((total_dimension, carrier_dim), dtype=complex)
    start = carrier_block * carrier_dim
    embedding[start : start + carrier_dim, :] = np.eye(carrier_dim, dtype=complex)
    return embedding


def compression_power_error(
    unitary: np.ndarray,
    carrier_block: int,
    contraction: np.ndarray,
    power: int,
) -> float:
    contraction = np.asarray(contraction, dtype=complex)
    if power < 0:
        raise ValueError("power must be nonnegative")
    carrier_dim = contraction.shape[0]
    embedding = _carrier_embedding(unitary.shape[0], carrier_block, carrier_dim)
    compressed = embedding.conj().T @ np.linalg.matrix_power(unitary, power) @ embedding
    return float(np.linalg.norm(compressed - np.linalg.matrix_power(contraction, power)))


def first_exit_profile(
    contraction: np.ndarray,
    state: np.ndarray,
    depth: int,
) -> dict[str, Any]:
    """Return first-defect probabilities and survival through `depth` successes."""
    contraction = np.asarray(contraction, dtype=complex)
    state = np.asarray(state, dtype=complex)
    if depth < 0:
        raise ValueError("depth must be nonnegative")
    defect = defect_operator(contraction)
    current = state.copy()
    probabilities: list[float] = []
    for _ in range(depth):
        probabilities.append(float(np.linalg.norm(defect @ current) ** 2))
        current = contraction @ current
    return {
        "defect_probabilities": probabilities,
        "survival_probability": float(np.linalg.norm(current) ** 2),
    }


def dilation_profile_at_horizon(
    contraction: np.ndarray,
    state: np.ndarray,
    tail_slots: int,
) -> list[float]:
    """Read the chronological first-exit profile from the cyclic dilation at 2N."""
    contraction = np.asarray(contraction, dtype=complex)
    state = np.asarray(state, dtype=complex)
    unitary, carrier_block = finite_cyclic_power_dilation(contraction, tail_slots)
    dimension = contraction.shape[0]
    embedded = np.zeros(unitary.shape[0], dtype=complex)
    embedded[carrier_block * dimension : (carrier_block + 1) * dimension] = state
    evolved = np.linalg.matrix_power(unitary, 2 * tail_slots) @ embedded

    block_probabilities = [
        float(np.linalg.norm(evolved[index * dimension : (index + 1) * dimension]) ** 2)
        for index in range(2 * tail_slots + 1)
    ]
    # At the horizon, right blocks carry defect times 0..N-1 and left blocks
    # carry defect times N..2N-1.  Return chronological defects, then survival.
    right = block_probabilities[carrier_block + 1 :]
    left = block_probabilities[:carrier_block]
    survival = block_probabilities[carrier_block]
    return right + left + [survival]


def _history_amplitude(contraction: np.ndarray, word: str) -> np.ndarray:
    contraction = np.asarray(contraction, dtype=complex)
    defect = defect_operator(contraction)
    amplitude = np.eye(contraction.shape[0], dtype=complex)
    for symbol in word:
        if symbol == "S":
            amplitude = contraction @ amplitude
        elif symbol == "F":
            amplitude = defect @ amplitude
        else:
            raise ValueError("history symbols must be S or F")
    return amplitude


def _next_success_probability(contraction: np.ndarray, vector: np.ndarray) -> float:
    norm_squared = float(np.vdot(vector, vector).real)
    if norm_squared <= 0.0:
        raise ValueError("zero branch vector has no conditioned future")
    effect = contraction.conj().T @ contraction
    return float(np.vdot(vector, effect @ vector).real / norm_squared)


def branch_statistics(
    contraction: np.ndarray,
    state: np.ndarray,
    word: str,
) -> dict[str, Any]:
    amplitude = _history_amplitude(contraction, word)
    vector = amplitude @ np.asarray(state, dtype=complex)
    probability = float(np.vdot(vector, vector).real)
    return {
        "word": word,
        "successes": word.count("S"),
        "defects": word.count("F"),
        "amplitude": amplitude,
        "vector": vector,
        "probability": probability,
        "next_success_probability": _next_success_probability(contraction, vector),
    }


def resolved_tree(
    contraction: np.ndarray,
    state: np.ndarray,
    depth: int,
) -> dict[str, dict[str, Any]]:
    if depth < 0:
        raise ValueError("depth must be nonnegative")
    return {
        "".join(symbols): branch_statistics(contraction, state, "".join(symbols))
        for symbols in itertools.product("SF", repeat=depth)
    }


def projective_trace_distance(first: np.ndarray, second: np.ndarray) -> float:
    first = np.asarray(first, dtype=complex)
    second = np.asarray(second, dtype=complex)
    first_norm = np.linalg.norm(first)
    second_norm = np.linalg.norm(second)
    if first_norm == 0.0 or second_norm == 0.0:
        raise ValueError("projective distance is undefined for zero vectors")
    overlap = abs(np.vdot(first, second)) / (first_norm * second_norm)
    overlap = min(1.0, max(0.0, float(overlap)))
    return float(np.sqrt(max(0.0, 1.0 - overlap * overlap)))


def unique_ray_count(tree: dict[str, dict[str, Any]], decimals: int = 10) -> int:
    keys: set[tuple[float, ...]] = set()
    for data in tree.values():
        vector = np.asarray(data["vector"], dtype=complex)
        vector = vector / np.linalg.norm(vector)
        nonzero = np.flatnonzero(np.abs(vector) > 1e-12)
        if nonzero.size and vector[nonzero[0]].real < 0:
            vector = -vector
        key_values = np.concatenate([vector.real, vector.imag])
        keys.add(tuple(np.round(key_values, decimals)))
    return len(keys)


def capacity_profile(
    carrier_dim: int,
    defect_rank: int,
    outcomes: int,
    depth: int,
) -> dict[str, int]:
    if min(carrier_dim, defect_rank, outcomes) < 1 or depth < 0:
        raise ValueError("dimensions/outcomes must be positive and depth nonnegative")
    labels = outcomes**depth
    return {
        "power_dilation_hilbert_dim": carrier_dim + depth * defect_rank,
        "first_exit_labels": depth + 1,
        "resolved_history_labels": labels,
        "resolved_history_hilbert_dim": carrier_dim * labels,
        "resolved_history_algebra_dim": carrier_dim * carrier_dim * labels,
    }


def hankel_matrix(
    contraction: np.ndarray,
    state: np.ndarray,
    prefixes: tuple[str, ...] | list[str],
    suffixes: tuple[str, ...] | list[str],
) -> np.ndarray:
    """History-to-future probability matrix H[prefix,suffix]=P(prefix+suffix)."""
    return np.array(
        [
            [branch_statistics(contraction, state, prefix + suffix)["probability"] for suffix in suffixes]
            for prefix in prefixes
        ],
        dtype=float,
    )


def numerical_rank(matrix: np.ndarray, tolerance: float = 1e-11) -> int:
    return int(np.linalg.matrix_rank(np.asarray(matrix, dtype=float), tolerance))
