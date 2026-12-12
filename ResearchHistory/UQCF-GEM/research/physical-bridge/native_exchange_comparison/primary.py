"""Replay unchanged archived normalization APIs over the frozen finite domain.

The adapter supplies API entry, preparation, receipt extraction and fresh calls.
It does not alter the original routines or treat its audit records as native data.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import itertools
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ARCHIVE = HERE / 'source' / 'ResearchHistory' / 'UQCF-GEM' / 'demos'
SOURCE_COMMIT = '0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8'
PACKED_PARENTS = [-1, 0, 0, 0, 0]
QUIET_PARENTS = [-1, 0, 0, 0, 1, 1]
OLD_TO_DFS = [0, 1, 4, 5, 2, 3]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def source_integrity():
    manifest = json.loads((HERE / 'SOURCE_MANIFEST.json').read_text())
    require(manifest['source_commit'] == SOURCE_COMMIT, 'source pin')
    for row in manifest['files']:
        data = (HERE / row['path']).read_bytes()
        blob = hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
        require(len(data) == row['bytes'], 'source byte length')
        require(hashlib.sha256(data).hexdigest() == row['sha256'], 'source sha256')
        require(blob == row['git_blob_sha1'], 'source git blob')


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    result = importlib.util.module_from_spec(spec)
    sys.modules[name] = result
    spec.loader.exec_module(result)
    return result


def original_modules():
    source_integrity()
    d43 = ARCHIVE / 'v16.43-star-fiber-classification'
    d53 = ARCHIVE / 'v16.53-four-child-boundary'
    d26 = ARCHIVE / 'v16.26-consistency-increment-law'
    sys.path[:0] = [str(d43), str(d53)]
    module('graph_producer', d43 / 'graph_producer.py')
    p43 = module('archived_v1643_producer', d43 / 'producer.py')
    module('feasibility', d53 / 'feasibility.py')
    p53 = module('archived_v1653_producer', d53 / 'producer.py')
    atomic = module('archived_v1626_engine', d26 / 'engine.py')
    verifier = module('archived_v1626_verify', d26 / 'verify.py')
    return p43, p53, atomic, verifier


def views(state, n):
    return [[v for v in range(n) if mask >> v & 1] for mask in state]


def masks(rows):
    return [sum(1 << v for v in row) for row in rows]


def edit(before, after):
    edits = [(j, v) for j, (a, b) in enumerate(zip(before, after))
             for v in range(max(a, b).bit_length()) if (a ^ b) >> v & 1]
    require(len(before) == len(after) and len(edits) == 1, 'not one original primitive')
    j, v = edits[0]
    return {'index': j, 'vertex': v, 'operation': 'add' if after[j] >> v & 1 else 'remove'}


def receipt(atomic, verifier, parents, before, index, leaf):
    result = atomic.atomic(parents, views(before, len(parents)), index, leaf)
    delta, trigger = verifier.verify_atomic(result)
    require((delta, trigger) == (result['delta_h'], result['trigger']), 'original verifier disagreement')
    return result


def packed_record(start, normalize, atomic, verifier):
    path = normalize(start)
    records = []
    for step in range(1, len(path)):
        move = edit(path[step - 1], path[step])
        if move['operation'] != 'remove':
            continue
        rec = receipt(atomic, verifier, PACKED_PARENTS, path[step - 1], move['index'], move['vertex'])
        require(masks(rec['after']) == path[step], 'receipt is not the original adopted state')
        if rec['delta_h'] == 1:
            records.append({
                'step': step, 'receipt': rec,
                'next_write': edit(path[step], path[step + 1]) if step + 1 < len(path) else None,
                'restart_path': normalize(path[step]),
            })
    return {'path': path, 'receipts': records}


def labels(state, permutation):
    result = [None] * len(state)
    for old, new in enumerate(permutation):
        result[new] = state[old]
    return result


def vertices(state, mapping):
    return [sum(1 << mapping[v] for v in range(len(mapping)) if z >> v & 1) for z in state]


def produce():
    p43, p53, atomic, verifier = original_modules()
    tree4 = ((), (), (), ())
    nodes4 = p53.layout(tree4)

    def call43(state):
        attained = atomic.tau_at(PACKED_PARENTS, views(state, 5), 0)
        return p43.normalize(state, 4, 4, attained)

    def call53(state):
        attained = p53.coordinate(state, nodes4[0])
        return p53.normalize(state, tree4, 4, [attained])

    packed = []
    for start in sorted(itertools.permutations([3, 5, 9, 17])):
        a = packed_record(list(start), call43, atomic, verifier)
        b = packed_record(list(start), call53, atomic, verifier)
        require(a['path'][-1] == b['path'][-1], 'different internally generated target')
        packed.append({'start': list(start), 'target': a['path'][-1], 'v1643': a, 'v1653': b})

    quiet = []
    tree6 = (((), ()), (), ())
    nodes6 = p53.layout(tree6)
    internal6 = [v for v, children in enumerate(nodes6) if children]
    inverse = [OLD_TO_DFS.index(v) for v in range(6)]
    for permutation in itertools.permutations(range(3)):
        start = labels([5, 23, 43], permutation)
        active = labels([1, 23, 47], permutation)
        adopted = labels([1, 23, 43], permutation)
        transported = vertices(start, OLD_TO_DFS)
        attained = [p53.coordinate(transported, nodes6[v]) for v in internal6]
        native_path = p53.normalize(transported, tree6, 3, attained, order=list(permutation))
        path = [vertices(state, inverse) for state in native_path]
        source, active_source, receiver = permutation[0], permutation[2], permutation[1]
        rec = receipt(atomic, verifier, QUIET_PARENTS, start, source, 2)
        active_rec = receipt(atomic, verifier, QUIET_PARENTS, active, active_source, 2)
        require(path[0] == start and path[1] == adopted, 'fixed quiet loss was not the first original write')
        require(masks(rec['after']) == adopted and masks(active_rec['after']) == adopted, 'fixed shared adoption')
        first_change = next((i for i in range(2, len(path)) if path[i][receiver] != path[1][receiver]), None)
        quiet.append({
            'permutation': list(permutation), 'parents': QUIET_PARENTS,
            'start': start, 'path': path, 'source': source,
            'active_source': active_source, 'receiver': receiver, 'loss_step': 1,
            'receiver_first_change': first_change,
            'quiet_receiver_unchanged': first_change is None,
            'receipt': rec, 'active_receipt': active_rec,
        })
    return {
        'schema': 'native-exchange-comparison/v1', 'source_commit': SOURCE_COMMIT,
        'scope': {'packed_leaves': 4, 'packed_views': 4,
                  'public_producer_executed': False, 'physical_identification': False},
        'packed_cases': packed, 'quiet_cases': quiet,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output-dir', required=True, type=Path)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    packet = produce()
    (args.output_dir / 'PACKET.json').write_text(json.dumps(packet, sort_keys=True, indent=2) + '\n')
    print(json.dumps({'status': 'PASS', 'packed_cases': len(packet['packed_cases']),
                      'quiet_presentations': len(packet['quiet_cases']),
                      'public_producer_executed': False, 'native_bridge_status': 'NOT_DERIVED'}, sort_keys=True))


if __name__ == '__main__':
    main()
