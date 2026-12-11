"""Independent exact checker for the two-arm scope frozen at af020b6.

Uses only the Python standard library. It never imports the original producer,
its verifier, or the primary harness. Every expected receipt is reconstructed
from the two published fixed inputs by exhaustive subset masks of three views.
"""
from __future__ import annotations
import argparse
from copy import deepcopy
import hashlib
import json
from pathlib import Path

SCOPE_COMMIT = 'af020b6d128c489ef7b7e8a26a94932e62dafad1'
PARENTS = (-1, 0, 1, 1)
INPUTS = {
    'active': ((0, 1, 2, 3), (0, 1, 2), (0, 1, 3)),
    'quiet': ((0, 1, 3), (0, 1, 2), (0, 1, 3)),
}
SOURCE_INDEX, DEPARTING_LEAF = 0, 3


def need(value, message):
    if not value:
        raise ValueError(message)


def read_json(raw):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            need(key not in result, 'duplicate JSON key')
            result[key] = value
        return result
    return json.loads(raw, object_pairs_hook=unique)


def exact(actual, expected, path='root'):
    """Strict types prevent bool/int and missing/extra-field substitutions."""
    need(type(actual) is type(expected), 'type differs at ' + path)
    if isinstance(expected, dict):
        need(set(actual) == set(expected), 'field membership differs at ' + path)
        for key in expected:
            exact(actual[key], expected[key], path + '.' + key)
    elif isinstance(expected, list):
        need(len(actual) == len(expected), 'length differs at ' + path)
        for index, (left, right) in enumerate(zip(actual, expected)):
            exact(left, right, path + '[' + str(index) + ']')
    else:
        need(actual == expected, 'value differs at ' + path)


def selected(mask, count):
    return [index for index in range(count) if mask & (1 << index)]


def cover_data(views, parent):
    universe = set().union(*(set(view) for view in views))
    children = {node for node in universe if node != 0 and PARENTS[node] == parent}
    if not children:
        return {'children': [], 'minimum': 0, 'min_masks': [0]}
    covering = []
    for mask in range(1, 1 << len(views)):
        covered = set().union(*(set(views[index]) for index in selected(mask, len(views))))
        if children <= covered:
            covering.append(mask)
    need(bool(covering), 'children have no cover')
    minimum = min(mask.bit_count() for mask in covering)
    return {'children': sorted(children), 'minimum': minimum,
            'min_masks': [mask for mask in covering if mask.bit_count() == minimum]}


def global_cover(views):
    universe = set().union(*(set(view) for view in views))
    return max([1] + [cover_data(views, parent)['minimum'] for parent in sorted(universe)])


def validate_input(before, after):
    for family in (before, after):
        for view in family:
            need(bool(view) and 0 in view and len(view) == len(set(view)), 'invalid view')
            need(all(type(node) is int and 0 <= node < len(PARENTS) for node in view), 'invalid node')
            need(all(node == 0 or PARENTS[node] in view for node in view), 'view not ancestor-closed')
    need(DEPARTING_LEAF in before[SOURCE_INDEX] and DEPARTING_LEAF != 0, 'absent source leaf')
    need(not any(PARENTS[node] == DEPARTING_LEAF for node in before[SOURCE_INDEX]), 'not a leaf')
    need(set().union(*map(set, before)) == set().union(*map(set, after)), 'union changed')
    for index in range(len(before)):
        if index != SOURCE_INDEX:
            need(before[index] == after[index], 'receiver changed in reference reconstruction')


