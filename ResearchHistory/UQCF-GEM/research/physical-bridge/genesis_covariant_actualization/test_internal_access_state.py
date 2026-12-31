from fractions import Fraction as F
from itertools import product

from internal_access_state import (
    INITIAL,
    M_MINUS,
    M_PLUS,
    T_MINUS,
    T_PLUS,
    branch_vector,
    branch_weight,
    decode_word_from_vector,
    geometry_probe_gap,
    hankel_rank,
    matvec,
    net_holonomy_residue,
    normalized_state,
    rank_three_minor,
    scale_invariant_probability,
    state_update,
    subnormalized_state,
)

EMPTY = ()
REVERSE = (-1,)


def test_normalized_state_loses_reverse_history():
    assert normalized_state(EMPTY) == normalized_state(REVERSE)
    assert branch_weight(EMPTY) == F(1)
    assert branch_weight(REVERSE) == F(4, 9)
    assert net_holonomy_residue(EMPTY) == 0
    assert net_holonomy_residue(REVERSE) == 23


def test_twenty_four_reverse_closures_return_same_residue_but_not_weight():
    reverse_24 = (-1,) * 24
    assert normalized_state(reverse_24) == normalized_state(EMPTY)
    assert net_holonomy_residue(reverse_24) == 0
    assert branch_weight(reverse_24) == F(4, 9) ** 24
    assert branch_weight(reverse_24) != branch_weight(EMPTY)


def test_three_component_state_updates_linearly():
    for length in range(5):
        for word in product((1, -1), repeat=length):
            q = subnormalized_state(word)
            assert state_update(T_PLUS, q) == subnormalized_state(word + (1,))
            assert state_update(T_MINUS, q) == subnormalized_state(word + (-1,))


def test_exact_hankel_rank_is_three():
    assert hankel_rank(1) == 2
    assert hankel_rank(2) == 3
    assert hankel_rank(3) == 3
    assert rank_three_minor() == F(245, 157464)


def test_subnormalized_branch_vector_decodes_history():
    checked = 0
    for length in range(11):
        for word in product((1, -1), repeat=length):
            assert decode_word_from_vector(branch_vector(word)) == word
            checked += 1
    assert checked == 2047


def test_branch_local_effects_cannot_read_subnormalized_scale():
    effect = ((F(1, 2), F(0)), (F(0), F(1)))
    tau = subnormalized_state((1, -1, 1))
    first, second = scale_invariant_probability(effect, tau, F(7, 13))
    assert first == second


def test_archive_geometry_probe_can_read_residue_not_normalized_state():
    assert normalized_state(EMPTY) == normalized_state(REVERSE)
    assert geometry_probe_gap() == (2.0 - 3.0 ** 0.5) / 4.0
    assert geometry_probe_gap() > 0.0


def test_repeated_reverse_action_is_exact():
    assert matvec(M_MINUS, INITIAL) == (F(0), F(2, 3))
    assert matvec(M_PLUS, INITIAL) == (F(-1, 3), F(2, 3))
