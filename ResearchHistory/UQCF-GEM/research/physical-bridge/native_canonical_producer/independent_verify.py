#!/usr/bin/env python3
"""Independent finite-state semantics; imports no primary/native scientific code."""
import argparse
from functools import lru_cache
import hashlib
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE_COMMIT = '0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8'
SCOPE_COMMIT = '825cdafb406033d87854eaa812cab05424d459db'
SCOPE_SHA256 = 'ef6875872575574f584fc1300de4392b3ceb547f30a72f823a5632389a9dec1d'
MANIFEST_SHA256 = '3cedfaef55dd224802d95291e26677fcf839a6f5b87ce6220f67a741ef5d8bb1'
KNOWLEDGE = {'PRIOR_KNOWLEDGE_UPDATE.md': '5ba88dd51110d483001f56aaec869f0ae724d48bd6fc9d0a73d33f548cd6a777',
             'reports/COMMENT_7636290569.json': '4d15d82400db7e541529d3e2051bc4d8ee5683606985ad33731ebf820b4f46c4'}
STAR = (-1, 0, 0, 0)
SIX = (-1, 0, 0, 0, 1, 1)
DFS = (-1, 0, 1, 1, 0, 0)
OLD_TO_DFS = (0, 1, 4, 5, 2, 3)
PERMUTATIONS = tuple(itertools.permutations(range(3)))
INPUTS = ('ORIGINAL.json', 'PACKED.json', 'PRESENTATION.json', 'FIXED_CONTROLS.json', 'TRACE.json')


class VerificationError(ValueError):
    pass


def need(value, message):
    if not value:
        raise VerificationError(message)


def compact(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False)


def same(actual, expected, label):
    need(compact(actual) == compact(expected), label + ': exact value mismatch')


def keys(value, names, label):
    need(type(value) is dict and set(value) == set(names), label + ': exact schema')


def load_json(path):
    def pairs(items):
        value = {}
        for key, item in items:
            need(key not in value, 'duplicate JSON key: ' + key)
            value[key] = item
        return value
    def nonfinite(value):
        raise VerificationError('nonfinite JSON scalar: ' + value)
    try:
        return json.loads(path.read_text(), object_pairs_hook=pairs, parse_constant=nonfinite)
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise VerificationError('invalid JSON: ' + path.name) from exc


def provenance():
    raw = (ROOT / 'SOURCE_MANIFEST.json').read_bytes()
    need(hashlib.sha256(raw).hexdigest() == MANIFEST_SHA256, 'source manifest immutable identity')
    need(hashlib.sha256((ROOT / 'SCOPE.md').read_bytes()).hexdigest() == SCOPE_SHA256,
         'prospective scope immutable identity')
    for name, digest in KNOWLEDGE.items():
        need(hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest,
             'prospective knowledge identity: ' + name)
    doc = load_json(ROOT / 'SOURCE_MANIFEST.json')
    same(doc['source_commit'], SOURCE_COMMIT, 'manifest source commit')
    need(type(doc['files']) is list and len(doc['files']) == 121, 'complete frozen source inventory')
    seen = set()
    for row in doc['files']:
        original = row['original_path']
        prefix = 'ResearchHistory/UQCF-GEM/'
        need(type(original) is str and original.startswith(prefix), 'original source namespace')
        local = 'source/' + original[len(prefix):]
        same(row['file'], local, 'canonical source transport')
        need(not Path(local).is_absolute() and '..' not in Path(local).parts, 'safe source path')
        need(original not in seen, 'duplicate source identity')
        seen.add(original)
        same(row['source_commit'], SOURCE_COMMIT, 'per-file source commit')
        source = (ROOT / local).read_bytes()
        blob = hashlib.sha1(b'blob ' + str(len(source)).encode() + b'\0' + source).hexdigest()
        same(blob, row['git_blob'], 'original Git blob: ' + local)
        same(hashlib.sha256(source).hexdigest(), row['sha256'], 'original SHA-256: ' + local)
        same(len(source), row['bytes'], 'original byte length: ' + local)
    return len(seen)


def profile(parents, state):
    n, k = len(parents), len(state)
    need(type(state) is list and k > 0 and all(type(x) is int and 0 < x < (1 << n) for x in state),
         'native state integer domain')
    need(all(x & 1 for x in state), 'native root preservation')
    need(all(not (x >> v & 1) or (x >> parents[v] & 1) for x in state for v in range(1, n)),
         'native ancestor closure')
    total = 0
    for x in state:
        total |= x
    need(total == (1 << n) - 1, 'native complete union')
    out = []
    for v in range(n):
        children = sum(1 << w for w in range(1, n) if parents[w] == v)
        if not children:
            out.append(0)
            continue
        candidates = []
        for mask in range(1, 1 << k):
            covered = 0
            for j in range(k):
                if mask >> j & 1:
                    covered |= state[j]
            if covered & children == children:
                candidates.append(mask.bit_count())
        out.append(min(candidates))
    return out