def expected_arm(before):
    after = tuple(tuple(node for node in view if not (index == SOURCE_INDEX and node == DEPARTING_LEAF))
                  for index, view in enumerate(before))
    validate_input(before, after)
    parent = PARENTS[DEPARTING_LEAF]
    old, new = cover_data(before, parent), cover_data(after, parent)
    surviving = []
    for mask in old['min_masks']:
        coverage = set().union(*(set(after[index]) for index in selected(mask, len(after))))
        if set(old['children']) <= coverage:
            surviving.append(mask)
    trigger = bool(old['min_masks']) and not surviving
    before_lists, after_lists = list(map(list, before)), list(map(list, after))
    hb, ha = global_cover(before), global_cover(after)
    atomic = {'version': '16.26', 'genesis': 'v16.26-common-genesis',
              'parents': list(PARENTS), 'before': before_lists, 'after': after_lists,
              'index': SOURCE_INDEX, 'leaf': DEPARTING_LEAF, 'parent': parent,
              'tau_before': old['minimum'], 'tau_after': new['minimum'],
              'h_before': hb, 'h_after': ha, 'delta_h': ha-hb, 'trigger': trigger}
    factor = {'version': '16.26', 'genesis': 'v16.26-common-genesis',
              'parents': list(PARENTS), 'before': deepcopy(before_lists), 'after': deepcopy(after_lists),
              'h_before': hb, 'h_after': ha, 'steps': [deepcopy(atomic)]}
    derivation = {'parent_children': old['children'],
                  'old_minimum_covers': [selected(mask, len(before)) for mask in old['min_masks']],
                  'surviving_old_minimum_covers': [selected(mask, len(before)) for mask in surviving],
                  'new_minimum_covers': [selected(mask, len(before)) for mask in new['min_masks']],
                  'parent': parent, 'tau': [old['minimum'], new['minimum']],
                  'h': [hb, ha], 'trigger': trigger,
                  'receiving_views': after_lists[1:], 'receiver_changes': 0,
                  'factor_steps': 1}
    return {'atomic': atomic, 'factor': factor}, derivation


def reconstruct():
    arms, derivations = {}, {}
    for name, before in INPUTS.items():
        arms[name], derivations[name] = expected_arm(before)
    need(INPUTS['active'][1:] == INPUTS['quiet'][1:], 'receivers differ before event')
    need(derivations['active']['trigger'] is True and derivations['quiet']['trigger'] is False,
         'declared parent contrast failed')
    return arms, derivations


def validate_document(document, expected):
    need(isinstance(document, dict) and 'arms' in document, 'missing arms')
    exact(document['arms'], expected, 'arms')


def rejection_controls(document, expected):
    trials = []
    bad = deepcopy(document); bad['arms']['active']['atomic']['parent'] = 0
    trials.append(('wrong_parent', bad))
    bad = deepcopy(document); bad['arms']['active']['atomic']['trigger'] = False
    trials.append(('wrong_trigger', bad))
    bad = deepcopy(document); bad['arms']['active']['atomic']['after'][1] = [0, 1]
    trials.append(('altered_receiving_view', bad))
    bad = deepcopy(document); del bad['arms']['quiet']
    trials.append(('missing_arm', bad))
    bad = deepcopy(document); bad['arms']['active'] = deepcopy(bad['arms']['quiet'])
    trials.append(('substituted_arm', bad))
    bad = deepcopy(document); bad['arms']['unexpected'] = deepcopy(bad['arms']['quiet'])
    trials.append(('extra_arm', bad))
    bad = deepcopy(document); bad['arms']['active']['factor']['steps'] = []
    trials.append(('missing_factor_record', bad))
    bad = deepcopy(document); bad['arms']['active']['factor']['steps'][0] = deepcopy(bad['arms']['quiet']['atomic'])
    trials.append(('substituted_factor_record', bad))
    result = []
    for name, altered in trials:
        try:
            validate_document(altered, expected)
        except ValueError:
            result.append({'name': name, 'rejected': True})
        else:
            raise ValueError('adversarial control was accepted: ' + name)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--primary', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    raw = args.primary.read_bytes()
    document = read_json(raw)
    expected, derivations = reconstruct()
    validate_document(document, expected)
    rejecting = rejection_controls(document, expected)
    result = {'status': 'PASS', 'scope_commit': SCOPE_COMMIT,
              'primary_sha256': hashlib.sha256(raw).hexdigest(),
              'method': 'Independent standard-library enumeration of all subset masks of three views; no original imports',
              'universe': {'arm_names': list(INPUTS), 'arms_checked': 2,
                           'complete_atomic_receipts_checked': 2, 'complete_factor_receipts_checked': 2,
                           'permutation_campaign': False},
              'derivations': derivations, 'rejecting_controls': rejecting,
              'unchanged_receiver_invariant': 'Every legal atomic receipt changes only its nominated source view',
              'scope': 'Adverse parent-receipt diagnostic; not a replacement quiet family or native positive',
              'native_bridge_status': 'NOT_DERIVED',
              'review_status': 'Independent same-model checker; not external Gemini acceptance'}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n', encoding='utf-8')
    print('PASS: 2 complete atomic and 2 complete factor receipts; 8 rejecting controls; no native promotion.')


if __name__ == '__main__':
    main()
