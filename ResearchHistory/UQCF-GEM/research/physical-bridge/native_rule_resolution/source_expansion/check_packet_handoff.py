#!/usr/bin/env python3
"""Test the original v16.54 packet caller's event-bound one-use handoff.

This is a new focused witness of an existing original function. It does not
derive the supplied packet operands, invocation, physical preparation, or
quantum carrier/record association. It does not replay the historical campaign.
"""
from __future__ import annotations
import ast
import itertools
import json
from pathlib import Path
import sys

from check_live_rules import ROOT, CACHE, load_module, verify_sources


def load_packet():
    folder = CACHE / 'demos' / 'v16.54-parent-support-connectivity'
    model = load_module('original_packet_model', folder / 'model.py')
    old = sys.modules.get('model')
    sys.modules['model'] = model
    try:
        mechanisms = load_module('original_packet_mechanisms', folder / 'mechanisms.py')
    finally:
        if old is None:
            del sys.modules['model']
        else:
            sys.modules['model'] = old
    universe = load_module('original_packet_case_schema', folder / 'universe.py')
    verifier = load_module('original_packet_independent_verifier', folder / 'verifier.py')
    return model, mechanisms, universe, verifier


def direct_call_inventory():
    folder = CACHE / 'demos' / 'v16.54-parent-support-connectivity'
    calls = []
    files = sorted(folder.rglob('*.py'))
    for file in files:
        tree = ast.parse(file.read_text())
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == 'packet':
                calls.append({'file': str(file.relative_to(folder)), 'line': node.lineno,
                              'call': ast.unparse(node)})
    assert len(files) == 15
    assert len(calls) == 4
    return {'files_scanned': len(files), 'calls': calls,
            'scope': 'Every Python file in pinned v16.54 subtree; syntactic direct .packet calls only, not a general alias/reflection or archive-wide proof.'}


def changed_incidence(before, after):
    edits = [(i, x, x in b) for i, (a, b) in enumerate(zip(before, after)) for x in a ^ b]
    assert len(edits) == 1
    return edits[0]