def change(before, after):
    need(type(before) is list and type(after) is list and len(before) == len(after), 'incidence endpoint shape')
    moves = []
    for j, (a, b) in enumerate(zip(before, after)):
        need(type(a) is int and type(b) is int, 'incidence endpoint integer type')
        for v in range((a ^ b).bit_length()):
            if (a ^ b) >> v & 1:
                moves.append({'view': j, 'node': v, 'add': bool(b >> v & 1)})
    need(len(moves) == 1 and moves[0]['node'] != 0, 'single native incidence move')
    return moves[0]


def explicit(state, n):
    return [[v for v in range(n) if x >> v & 1] for x in state]


def receipt(parents, before, after):
    qb, qa = profile(parents, before), profile(parents, after)
    event = change(before, after)
    need(event['add'] is False, 'receipt is authentic deletion')
    index, leaf = event['view'], event['node']
    need(not any(parents[w] == leaf and before[index] >> w & 1 for w in range(1, len(parents))),
         'receipt deletes a local leaf')
    parent = parents[leaf]
    children = sum(1 << w for w in range(1, len(parents)) if parents[w] == parent)
    prior_covers = []
    for mask in range(1, 1 << len(before)):
        if mask.bit_count() != qb[parent]:
            continue
        old_union = new_union = 0
        for j in range(len(before)):
            if mask >> j & 1:
                old_union |= before[j]
                new_union |= after[j]
        if old_union & children == children:
            prior_covers.append(new_union & children != children)
    hb, ha = max([1] + qb), max([1] + qa)
    return {'version': '16.26', 'genesis': 'v16.26-common-genesis', 'parents': list(parents),
            'before': explicit(before, len(parents)), 'after': explicit(after, len(parents)),
            'index': index, 'leaf': leaf, 'parent': parent, 'tau_before': qb[parent], 'tau_after': qa[parent],
            'h_before': hb, 'h_after': ha, 'delta_h': ha - hb, 'trigger': bool(prior_covers) and all(prior_covers)}


def factor(parents, before, after):
    event = receipt(parents, before, after)
    return {'version': '16.26', 'genesis': 'v16.26-common-genesis', 'parents': list(parents),
            'before': event['before'], 'after': event['after'], 'h_before': event['h_before'],
            'h_after': event['h_after'], 'steps': [event]}


def permute_views(state, permutation):
    out = [None] * len(state)
    for old, new in enumerate(permutation):
        out[new] = state[old]
    return out


def vertex_transport(state, mapping):
    return [sum(1 << mapping[v] for v in range(len(mapping)) if x >> v & 1) for x in state]


def singleton_colors(state):
    out = []
    for v in range(1, 4):
        holders = [j for j, x in enumerate(state) if x >> v & 1]
        need(len(holders) == 1, 'packed singleton leaf')
        out.append(holders[0])
    need(len(set(out)) == 3, 'packed leaf bijection')
    return out


SWAPS = {(0, 1, 2): (), (0, 2, 1): ((1, 2),), (1, 0, 2): ((0, 1),),
         (1, 2, 0): ((0, 2), (1, 2)), (2, 0, 1): ((0, 1), (1, 2)), (2, 1, 0): ((0, 2),)}


def packed_path(start, target):
    colors, desired = singleton_colors(start), singleton_colors(target)
    relative = tuple(desired.index(label) for label in colors)
    state = list(start)
    path = [list(state)]
    for x, y in SWAPS[relative]:
        a, b = colors[x], colors[y]
        for label, pos, addition in ((a, y, True), (b, x, True), (a, x, False), (b, y, False)):
            bit = 1 << (pos + 1)
            need(bool(state[label] & bit) != addition, 'packed schedule nonidentity incidence')
            state[label] ^= bit
            path.append(list(state))
        colors[x], colors[y] = colors[y], colors[x]
    same(state, target, 'closed permutation endpoint')
    return path


def canonical(q):
    return [1 + sum(1 << (i + 1) for i in range(3) if (i if i < q else 0) == j) for j in range(3)]


def partition(allowed, edges):
    owners = {x: x for x in allowed}
    def representative(x):
        while owners[x] != x:
            x = owners[x]
        return x
    for a, b in edges:
        if a in owners and b in owners:
            a, b = representative(a), representative(b)
            if a != b:
                owners[max(a, b)] = min(a, b)
    groups = {}
    for x in sorted(owners):
        groups.setdefault(representative(x), []).append(x)
    return sorted(groups.values(), key=lambda row: row[0])


