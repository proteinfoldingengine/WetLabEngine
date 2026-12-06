from fractions import Fraction as F

from branch_weight_access import (
    apply_kraus_sequence,
    coherent_overlap,
    cp_scale_control,
    helstrom_error,
    normalized,
    result_packet,
    reverse_weight,
    sequence_scale_control,
)
from internal_access_state import M_MINUS, M_PLUS, subnormalized_state


def test_general_one_step_cp_scale_invariance():
    tau = subnormalized_state((1, -1, 1))
    result = cp_scale_control(M_PLUS, tau, F(7, 13))
    assert result == {
        "probability_equal": True,
        "normalized_output_equal": True,
        "output_scales_linearly": True,
    }


def test_finite_adaptive_sequence_remains_scale_blind():
    tau = subnormalized_state((1, 1, -1))
    sequence = (M_PLUS, M_MINUS, M_PLUS, M_MINUS)
    assert sequence_scale_control(sequence, tau, F(11, 17))
    first = apply_kraus_sequence(sequence, tau)
    second = apply_kraus_sequence(sequence, tuple(F(11, 17) * x for x in tau))
    assert normalized(first) == normalized(second)


def test_reverse_history_weights_are_exact():
    assert reverse_weight(0) == F(1)
    assert reverse_weight(1) == F(4, 9)
    assert reverse_weight(2) == F(16, 81)
    assert reverse_weight(24) == F(4, 9) ** 24


def test_coherent_reference_states_are_not_orthogonal():
    overlap = coherent_overlap(reverse_weight(0), reverse_weight(1))
    assert abs(overlap - 2.0 / 3.0) < 1e-15
    assert overlap > 0.0
    for n in range(8):
        for m in range(n + 1, 8):
            assert coherent_overlap(reverse_weight(n), reverse_weight(m)) > 0.0


def test_no_finite_number_of_copies_gives_perfect_discrimination():
    overlap = coherent_overlap(reverse_weight(0), reverse_weight(1))
    for copies in (1, 2, 5, 10, 20):
        assert overlap ** copies > 0.0
        assert helstrom_error(overlap, copies) > 0.0


def test_exact_one_copy_helstrom_value():
    overlap = coherent_overlap(reverse_weight(0), reverse_weight(1))
    expected = (1.0 - (5.0 ** 0.5) / 3.0) / 2.0
    assert abs(helstrom_error(overlap) - expected) < 1e-15


def test_result_packet():
    result = result_packet()
    assert result["cp_probability_scale_invariant"] is True
    assert result["cp_output_scale_invariant"] is True
    assert result["adaptive_sequence_scale_invariant"] is True
    assert abs(result["coherent_overlap_0_1"] - 2.0 / 3.0) < 1e-15
    assert result["exact_single_copy_discrimination"] is False
    assert result["minimum_orthogonal_labels_for_25_histories"] == 25
