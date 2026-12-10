#!/usr/bin/env python3
"""Focused probes of exact inherited source, not a new physical rule.

Run: python check_live_rules.py
No source module's main() or historical full audit is executed. The small
original core-readout produce() is run to expose its exact transition relation;
one original reactive graph and one pipeline graph expose state adoption.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parent
CACHE = ROOT / 'source_cache' / 'ResearchHistory' / 'UQCF-GEM'
BRIDGE = CACHE / 'research' / 'physical-bridge'


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def verify_sources():
    inventory = json.loads((ROOT / 'inventory.json').read_text())
    for item in inventory['files']:
        data = (ROOT / item['local']).read_bytes()
        git_blob = hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
        assert git_blob == item['git_blob'], item['path']
        assert hashlib.sha256(data).hexdigest() == item['sha256'], item['path']
    return len(inventory['files'])


def core_guard_probe():
    # The original pins import is satisfied by its exact original module.
    prior = sys.modules.get('pins')
    sys.modules['pins'] = load_module('pins', BRIDGE / 'core_readout' / 'pins.py')
    try:
        original = load_module('original_core_readout', BRIDGE / 'core_readout' / 'producer.py')
    finally:
        if prior is None:
            del sys.modules['pins']
        else:
            sys.modules['pins'] = prior
    data = original.produce()
    states = {row['id'] for row in data['states']}
    edges = {tuple(edge) for edge in data['outcomes']}
    left, right, command = '00000', '11000', '+e4'
    assert left[2:] == right[2:] == '000'
    assert original.tau(original.supports(left)) == 4
    assert original.tau(original.supports(right)) == 3
    left_outputs = sorted(t for s, c, t in edges if (s, c) == (left, command))
    right_outputs = sorted(t for s, c, t in edges if (s, c) == (right, command))
    assert left_outputs == ['00000', '00001']
    assert right_outputs == ['11000']
    assert original.tau(original.supports('11001')) == 2
    assert all((s, c, s) in edges for s in states for c in original.COMMANDS)
    # The changed destination is visible in the declared core quotient, but
    # its permission depends on the hidden bits read by the supplied guard.
    return {
        'same_initial_visible_core': left[2:],
        'preparations': [left, right],
        'command': command,
        'outcomes': [left_outputs, right_outputs],
        'visible_outcomes': [sorted({s[2:] for s in left_outputs}), sorted({s[2:] for s in right_outputs})],
        'hidden_taus': [4, 3],
        'rejected_target_tau': 2,
        'enumerated_states': len(states),
        'enumerated_edges': len(edges),
        'every_declared_state_command_has_noop': True,
        'source_claims': data['claims'],
        'interpretation': 'Supplied full-state guard permits a distinguishing commit; it does not force a commit or acquire the hidden guard input.',
    }


def handoff_probe(subdir: str):
    original = load_module('original_' + subdir, BRIDGE / subdir / 'producer.py')
    b, c, z, slack = 0, 0, 0, 1
    state = original.source(b, c, z)
    floors = [entry.bit_count() for entry in state]
    floors[5] -= slack
    command = (5, 5, 1)
    outcomes = original.outcomes(state, command, floors)
    changed = list(state)
    changed[5] |= 32
    changed = tuple(changed)
    assert outcomes == [state, changed]
    assert original.source(b, c, z) == state
    graph = original.graph(b, c, z, slack)
    nodes = graph['nodes']
    edges = {(a, tuple(cmd), t) for a, cmd, t in graph['edges']}
    node_ids = {tuple(row['state']): i for i, row in enumerate(nodes)}
    assert state in node_ids and changed in node_ids
    assert (node_ids[state], command, node_ids[changed]) in edges
    assert all((i, tuple(cmd), i) in edges for i, row in enumerate(nodes) for cmd in row['policy'])
    assert any(row['target'] for row in nodes)
    # This checks that an actual original BFS caller stores changed successors,
    # rather than merely printing a menu. All admissible branches are explored;
    # no one physical branch is selected by that caller.
    return {
        'fixture': {'b': b, 'c': c, 'z': z, 'slack': slack},
        'initial_state': list(state),
        'command': list(command),
        'outcomes': [list(s) for s in outcomes],
        'changed_successor_adopted_into_original_graph': True,
        'states': len(nodes),
        'edges': len(edges),
        'targets': sum(row['target'] for row in nodes),
        'every_original_policy_edge_has_noop': True,
        'source_claims': original.CLAIMS,
        'interpretation': 'The original graph caller adopts candidate states into exploration, with supplied template/guard/floors and universally permitted NOOP; this is not a unique live physical trajectory.',
    }


def retained_record_probe():
    original = load_module('original_ontology_continuity', CACHE / 'v15' / 'v15.11' / 'ontology_continuity_audit.py')
    rho = np.array([[3 / 5, 1 / 5], [1 / 5, 2 / 5]], dtype=complex)
    ps = original.PZ
    before = rho.copy()
    dephased = original.pinch(rho, ps)
    np.testing.assert_allclose(dephased, np.diag([3 / 5, 2 / 5]), atol=1e-14, rtol=0)
    np.testing.assert_array_equal(rho, before)
    np.testing.assert_allclose(original.pinch(dephased, ps), dephased, atol=1e-14, rtol=0)
    try:
        original.select_record(rho, ps)
    except ValueError as error:
        omitted_error = str(error)
    else:
        raise AssertionError('Original select_record accepted omitted actual record')
    assert 'supplied explicitly' in omitted_error
    selected = [original.select_record(rho, ps, record=i) for i in (0, 1)]
    for i, state in enumerate(selected):
        np.testing.assert_allclose(state, ps[i], atol=1e-14, rtol=0)
    px = [(original.I2 + original.X) / 2, (original.I2 - original.X) / 2]
    different = original.pinch(rho, px)
    difference = original.trace_distance(dephased, different)
    assert difference > 0
    return {
        'state': rho.real.tolist(),
        'unresolved_output': dephased.real.tolist(),
        'input_unchanged': True,
        'idempotent_output': True,
        'omitted_record_error': omitted_error,
        'both_explicit_positive_weight_records_work': True,
        'record_weights': [float(np.trace(p @ rho).real) for p in ps],
        'changed_supplied_projectors_change_output_distance': difference,
        'interpretation': 'Original conditional expectation and selected-record primitive execute; algebra/projectors and positive-weight outcome are explicit inputs. No invocation, projector acquisition or outcome choice is inferred.',
    }


def main():
    source_count = verify_sources()
    result = {
        'status': 'PASS',
        'authority_head': '0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8',
        'verified_exact_source_files': source_count,
        'core_guard': core_guard_probe(),
        'reactive_handoff': handoff_probe('reactive_handoff'),
        'pipeline_handoff': handoff_probe('pipeline_handoff'),
        'retained_record': retained_record_probe(),
        'scope': 'Focused executable source-architecture probes; no original source edited, no new physical law, no archive-wide impossibility theorem, no full historical audit replay.',
    }
    (ROOT / 'results.json').write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