@lru_cache(None)
def universe():
    # Independent incidence-matrix enumeration, sorted into original view indices.
    states = []
    for bits in range(1 << 9):
        if not all(any(bits >> (3 * j + leaf) & 1 for j in range(3)) for leaf in range(3)):
            continue
        states.append(tuple(1 | (((bits >> (3 * j)) & 7) << 1) for j in range(3)))
    states = [list(x) for x in sorted(states)]
    profiles = [profile(STAR, x) for x in states]
    attained = sorted(set(map(tuple, profiles)))
    edges, moves = [], [0] * len(states)
    for i, a in enumerate(states):
        for j in range(i + 1, len(states)):
            b = states[j]
            if sum((x ^ y).bit_count() for x, y in zip(a, b)) == 1:
                edges.append((i, j))
                event = change(a, b)
                need(event['add'] is True, 'lexicographic forward edge orientation')
                moves[i] |= 1 << (event['view'] * 3 + event['node'] - 1)
    partitions = []
    for q in attained:
        exact = [i for i, z in enumerate(profiles) if tuple(z) == q]
        allowed = [i for i, z in enumerate(profiles) if sum(abs(a-b) for a, b in zip(z, q)) <= 1]
        partitions.append({'q': list(q), 'zero': partition(exact, edges), 'unit': partition(allowed, edges),
                           'allowed': allowed})
    return {'states': states, 'profiles': profiles, 'attained': [list(q) for q in attained],
            'profile_ids': [attained.index(tuple(q)) for q in profiles], 'edges': edges,
            'moves': moves, 'partitions': partitions}


def path_semantics(parents, path, start, target, q, bound, label):
    need(type(path) is list and bool(path), label + ': nonempty path')
    same(path[0], start, label + ': initial endpoint')
    same(path[-1], target, label + ': canonical endpoint')
    peaks = [0, 0, 0]
    for i, state in enumerate(path):
        observed = profile(parents, state)
        delta = [abs(a - b) for a, b in zip(observed, q)]
        cost = [sum(delta), max(delta, default=0), sum(bool(x) for x in delta)]
        need(cost[0] <= bound, label + ': profile deviation')
        peaks = [max(a, b) for a, b in zip(peaks, cost)]
        if i:
            change(path[i - 1], state)
    same(profile(parents, path[0]), q, label + ': exact initial profile')
    same(profile(parents, path[-1]), q, label + ': exact final profile')
    return peaks


def indexed_path(ids, model, start, end, q, bound, label):
    need(type(ids) is list and bool(ids) and all(type(i) is int and 0 <= i < len(model['states']) for i in ids),
         label + ': native indices')
    path = [model['states'][i] for i in ids]
    path_semantics(STAR, path, start, end, q, bound, label)
    return path


