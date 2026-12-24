import numpy as np

from event_commutant_handoff import (
    TOL,
    active_projector,
    algebra_dimension,
    commutant_dimension,
    commutator_graph_components,
    common_fixed_projector,
    global_writer,
    loss_span_projector,
    primitive_event_tuple,
    record_projector,
    result_packet,
    swap_record_blocks,
)


def test_one_record_tuple_selects_scalar_record_plus_active_m2_without_named_block():
    events = primitive_event_tuple(1)
    assert algebra_dimension(events) == 5
    assert commutant_dimension(events) == 5
    assert commutator_graph_components(events) == [(0, 1)]
    assert abs(np.trace(common_fixed_projector(events)).real - 2.0) < TOL
    record = loss_span_projector(events, (0, 1))
    active = common_fixed_projector(events)
    assert np.linalg.norm(record @ active) < TOL
    assert np.linalg.norm(record + active - np.eye(4)) < TOL


def test_full_rank_writer_collapses_the_same_relative_commutant():
    events = primitive_event_tuple(1)
    writer = global_writer(1, 0)
    assert np.linalg.matrix_rank(writer[:2, 2:], TOL) == 2
    assert algebra_dimension((*events, writer)) == 16
    assert commutant_dimension((*events, writer)) == 1


def test_two_record_tuple_gives_two_intrinsic_components_and_active_plane():
    events = primitive_event_tuple(2)
    assert algebra_dimension(events) == 9
    assert commutant_dimension(events) == 6
    assert commutator_graph_components(events) == [(0, 1), (2, 3)]
    assert abs(np.trace(common_fixed_projector(events)).real - 2.0) < TOL
    r0 = loss_span_projector(events, (0, 1))
    r1 = loss_span_projector(events, (2, 3))
    active = common_fixed_projector(events)
    assert np.linalg.norm(r0 @ r1) < TOL
    assert np.linalg.norm(r0 @ active) < TOL
    assert np.linalg.norm(r1 @ active) < TOL
    assert np.linalg.norm(r0 + r1 + active - np.eye(6)) < TOL


def test_fresh_second_writer_preserves_first_record_exactly():
    writer = global_writer(2, 1)
    q0 = record_projector(2, 0)
    assert np.linalg.norm(writer.conj().T @ writer - np.eye(6)) < TOL
    assert np.linalg.norm(writer @ q0 - q0 @ writer) < TOL


def test_unlabeled_two_record_fixture_has_record_swap_symmetry():
    events = primitive_event_tuple(2)
    swap = swap_record_blocks(2, 0, 1)
    transformed = [swap @ event @ swap.conj().T for event in events]
    assert np.linalg.norm(transformed[0] - events[2]) < TOL
    assert np.linalg.norm(transformed[1] - events[3]) < TOL
    assert np.linalg.norm(transformed[2] - events[0]) < TOL
    assert np.linalg.norm(transformed[3] - events[1]) < TOL
    assert (
        np.linalg.norm(
            swap @ active_projector(2) @ swap.conj().T
            - active_projector(2)
        )
        < TOL
    )
    assert (
        np.linalg.norm(
            swap @ record_projector(2, 0) @ swap.conj().T
            - record_projector(2, 1)
        )
        < TOL
    )


def test_frozen_packet_exact_dimensions():
    packet = result_packet()
    assert packet["one_record_event_algebra_dimension"] == 5
    assert packet["one_record_commutant_dimension"] == 5
    assert packet["writer_augmented_algebra_dimension"] == 16
    assert packet["writer_augmented_commutant_dimension"] == 1
    assert packet["two_record_event_algebra_dimension"] == 9
    assert packet["two_record_commutant_dimension"] == 6
    assert packet["minimum_dimension_two_persistent_records_plus_active"] == 6
    assert packet["symmetric_fresh_record_orbit_size"] == 2