def main():
    source_count = verify_sources()
    model, mechanisms, universe, verifier = load_packet()
    full, receiver, y = frozenset({0, 1, 2}), frozenset({2}), 2
    arms = []
    original_paths = []
    for x in (0, 1):
        rows = model.state([full - {x}, receiver, {0}, {1}])
        case = universe.case('M1', 'packet', 3, [2, 1, 1, 1], 3, rows, [x, y])
        output = mechanisms.produce(case)
        assert verifier.verify_record(case, output) == []
        path = [model.state(v) for v in output['path']]
        assert len(path) == 3
        assert output['facts']['source_rows'] == [0, 1]
        assert model.cover(rows) == (0, 1, 2)
        assert {x, y} <= set(model.cover(rows))
        assert output['tau'] == [3, 3, 2]
        assert changed_incidence(path[0], path[1]) == (0, x, True)
        assert changed_incidence(path[1], path[2]) == (1, x, True)
        assert all(len(row) >= floor for state in path for row, floor in zip(state, [2, 1, 1, 1]))
        assert rows[1] == receiver
        original_paths.append(path)
        arms.append({'incoming_label': x, 'original_case': case,
                     'path': output['path'], 'tau': output['tau'],
                     'primitive_edits': [list(changed_incidence(a, b)) for a, b in zip(path, path[1:])],
                     'original_independent_verifier_errors': []})

    left, right = original_paths
    assert left[1] == right[1]
    assert left[2] != right[2]
    assert left[2][1] == frozenset({0, 2})
    assert right[2][1] == frozenset({1, 2})
    common = left[1]

    # Preserve the actual nontrivial source event in this adverse control.
    # The original primitive toggle performs T+x but does not itself invoke
    # a packet or issue S+x. Event occurrence alone therefore does not identify
    # the continuation context as the still-active packet call.
    atomic_events = []
    for x, path in enumerate(original_paths):
        route = model.Path(path[0])
        route.toggle(0, x, True)
        assert route.last == common
        assert len(route.vertices) == 2
        assert route.last[1] == receiver
        atomic_events.append({'incoming_label': x, 'source_gain_occurred': True,
                              'receiver_after_original_primitive': sorted(route.last[1]),
                              'packet_automatically_invoked': False})

    # With a common newly supplied operand, the same current table has the
    # same future. This locates the contrast in the active original packet
    # frame rather than in a recovered distinction in that common table.
    restarted = []
    for ignored_arm in (0, 1):
        route = model.Path(common)
        route.packet(0, y)
        restarted.append(route.vertices)
    assert restarted[0] == restarted[1]

    # The underlying packet is insensitive to row presentation at its endpoint,
    # but its first emitted primitive follows enumerate(base). Presenting the
    # receiver first destroys the claimed source-then-receiver ordering.
    reversed_firsts = []
    for x in (0, 1):
        reordered = model.state([receiver, full - {x}, {0}, {1}])
        route = model.Path(reordered)
        route.packet(x, y)
        first = changed_incidence(route.vertices[0], route.vertices[1])
        assert first == (0, x, True)
        assert route.vertices[-1] == model.state([receiver | {x}, full, {0}, {1}])
        reversed_firsts.append({'incoming_label': x, 'first_edit_hits_receiver': True,
                                'first_edit': list(first)})

    # An already completed packet is fixed by another invocation, as follows
    # directly from membership guarding in the original toggle implementation.
    repeated = []
    for x, path in enumerate(original_paths):
        route = model.Path(path[-1])
        route.packet(x, y)
        assert route.vertices == [path[-1]]
        repeated.append(True)

    permutation_checks = 0
    for x, reference_path in enumerate(original_paths):
        original_rows = reference_path[0]
        floors = [2, 1, 1, 1]
        for permutation in itertools.permutations(range(4)):
            rows = [original_rows[i] for i in permutation]
            permuted_floors = [floors[i] for i in permutation]
            case = universe.case('M1', 'packet', 3, permuted_floors, 3, rows, [x, y])
            output = mechanisms.produce(case)
            assert verifier.verify_record(case, output) == []
            restored = [None] * 4
            for presented, original in enumerate(permutation):
                restored[original] = frozenset(output['path'][-1][presented])
            assert tuple(restored) == reference_path[-1]
            permutation_checks += 1

    result = {
        'status': 'PASS', 'verified_exact_source_files': source_count,
        'direct_packet_call_inventory': direct_call_inventory(),
        'authority_head': '0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8',
        'arms': arms, 'identical_intermediate_table': model.plain(common),
        'next_receiver_rows': [sorted(left[2][1]), sorted(right[2][1])],
        'same_initial_receiver_row': sorted(receiver),
        'same_actual_source_gain_without_packet_continuation': atomic_events,
        'actual_original_call_supplies_both_gains': True,
        'original_path_last_adopts_each_successor': True,
        'source_rows_selected_from_common_y_memberships': [0, 1],
        'continuing_call_retains_incoming_label': True,
        'actual_frame_also_retains_y_base_and_loop_position': True,
        'one_bit_is_behavioral_sufficiency_not_storage_measurement': True,
        'full_original_event_reconstruction_needed_for_remaining_step': False,
        'minimal_distinction_for_this_two_arm_continuation_bits': 1,
        'restarting_with_common_operand_erases_continuation_contrast': True,
        'row_order_controls_first_emitted_primitive': reversed_firsts,
        'repeated_completed_packet_no_change': repeated,
        'original_verifier_accepts_both_arms_under_all_24_row_orders': True,
        'row_permutation_endpoint_checks': permutation_checks,
        'endpoint_row_effect_is_order_invariant_but_first_write_order_is_not': True,
        'remaining_supplied_inputs': ['ordered row presentation', 'packet pair x,y from case identity', 'packet invocation', 'preparation/interface', 'physical/quantum binding'],
        'scope': 'Existing conditional software handoff; the whole active program state includes x and the remaining loop. No physical initiation law or qutrit all-quiet compatibility-restoration claim.',
    }
    (ROOT / 'packet_handoff_results.json').write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