def verify_original(wrapper):
    keys(wrapper, {'schema_version', 'source_commit', 'scope_commit', 'domain', 'document', 'verification',
                   'ordinary_equal_traced'}, 'original wrapper')
    same(wrapper['schema_version'], 1, 'original wrapper schema')
    same(wrapper['source_commit'], SOURCE_COMMIT, 'original source provenance')
    same(wrapper['scope_commit'], SCOPE_COMMIT, 'original scope provenance')
    same(wrapper['domain'], [[3, 3]], 'original wrapper domain')
    same(wrapper['ordinary_equal_traced'], True, 'ordinary and traced complete output equality')
    doc = wrapper['document']
    keys(doc, {'schema', 'domain', 'entries'}, 'original producer document')
    same(doc['schema'], 1, 'original producer schema')
    same(doc['domain'], [[3, 3]], 'complete original producer domain')
    need(type(doc['entries']) is list and len(doc['entries']) == 1, 'complete original entry identities')
    entry = doc['entries'][0]
    keys(entry, {'m', 'k', 'graph', 'normalizations'}, 'original star entry')
    same([entry['m'], entry['k']], [3, 3], 'original star dimensions')
    graph = entry['graph']
    keys(graph, {'code', 'parents', 'k', 'states', 'forward_moves', 'profile_ids', 'attained_profiles', 'profiles'},
         'original graph')
    same([graph['code'], graph['parents'], graph['k']], ['(()()())', list(STAR), 3], 'original star identity')
    model = universe()
    same(graph['states'], model['states'], 'complete admitted state identities')
    same(graph['forward_moves'], model['moves'], 'complete primitive edges')
    same(graph['attained_profiles'], model['attained'], 'complete attained profiles')
    same(graph['profile_ids'], model['profile_ids'], 'state profile assignment')
    need(type(graph['profiles']) is list and len(graph['profiles']) == 3, 'complete graph profile coverage')
    pairs_count = 0
    for observed, expected in zip(graph['profiles'], model['partitions']):
        keys(observed, {'q', 'partition_profile', 'adjacent_active', 'zero_components', 'unit_components', 'pairs'},
             'graph profile record')
        q = expected['q']
        for actual, want, label in ((observed['q'], q, 'graph target profile'),
                                   (observed['partition_profile'], q[0] == 3, 'packed profile classification'),
                                   (observed['adjacent_active'], False, 'star adjacent-active classification'),
                                   (observed['zero_components'], expected['zero'], 'complete exact components'),
                                   (observed['unit_components'], expected['unit'], 'complete unit components')):
            same(actual, want, label)
        pairs = list(itertools.combinations(range(len(expected['zero'])), 2))
        need(type(observed['pairs']) is list and len(observed['pairs']) == len(pairs), 'complete component-pair identities')
        for row, (left, right) in zip(observed['pairs'], pairs):
            keys(row, {'components', 'endpoints', 'unit_path', 'unit_cut', 'unrestricted_path', 'primary_bounds', 'LEX', 'construction'},
                 'component-pair record')
            a, b = expected['zero'][left][0], expected['zero'][right][0]
            same(row['components'], [left, right], 'component-pair indices')
            same(row['endpoints'], [a, b], 'component representative endpoints')
            start, end = model['states'][a], model['states'][b]
            indexed_path(row['unit_path'], model, start, end, q, 1, 'original unit witness')
            same(row['unit_cut'], None, 'false unit cut')
            same(row['unrestricted_path'], None, 'unexpected unrestricted witness')
            same(row['primary_bounds'], {'B1': [1, 1], 'Binf': [1, 1], 'Bs': [1, 1]}, 'independent scalar barriers')
            same(row['LEX'], [1, 1, 1], 'independent lexicographic scalar objectives')
            actual = indexed_path(row['construction'], model, start, end, q, 1, 'packed graph construction')
            same(actual, packed_path(start, end), 'packed graph exact transpositions')
            pairs_count += 1
    records = entry['normalizations']
    need(type(records) is list and all(type(r) is dict for r in records), 'normalization record array')
    same([r.get('state') for r in records], list(range(len(model['states']))), 'complete normalization identities')
    paths = {}
    for record in records:
        keys(record, {'state', 'q', 'path'}, 'normalization record')
        index = record['state']
        start = model['states'][index]
        q = model['profiles'][index]
        same(record['q'], q[0], 'normalization target profile')
        path = indexed_path(record['path'], model, start, canonical(q[0]), q, int(q[0] == 3), 'canonical normalization')
        if q[0] == 3:
            same(path, packed_path(start, canonical(3)), 'packed exact original path')
        paths[index] = path
    totals = {'profiles': 3, 'states': len(model['states']), 'edges': len(model['edges']),
              'components': sum(len(x['zero']) for x in model['partitions']), 'target_states': len(model['states']),
              'pairs': pairs_count, 'nonunit_pairs': 0, 'partition_pairs': pairs_count, 'overlap_pairs': 0,
              'adjacent_active_pairs': 0, 'construction_paths': pairs_count, 'code': '(()()())', 'vertices': 4,
              'm': 3, 'k': 3, 'normalizations': len(model['states'])}
    expected_verification = {'status': 'VERIFIED', 'outcome': 'STAR_CLASSIFICATION_VALIDATED', 'per_graph': [totals],
        'classification_failures': [], 'construction_failures': [], 'nonunit_pairs': 0,
        'normalizations': len(model['states']), 'profiles': 3,
        'general_claim': 'All rooted stars with m,k>=2; one exact component except m=k=q',
        'universal_unit_barrier': 'UNRESOLVED', 'nested_interactions': 'UNRESOLVED'}
    same(wrapper['verification'], expected_verification, 'original verifier outcome and complete semantics')
    return model, paths, totals


def packed_ids(model):
    return [i for i, q in enumerate(model['profiles']) if q[0] == 3]


