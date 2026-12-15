"""Exact rank-selection facts for covariant sharp subspace actualization."""
from __future__ import annotations

from fractions import Fraction
import math
from typing import Mapping


def _check_dimension(dimension: int) -> None:
    if not isinstance(dimension, int) or dimension < 2:
        raise ValueError("dimension must be an integer at least 2")


def _check_rank(dimension: int, rank: int) -> None:
    _check_dimension(dimension)
    if not isinstance(rank, int) or not 1 <= rank < dimension:
        raise ValueError("rank must satisfy 1 <= rank < dimension")


def admissible_ranks(dimension: int) -> tuple[int, ...]:
    _check_dimension(dimension)
    return tuple(range(1, dimension))


def rank_simplex_dimension(dimension: int) -> int:
    """Dimension of the free invariant rank-weight simplex."""
    return len(admissible_ranks(dimension)) - 1


def invariant_rank_law(
    dimension: int, weights: Mapping[int, int | float | Fraction]
) -> dict[int, Fraction]:
    """Normalize arbitrary nonnegative weights over Grassmannian rank orbits."""
    ranks = admissible_ranks(dimension)
    normalized: dict[int, Fraction] = {rank: Fraction(0, 1) for rank in ranks}
    for rank, weight in weights.items():
        _check_rank(dimension, rank)
        fraction = Fraction(weight)
        if fraction < 0:
            raise ValueError("rank weights must be nonnegative")
        normalized[rank] += fraction
    total = sum(normalized.values(), Fraction(0, 1))
    if total <= 0:
        raise ValueError("rank weights must have positive total mass")
    return {rank: value / total for rank, value in normalized.items()}


def average_channel_coefficients(dimension: int, rank: int) -> tuple[Fraction, Fraction]:
    """Return a,b for Phi_r(X)=a X+b Tr(X) I for the normalized Haar-Luders law."""
    _check_rank(dimension, rank)
    denominator = dimension * dimension - 1
    state_coefficient = Fraction(dimension * rank - 1, denominator)
    trace_coefficient = Fraction(dimension - rank, denominator)
    return state_coefficient, trace_coefficient


def retained_entropy_loss(dimension: int, rank: int) -> float:
    """Support-entropy reduction log(d)-log(r) from the maximally mixed pin."""
    _check_rank(dimension, rank)
    return math.log(dimension / rank)


def least_pruning_rank(dimension: int) -> int:
    """Largest proper retained support, uniquely minimizing nonzero support loss."""
    _check_dimension(dimension)
    return dimension - 1


def self_visible_holonomy_possible(dimension: int, rank: int) -> bool:
    """Noncentral same-carrier holonomy needs internal multiplicity and a proper subspace."""
    if not isinstance(dimension, int) or not isinstance(rank, int):
        return False
    return dimension >= 3 and 2 <= rank < dimension


def minimal_internal_holonomy_pair() -> tuple[int, int]:
    return 3, 2


def corank_one_spectator_lower_bound(dimension: int, event_count: int) -> int:
    """Minimum dimension left pointwise fixed by k corank-one event projectors."""
    _check_dimension(dimension)
    if not isinstance(event_count, int) or event_count < 0:
        raise ValueError("event_count must be a nonnegative integer")
    return max(dimension - event_count, 0)


def triadic_irreducible_internal_holonomy_pair() -> tuple[int, int]:
    """Unique d,r from triadic corank-one closure, no spectators, and noncentral holonomy."""
    return 3, 2
