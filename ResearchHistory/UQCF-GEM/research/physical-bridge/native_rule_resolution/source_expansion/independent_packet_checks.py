#!/usr/bin/env python3
"""Independent focused review checks, without editing the archived modules.

This diagnostic observes the original active Python frame, verifies that a
restart from the common table plus the arm bit reproduces the remaining path,
and verifies the primitive-event prefix separately. It does not install or
derive a physical event-to-packet binding.
"""
from __future__ import annotations

import json
import sys

from check_packet_handoff import load_packet
from check_live_rules import ROOT, verify_sources


def main():
    source_count = verify_sources()
    model, mechanisms, universe, verifier = load_packet()
    full = frozenset({0, 1, 2})
    receiver = frozenset({2})
    common = model.state([full, receiver, {0}, {1}])
    witnesses = []

    for x in (0, 1):
        initial = model.state([full - {x}, receiver, {0}, {1}])
        case = universe.case('M1', 'packet', 3, [2, 1, 1, 1], 3,
                             initial, [x, 2])
        captures = []

        def trace(frame, event, arg):
            if (frame.f_code is model.Path.packet.__code__
                    and event == 'line' and 'base' in frame.f_locals):
                local = frame.f_locals
                route = local['self']
                if route.last == common and len(route.vertices) == 2 and not captures:
                    captures.append({
                        'incoming_label': local['x'],
                        'source_role_label': local['y'],
                        'current_table': model.plain(route.last),
                        'original_base': model.plain(local['base']),
                        'source_index_already_visited': local['i'],
                        'archived_history_vertices': len(route.vertices),
                    })
            return trace

        prior_trace = sys.gettrace()
        try:
            sys.settrace(trace)
            output = mechanisms.produce(case)
        finally:
            sys.settrace(prior_trace)

        path = [model.state(v) for v in output['path']]
        assert len(captures) == 1
        assert captures[0]['incoming_label'] == x
        assert captures[0]['source_role_label'] == 2
        assert captures[0]['source_index_already_visited'] == 0
        assert model.state(captures[0]['current_table']) == common
        assert model.state(captures[0]['original_base']) == initial
        assert verifier.verify_record(case, output) == []

        # The unchanged constructor recreates this particular suffix from
        # common state and x; no original pre-event table is supplied here.
        restarted = model.Path(common)
        restarted.packet(x, 2)
        assert restarted.vertices == path[1:]

        # This original atomic gain is legal under the same floor/band
        # requirements, although it is not a completed packet certificate.
        atomic = model.Path(initial)
        atomic.toggle(0, x, True)
        assert atomic.vertices == path[:2]
        assert atomic.last[1] == receiver
        errors, values = verifier._primitive(atomic.vertices,
                                             case['identity'][1], 2, 3)
        assert errors == [] and values == [3, 3]

        witnesses.append({
            'active_frame': captures[0],
            'same_bit_restart_exact_suffix': True,
            'receiver_after_continuation': sorted(path[-1][1]),
            'primitive_only_prefix_legal': True,
            'primitive_only_tau': values,
            'receiver_after_primitive_only': sorted(atomic.last[1]),
        })

    assert witnesses[0]['active_frame']['current_table'] == witnesses[1]['active_frame']['current_table']
    assert witnesses[0]['active_frame']['original_base'] != witnesses[1]['active_frame']['original_base']
    assert witnesses[0]['receiver_after_continuation'] != witnesses[1]['receiver_after_continuation']

    result = {
        'status': 'PASS',
        'source_identities_reverified': source_count,
        'witnesses': witnesses,
        'conditional_two_arm_memory_state_lower_bound': 2,
        'conditional_two_arm_worst_case_binary_capacity_bits': 1,
        'bit_bound_context': 'Exact continuation, fixed common table, y=2, fixed remaining operation and row context. This is not Shannon entropy without a prior, actual Python allocation, arbitrary packet memory, or a physical record-origin result.',
        'source_modules_modified': False,
    }
    (ROOT / 'independent_packet_checks.json').write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
