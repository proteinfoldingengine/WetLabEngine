from fractions import Fraction
import math

import pytest

from rank_selection import (
    admissible_ranks,
    average_channel_coefficients,
    invariant_rank_law,
    least_pruning_rank,
    minimal_internal_holonomy_pair,
    rank_simplex_dimension,
    retained_entropy_loss,
    self_visible_holonomy_possible,
)


def test_covariance_leaves_a_free_simplex_of_rank_weights():
    assert admissible_ranks(4) == (1, 2, 3)
    assert rank_simplex_dimension(4) == 2
    assert invariant_rank_law(4, {1: 1}) == {1: Fraction(1, 1), 2: Fraction(0, 1), 3: Fraction(0, 1)}
    assert invariant_rank_law(4, {3: 1}) == {1: Fraction(0, 1), 2: Fraction(0, 1), 3: Fraction(1, 1)}


def test_grassmannian_luders_average_channel_coefficients_are_exact():
    assert average_channel_coefficients(3, 1) == (Fraction(1, 4), Fraction(1, 4))
    assert average_channel_coefficients(3, 2) == (Fraction(5, 8), Fraction(1, 8))
    for rank in admissible_ranks(7):
        state_coeff, trace_coeff = average_channel_coefficients(7, rank)
        assert state_coeff + 7 * trace_coeff == 1


def test_least_nontrivial_pruning_selects_corank_one_uniquely():
    assert least_pruning_rank(3) == 2
    assert least_pruning_rank(8) == 7
    losses = [retained_entropy_loss(8, rank) for rank in admissible_ranks(8)]
    assert losses[-1] == min(losses)
    assert losses[-2] > losses[-1]
    assert math.isclose(retained_entropy_loss(3, 2), math.log(3 / 2), rel_tol=0, abs_tol=1e-15)


def test_internal_noncentral_holonomy_requires_rank_two_and_one_lost_direction():
    assert not self_visible_holonomy_possible(2, 1)
    assert self_visible_holonomy_possible(3, 2)
    assert self_visible_holonomy_possible(5, 2)
    assert self_visible_holonomy_possible(5, 4)
    assert not self_visible_holonomy_possible(5, 5)
    assert minimal_internal_holonomy_pair() == (3, 2)


def test_invalid_rank_laws_are_rejected():
    with pytest.raises(ValueError):
        invariant_rank_law(3, {0: 1})
    with pytest.raises(ValueError):
        invariant_rank_law(3, {1: -1, 2: 2})
    with pytest.raises(ValueError):
        invariant_rank_law(3, {1: 0, 2: 0})


def test_triadic_corank_one_closure_forces_qutrit_when_no_spectator_sector_is_allowed():
    from rank_selection import (
        corank_one_spectator_lower_bound,
        triadic_irreducible_internal_holonomy_pair,
    )

    assert corank_one_spectator_lower_bound(4, 3) == 1
    assert corank_one_spectator_lower_bound(8, 3) == 5
    assert corank_one_spectator_lower_bound(3, 3) == 0
    assert triadic_irreducible_internal_holonomy_pair() == (3, 2)