def verify_packed(doc, model, paths):
    keys(doc, {'schema_version', 'parents', 'k', 'cases'}, 'packed document')
    same([doc['schema_version'], doc['parents'], doc['k']], [1, list(STAR), 3], 'packed domain')
    rows = doc['cases']
    need(type(rows) is list and all(type(x) is dict for x in rows), 'packed case records')
    same([x.get('state_id') for x in rows], packed_ids(model), 'complete packed path identities')
    loss_count = strict = strict_following = 0
    strict_groups = {}
    for row in rows:
        keys(row, {'state_id', 'start', 'q', 'path', 'losses'}, 'packed case')
        state_id = row['state_id']
        path = paths[state_id]
        same(row['start'], model['states'][state_id], 'packed initial state')
        same(row['q'], 3, 'packed enclosing target')
        same(row['path'], path, 'packed exact original path')
        expected_steps = [i for i in range(1, len(path)) if not change(path[i-1], path[i])['add']]
        need(type(row['losses']) is list and all(type(x) is dict for x in row['losses']), 'packed loss records')
        same([x.get('step') for x in row['losses']], expected_steps, 'complete packed loss identities')
        for loss, step in zip(row['losses'], expected_steps):
            keys(loss, {'step', 'move', 'before', 'after', 'receipt', 'factor', 'next_move'}, 'packed loss')
            before, after = path[step-1], path[step]
            same(loss['before'], before, 'packed actual loss pre-state')
            same(loss['after'], after, 'packed actual loss post-state')
            same(loss['move'], change(before, after), 'packed actual loss incidence')
            actual = receipt(STAR, before, after)
            same(loss['receipt'], actual, 'complete authentic loss receipt')
            same(loss['factor'], factor(STAR, before, after), 'factor exact adoption and stop')
            successor = change(after, path[step+1]) if step+1 < len(path) else None
            same(loss['next_move'], successor, 'packed actual next consumer or stop')
            loss_count += 1
            is_strict = actual['tau_after'] > actual['tau_before']
            strict += is_strict
            strict_following += is_strict and successor is not None
            if is_strict:
                strict_groups.setdefault(tuple(after), []).append({'state_id':state_id,'step':step,
                    'receipt':actual,'next_move':successor})
    witness = [9, 3, 5]
    wi = model['states'].index(witness)
    wanted = [[9,3,5],[9,11,5],[11,11,5],[11,9,5],[3,9,5],[3,9,13],[3,13,13],[3,13,9],[3,5,9]]
    same(paths[wi], wanted, 'designated canonical witness')
    event = receipt(STAR, wanted[3], wanted[4])
    same([event['index'], event['leaf'], event['tau_before'], event['tau_after']], [0,3,2,3], 'designated strict loss')
    same(change(wanted[4], wanted[5]), {'view':2,'node':3,'add':True}, 'designated cross-view continuation')
    groups = [{'post_state':list(state),'events':events,
               'distinct_receipts':len({compact(e['receipt']) for e in events}),
               'distinct_next_moves':len({compact(e['next_move']) for e in events})}
              for state,events in sorted(strict_groups.items())]
    same([g['post_state'] for g in groups],[[3,5,9],[3,9,5]],'strict current-state group identities')
    continuing = next(g for g in groups if g['post_state']==[3,9,5])
    same([continuing['distinct_receipts'],continuing['distinct_next_moves']],[2,1],
         'unequal strict receipts share canonical continuation')
    same(sorted({e['receipt']['leaf'] for e in continuing['events']}), [2,3], 'reciprocal canonical lost-child identities')
    return {'cases': len(rows), 'moves': sum(len(paths[i])-1 for i in packed_ids(model)),
            'losses': loss_count, 'strict_losses': strict, 'strict_losses_with_next_move': strict_following,
            'factor_controls': loss_count, 'designated_state_id': wi,
            'strict_loss_groups':groups,
            'first_gain_is_not_v1639_target_r_to_r_plus_one': True}


def verify_presentation(doc, model, paths):
    keys(doc, {'schema_version', 'convention', 'comparisons'}, 'presentation document')
    same(doc['schema_version'], 1, 'presentation schema')
    same(doc['convention'],'output[pi(j)]=input[j]','presentation transported-label convention')
    rows = doc['comparisons']
    expected = [(i, pi) for i in packed_ids(model) for pi in PERMUTATIONS]
    need(type(rows) is list and all(type(x) is dict for x in rows), 'presentation records')
    same([[x.get('state_id'), x.get('permutation')] for x in rows], [[i,list(pi)] for i,pi in expected],
         'presentation exact comparison coverage')
    end_equal = path_equal = 0
    for row, (i, pi) in zip(rows, expected):
        keys(row, {'state_id','start','permutation','transported_start','transported_path','actual_state_id',
                   'actual_path','transported_endpoint','actual_endpoint','path_equal','endpoint_equal'}, 'presentation comparison')
        start = model['states'][i]
        transported_start = permute_views(start, pi)
        transported_path = [permute_views(s, pi) for s in paths[i]]
        actual_id = model['states'].index(transported_start)
        actual_path = paths[actual_id]
        for field, wanted in [('start',start),('transported_start',transported_start),
                              ('transported_path',transported_path),('actual_state_id',actual_id),
                              ('actual_path',actual_path),('transported_endpoint',transported_path[-1]),
                              ('actual_endpoint',actual_path[-1])]:
            same(row[field], wanted, 'presentation ' + field)
        pe, ee = transported_path == actual_path, transported_path[-1] == actual_path[-1]
        same(row['path_equal'], pe, 'presentation path covariance')
        same(row['endpoint_equal'], ee, 'presentation endpoint covariance')
        need(ee == (pi == (0,1,2)), 'indexed canonical endpoint symmetry boundary')
        path_equal += pe
        end_equal += ee
    return {'comparisons':len(rows), 'endpoint_equal':end_equal, 'endpoint_unequal':len(rows)-end_equal,
            'path_equal':path_equal, 'path_unequal':len(rows)-path_equal,
            'canonical_target':canonical(3), 'intrinsic_label_free_selection':False}


QUIET_PATH = [[5,23,43],[1,23,43],[3,23,43],[19,23,43],[19,7,43],[19,5,43],
              [19,7,43],[19,39,43],[19,39,11],[19,39,9],[23,39,9],[23,35,9],[23,43,9],[23,43,1]]


