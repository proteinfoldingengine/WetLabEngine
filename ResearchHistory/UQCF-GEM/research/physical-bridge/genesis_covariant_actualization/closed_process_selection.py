"""Exact finite control for closed-process consistency versus single-history actuality."""
from __future__ import annotations

from fractions import Fraction
import itertools
import math
from typing import Iterable

import numpy as np

LABELS = (0, 1, 2)
INITIAL = (Fraction(1, 3),) * 3
TRANSITION = tuple(
    tuple(Fraction(1, 2) if i == j else Fraction(1, 4) for j in LABELS)
    for i in LABELS
)


def coordinate_plane_projectors() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    identity = np.eye(3, dtype=complex)
    projectors = []
    for index in LABELS:
        normal = np.zeros(3, dtype=complex)
        normal[index] = 1.0
        projectors.append(identity - np.outer(normal, normal.conj()))
    return tuple(projectors)  # type: ignore[return-value]


def branch_update(rho: np.ndarray, outcome: int) -> tuple[float, np.ndarray]:
    projectors = coordinate_plane_projectors()
    projector = projectors[outcome]
    unnormalized = Fraction(1, 2) * (projector @ rho @ projector)
    probability = float(np.trace(unnormalized).real)
    if probability <= 0.0:
        raise ValueError("outcome has zero probability")
    return probability, unnormalized / probability


def transition_matrix() -> np.ndarray:
    return np.array([[float(value) for value in row] for row in TRANSITION], dtype=float)


def word_probability(word: tuple[int, ...]) -> Fraction:
    if not word:
        return Fraction(1, 1)
    if any(symbol not in LABELS for symbol in word):
        raise ValueError("history symbols must be 0, 1, or 2")
    probability = INITIAL[word[0]]
    for left, right in zip(word, word[1:]):
        probability *= TRANSITION[left][right]
    return probability


def all_words(length: int) -> Iterable[tuple[int, ...]]:
    if length < 0:
        raise ValueError("length must be nonnegative")
    return itertools.product(LABELS, repeat=length)


def cyclic_shift(word: tuple[int, ...], amount: int = 1) -> tuple[int, ...]:
    return tuple((symbol + amount) % 3 for symbol in word)


def fixed_words_under_cycle(length: int) -> tuple[tuple[int, ...], ...]:
    return tuple(word for word in all_words(length) if cyclic_shift(word) == word)


def max_marginal_consistency_error(max_prefix_length: int = 4) -> float:
    worst = Fraction(0, 1)
    for length in range(max_prefix_length + 1):
        for prefix in all_words(length):
            parent = word_probability(prefix)
            children = sum((word_probability(prefix + (label,)) for label in LABELS), Fraction(0, 1))
            worst = max(worst, abs(parent - children))
    return float(worst)


def max_cyclic_invariance_error(max_length: int = 5) -> float:
    worst = Fraction(0, 1)
    for length in range(1, max_length + 1):
        for word in all_words(length):
            worst = max(worst, abs(word_probability(word) - word_probability(cyclic_shift(word))))
    return float(worst)


def entropy_rate_bits() -> float:
    row = TRANSITION[0]
    return -sum(float(value) * math.log2(float(value)) for value in row)


def finite_history_entropy_bits(length: int) -> float:
    if length < 1:
        return 0.0
    return math.log2(3.0) + (length - 1) * entropy_rate_bits()


def stationary_distribution() -> np.ndarray:
    return np.array([1.0 / 3.0] * 3)


def mixing_eigenvalues() -> np.ndarray:
    values = np.linalg.eigvals(transition_matrix())
    return np.sort(np.real_if_close(values).astype(float))[::-1]
