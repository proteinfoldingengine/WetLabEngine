from fractions import Fraction as F

from predictive_sufficiency import (
    P1_EFFECT,
    branch_probability,
    branch_vector,
    conditioned_density,
    counterexample,
    expectation,
    frobenius_difference_squared,
    net_holonomy_residue,
    primitive_event_density,
    pure_trace_distance_squared,
    word_amplitude,
)

FIRST = (1, 1, -1)
SECOND = (1, -1, 1)


def test_same_cumulative_holonomy_residue():
    assert net_holonomy_residue(FIRST) == 1
    assert net_holonomy_residue(SECOND) == 1


def test_exact_composite_amplitudes_and_branch_vectors():
    assert word_amplitude(FIRST) == ((F(1, 8), F(-7, 36)), (F(-1, 12), F(23, 54)))
    assert word_amplitude(SECOND) == ((F(13, 72), F(-29, 108)), (F(-1, 9), F(10, 27)))
    assert branch_vector(FIRST) == (F(-7, 36), F(23, 54))
    assert branch_vector(SECOND) == (F(-29, 108), F(10, 27))


def test_same_residue_histories_have_different_weights_and_states():
    assert branch_probability(FIRST) == F(2557, 11664)
    assert branch_probability(SECOND) == F(2441, 11664)
    assert branch_probability(FIRST) - branch_probability(SECOND) == F(29, 2916)
    assert conditioned_density(FIRST) != conditioned_density(SECOND)
    assert pure_trace_distance_squared(FIRST, SECOND) == F(244036, 6241637)


def test_one_future_primitive_event_distinguishes_the_histories():
    rho_first = conditioned_density(FIRST)
    rho_second = conditioned_density(SECOND)
    assert expectation(P1_EFFECT, rho_first) == F(4673, 5114)
    assert expectation(P1_EFFECT, rho_second) == F(4041, 4882)
    gap = primitive_event_density(P1_EFFECT, rho_first) - primitive_event_density(P1_EFFECT, rho_second)
    assert gap == F(805467, 6241637)


def test_branch_amplitudes_remain_distinct_after_holonomy_compression():
    assert frobenius_difference_squared(FIRST, SECOND) == F(145, 11664)


def test_counterexample_packet_is_self_consistent():
    packet = counterexample()
    assert packet["residue"] == 1
    assert packet["probability_gap"] == F(29, 2916)
    assert packet["trace_distance_squared"] == F(244036, 6241637)
    assert packet["next_event_density_gap"] == F(805467, 6241637)
    assert packet["amplitude_gap_squared"] == F(145, 11664)