def verify_fixed(doc):
    keys(doc, {'schema_version','parents','vertex_map','receipts','construct_rejections','quiet_normalizations'}, 'fixed document')
    same([doc['schema_version'],doc['parents'],doc['vertex_map']], [1,list(SIX),list(OLD_TO_DFS)], 'fixed domain and coordinate transport')
    rows = doc['receipts']
    expected = [(pi,arm) for pi in PERMUTATIONS for arm in ('active','quiet')]
    need(type(rows) is list and all(type(x) is dict for x in rows), 'fixed receipt records')
    same([[r.get('permutation'),r.get('arm')] for r in rows], [[list(pi),arm] for pi,arm in expected], 'fixed complete receipt identities')
    for row,(pi,arm) in zip(rows,expected):
        keys(row, {'permutation','arm','before','after','source_view','source_node','receiver_view','profile_before','profile_after','receipt','factor'}, 'fixed receipt row')
        before = permute_views([1,23,47] if arm=='active' else [5,23,43], pi)
        after = permute_views([1,23,43],pi)
        wanted = {'before':before,'after':after,'source_view':pi[2] if arm=='active' else pi[0],
                  'source_node':2,'receiver_view':pi[1],'profile_before':profile(SIX,before),'profile_after':profile(SIX,after)}
        for name,value in wanted.items():
            same(row[name],value,'fixed '+name)
        same(row['receipt'],receipt(SIX,before,after),'fixed authentic '+arm+' receipt')
        same(row['factor'],factor(SIX,before,after),'fixed factor exact adoption and stop')
    rejects = doc['construct_rejections']
    need(type(rejects) is list and all(type(x) is dict for x in rejects), 'fixed constructor rejection records')
    same([r.get('permutation') for r in rejects],[list(pi) for pi in PERMUTATIONS],'fixed rejection coverage')
    for row,pi in zip(rejects,PERMUTATIONS):
        keys(row,{'permutation','state','profile','classification','rejected','exception_type','message'},'fixed rejection')
        state=permute_views([1,23,43],pi)
        same(row['state'],state,'fixed rejected post-state')
        same(row['profile'],profile(SIX,state),'fixed rejected actual profile')
        same(row['classification'],{'sc':False,'endpoint_full':False,'edges':[{'parent':0,'child':1,'saturated':[],'restricted':[True,True]}]},'fixed structural exclusion')
        same([row['rejected'],row['exception_type'],row['message']],[True,'ValueError','outside sufficient condition'],'fixed original constructor rejection')
    quiet = doc['quiet_normalizations']
    need(type(quiet) is list and all(type(x) is dict for x in quiet),'quiet generic records')
    same([r.get('permutation') for r in quiet],[list(pi) for pi in PERMUTATIONS],'quiet complete transported context coverage')
    for row,pi in zip(quiet,PERMUTATIONS):
        keys(row,{'permutation','order','tree','start','start_dfs','target_profile','expected_end','expected_end_dfs',
                  'path','path_dfs','profiles','trace','failure','path_check_peaks','path_check_failure','quiet_event_step',
                  'quiet_receipt','first_post_event_move','first_receiver_change','receiver_view','receiver_quiet','suffix_quiet'},'quiet generic record')
        same(row['order'],list(pi),'quiet transported palette order')
        same(row['tree'],[[[],[]],[],[]],'quiet original tree presentation')
        path=[permute_views(s,pi) for s in QUIET_PATH]
        dfs=[vertex_transport(s,OLD_TO_DFS) for s in path]
        for name,value in [('start',path[0]),('start_dfs',dfs[0]),('expected_end',path[-1]),('expected_end_dfs',dfs[-1]),
                           ('target_profile',[2,2]),('path',path),('path_dfs',dfs),('failure',None),('path_check_failure',None)]:
            same(row[name],value,'quiet '+name)
        peaks=path_semantics(SIX,row['path'],path[0],path[-1],[2,2,0,0,0,0],1,'quiet generic native path')
        same(row['profiles'],[[profile(SIX,s)[0],profile(SIX,s)[1]] for s in path],'quiet complete native profiles')
        same(row['path_check_peaks'],peaks,'quiet original generic path validation')
        wanted_trace=[{'kind':'anchor','pair':[0,1],'label':pi[1],'end':0},
                      {'kind':'child_normalization','child':1,'end':0},
                      {'kind':'child_normalization','child':4,'end':1},
                      {'kind':'child_normalization','child':5,'end':1},
                      {'kind':'role_transport','child':1},{'kind':'role_transport','child':4},
                      {'kind':'role_transport','child':5},{'kind':'transport_complete','end':13}]
        same(row['trace'],wanted_trace,'quiet original role-transport trace')
        same(row['quiet_event_step'],1,'quiet authentic event binding')
        same(row['quiet_receipt'],receipt(SIX,path[0],path[1]),'quiet retained complete receipt')
        same(row['first_post_event_move'],change(path[1],path[2]),'quiet next original incidence')
        first=next(i for i in range(2,len(path)) if path[i-1][pi[1]]!=path[i][pi[1]])
        wanted={'step':first,'before':path[first-1],'after':path[first],'move':change(path[first-1],path[first])}
        same(row['first_receiver_change'],wanted,'quiet nominated receiver response')
        same(row['receiver_view'],pi[1],'quiet nominated receiver transport')
        same(row['receiver_quiet'],False,'quiet receiver preservation verdict')
        same(row['suffix_quiet'],False,'quiet suffix termination verdict')
    return {'authentic_fixed_receipts':len(rows),'fixed_factor_controls':len(rows),
            'original_constructor_rejections':len(rejects),'transported_generic_quiet_paths':len(quiet),
            'receiver_quiet_failures':len(quiet),'quiet_event_step':1,'first_receiver_change_step':4,
            'generic_complete_campaign_claimed':False,'quantum_quiet_claimed':False}


