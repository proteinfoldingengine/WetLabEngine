import itertools
import math
from fractions import Fraction

import numpy as np

from closed_process_selection import (
    all_words,
    branch_update,
    coordinate_plane_projectors,
    cyclic_shift,
    entropy_rate_bits,
    finite_history_entropy_bits,
    fixed_words_under_cycle,
    max_cyclic_invariance_error,
    max_marginal_consistency_error,
    mixing_eigenvalues,
    stationary_distribution,
    transition_matrix,
    word_probability,
)


TOL = 1e-12


def test_qutrit_plane_instrument_is_normalized_and_uniform_on_symmetric_pin():
    projectors = coordinate_plane_projectors()
    assert np.linalg.norm(sum(projectors) / 2.0 - np.eye(3)) < TOL
    pin = np.eye(3, dtype=complex) / 3.0
    probabilities = [branch_update(pin, index)[0] for index in range(3)]
    assert np.linalg.norm(np.array(probabilities) - np.array([1 / 3] * 3)) < TOL


def test_conditioned_successors_give_exact_symmetric_transition_kernel():
    pin = np.eye(3, dtype=complex) / 3.0
    expected = transition_matrix()
    observed = np.zeros((3, 3))
    for first in range(3):
        _, state = branch_update(pin, first)
        for second in range(3):
            observed[first, second] = branch_update(state, second)[0]
    assert np.linalg.norm(observed - expected) < TOL
    assert np.linalg.norm(expected - np.array(
        [[1 / 2, 1 / 4, 1 / 4], [1 / 4, 1 / 2, 1 / 4], [1 / 4, 1 / 4, 1 / 2]]
    )) < TOL


def test_stationary_law_is_unique_and_mixing_but_not_dirac():
    transition = transition_matrix()
    stationary = stationary_distribution()
    assert np.linalg.norm(stationary @ transition - stationary) < TOL
    assert np.linalg.norm(mixing_eigenvalues() - np.array([1.0, 0.25, 0.25])) < TOL
    assert np.all(transition > 0.0)
    assert np.count_nonzero(stationary) == 3


def test_finite_path_law_is_exactly_marginally_consistent():
    assert max_marginal_consistency_error(5) == 0.0
    assert word_probability((0, 0, 0)) == Fraction(1, 12)
    assert word_probability((0, 1, 2)) == Fraction(1, 48)


def test_cyclic_symmetry_has_no_fixed_finite_history():
    assert max_cyclic_invariance_error(6) == 0.0
    for length in range(1, 7):
        assert fixed_words_under_cycle(length) == ()
        assert all(cyclic_shift(word) != word for word in all_words(length))


def test_ergodicity_and_typicality_do_not_collapse_to_one_history():
    assert abs(entropy_rate_bits() - 1.5) < TOL
    assert abs(finite_history_entropy_bits(4) - (math.log2(3.0) + 4.5)) < TOL
    words = list(all_words(4))
    assert len(words) == 81
    assert all(float(word_probability(word)) > 0.0 for word in words)