P43 = 'source/demos/v16.43-star-fiber-classification/'


def frame(file, function, line):
    return {'file':P43+file,'function':function,'line':line}


def verify_trace(doc, model, paths):
    keys(doc,{'schema_version','observer','document_equal_ordinary','produce_entries','normalizations','calls'},'trace document')
    same(doc['schema_version'],1,'trace schema')
    same(doc['observer'],'sys.settrace read-only','trace declared observer')
    same(doc['document_equal_ordinary'],True,'trace complete document equality')
    same(doc['produce_entries'],[{'file':P43+'producer.py','function':'produce','domain':[[3,3]]}],
         'trace actual original producer entry')
    expected=[]
    packed=packed_ids(model)
    for a,b in itertools.combinations(packed,2):
        expected.append({'role':'graph_component_pair','start':model['states'][a],'target':model['states'][b],
                         'caller':frame('graph_producer.py','build',114),
                         'chain':[frame('graph_producer.py','build',114),frame('producer.py','produce',45)]})
    for i in packed:
        expected.append({'role':'state_normalization','start':model['states'][i],'target':canonical(3),
                         'caller':frame('producer.py','normalize',40),
                         'chain':[frame('producer.py','normalize',40),frame('producer.py','produce',48)]})
    calls=doc['calls']
    need(type(calls) is list and all(type(x) is dict for x in calls),'trace call records')
    same([row.get('call_id') for row in calls],list(range(1,len(expected)+1)),'trace complete native call identities')
    tokens={}
    def token(value,kind,state):
        need(type(value) is str and value.startswith('O') and value[1:].isdigit(),'trace observer token representation')
        if value in tokens:
            need(kind=='input' and tokens[value]['kind']=='input','trace copied snapshot and working object separation')
            same(tokens[value]['state'],state,'trace reused input object contents')
        else:
            same(value,'O'+str(len(tokens)+1),'trace stable observer token allocation')
            tokens[value]={'kind':kind,'state':list(state)}
    total_writes=donors=0
    for row,wanted in zip(calls,expected):
        keys(row,{'call_id','role','caller','native_call_chain','parents','start','target','input_token','working_token',
                  'input_unchanged','returned_path','snapshot_tokens','events'},'trace proof call')
        same(row['role'],wanted['role'],'trace native call role')
        same(row['caller'],wanted['caller'],'trace authentic caller provenance')
        same(row['native_call_chain'],wanted['chain'],'trace original producer ownership chain')
        same(row['parents'],list(STAR),'trace native tree')
        same(row['start'],wanted['start'],'trace owned input state')
        same(row['target'],wanted['target'],'trace internally bound target')
        need(row['input_token']!=row['working_token'],'trace distinct input and adopted working object')
        token(row['input_token'],'input',row['start'])
        token(row['working_token'],'working',row['start'])
        same(row['input_unchanged'],True,'trace original input unchanged')
        path=packed_path(wanted['start'],wanted['target'])
        same(row['returned_path'],path,'trace complete returned native path')
        need(type(row['snapshot_tokens']) is list and len(row['snapshot_tokens'])==len(path),'trace complete snapshot object coverage')
        for value,state in zip(row['snapshot_tokens'],path):
            token(value,'snapshot',state)
        work=row['working_token']
        events=[{'kind':'working_created','line':28,'input_token':row['input_token'],'working_token':work,
                 'same_object':False,'state':wanted['start']}]
        colors,desired=singleton_colors(wanted['start']),singleton_colors(wanted['target'])
        relative=tuple(desired.index(label) for label in colors)
        offset=0
        for x,y in SWAPS[relative]:
            a,b=colors[x],colors[y]
            events.append({'kind':'donor_selected','line':37,'source_leaf':x+1,'target_label':b,
                           'donor_leaf':y+1,'state':path[offset],'working_token':work})
            for lab,pos,addition in ((a,y,True),(b,x,True),(a,x,False),(b,y,False)):
                offset+=1
                events.append({'kind':'write','line':43,'move':change(path[offset-1],path[offset]),
                    'state':path[offset],'working_token':work,'path_length_before_append':offset,
                    'source_leaf':x+1,'target_label':b,'donor_leaf':y+1,'label':lab,
                    'vertices':[pos+1],'add':addition,'vertex':pos+1})
            colors[x],colors[y]=colors[y],colors[x]
        events.append({'kind':'return','line':45,'working_token':work,'working_state':wanted['target']})
        actual=row['events']
        need(type(actual) is list and all(type(e) is dict and type(e.get('kind')) is str for e in actual),
             'trace event records')
        same([e for e in actual if e['kind']=='working_created'],[events[0]],'trace adopted working-object creation')
        same([e for e in actual if e['kind']=='donor_selected'],[e for e in events if e['kind']=='donor_selected'],
             'trace state-derived next donor selection')
        same([e for e in actual if e['kind']=='write'],[e for e in events if e['kind']=='write'],
             'trace native writes and same working-object adoption')
        same([e for e in actual if e['kind']=='return'],[events[-1]],'trace terminal adoption and return')
        same(actual,events,'trace chronological consumer ordering')
        total_writes+=len(path)-1
        donors+=len(SWAPS[relative])
    normals=doc['normalizations']
    need(type(normals) is list and all(type(row) is dict for row in normals),'trace normalization records')
    same([row.get('start') for row in normals],[model['states'][i] for i in packed],
         'trace complete packed normalization ownership')
    for n,(row,i) in enumerate(zip(normals,packed),len(expected)-len(packed)+1):
        keys(row,{'start','m','k','q','caller','proof_call_id','return_path'},'trace normalization')
        same([row['m'],row['k'],row['q']],[3,3,3],'trace state-derived normalization profile')
        same(row['caller'],frame('producer.py','produce',48),'trace normalization original caller')
        same(row['proof_call_id'],n,'trace producer-normalizer-consumer binding')
        same(row['return_path'],paths[i],'trace actual adopted normalization output')
    return {'original_produce_entries':1,'proof_calls':len(calls),'graph_component_pair_calls':15,
            'state_normalization_calls':len(normals),'native_donor_selections':donors,'native_membership_writes':total_writes,
            'stable_observer_object_labels':len(tokens),'input_working_and_snapshot_aliases_checked':True,
            'state_derived_later_consumer_checked':True,
            'observer_read_only_property':'source-review obligation; not proved by serialized JSON alone',
            'observer_tokens_are_native_physical_records':False}


def verify_directory(path):
    directory=Path(path)
    source_count=provenance()
    docs={name:load_json(directory/name) for name in INPUTS}
    model,paths,original=verify_original(docs['ORIGINAL.json'])
    packed=verify_packed(docs['PACKED.json'],model,paths)
    presentation=verify_presentation(docs['PRESENTATION.json'],model,paths)
    fixed=verify_fixed(docs['FIXED_CONTROLS.json'])
    trace=verify_trace(docs['TRACE.json'],model,paths)
    counts={str(q):sum(row[0]==q for row in model['profiles']) for q in (1,2,3)}
    return {'schema':'native-canonical-independent-verification-v1','status':'PASS',
            'source_commit':SOURCE_COMMIT,'scope_commit':SCOPE_COMMIT,'source_manifest_sha256':MANIFEST_SHA256,
            'scope_sha256':SCOPE_SHA256,'knowledge_sha256':KNOWLEDGE,'original_source_files_verified':source_count,
            'input_sha256':{name:hashlib.sha256((directory/name).read_bytes()).hexdigest() for name in INPUTS},
            'original':original,'state_profile_counts':counts,'packed':packed,'presentation':presentation,
            'fixed_controls':fixed,'trace':trace,
            'method':{'scientific_imports':[],'states':'complete nine-bit indexed incidence matrices',
                      'edges':'pairwise one-incidence differences','components':'independent disjoint sets',
                      'nonpacked_normalizations':'complete identity, native path, current profile and canonical endpoint checks',
                      'packed_paths':'closed six-permutation transposition schedules',
                      'quiet_paths':'prior hand-derived source route with whole-context transport'},
            'admission':{'state_derived_indexed_parent_and_native_consumer':'VERIFIED_BOUNDED',
                         'receipt_only_activation':'NOT_DERIVED','intrinsic_unlabeled_target':'NOT_DERIVED',
                         'fixed_receiver_quiet_guarantee':'REFUTED_FOR_THIS_GENERIC_OPERATION',
                         'quantum_connection':'NOT_TESTED','physical_status':'NOT_DERIVED',
                         'full_inherited_stack_certification':False}}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--results',type=Path,required=True)
    args=parser.parse_args()
    report=verify_directory(args.results)
    (args.results/'VERIFICATION.json').write_text(json.dumps(report,sort_keys=True,indent=2)+'\n')
    print(compact({'status':report['status'],'states':report['original']['states'],'edges':report['original']['edges'],
                   'normalizations':report['original']['normalizations'],'packed_losses':report['packed']['losses'],
                   'covariance_comparisons':report['presentation']['comparisons'],
                   'quiet_receiver_failures':report['fixed_controls']['receiver_quiet_failures']}))


if __name__=='__main__':
    main()
