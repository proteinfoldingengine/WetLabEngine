"""Bounded original-source replay; observer copies data and never mutates native state."""
import argparse
import hashlib
import importlib.util
import itertools
import json
from pathlib import Path
import sys

SOURCE_COMMIT = '0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8'
SCOPE_COMMIT = '825cdafb406033d87854eaa812cab05424d459db'
SCOPE_SHA = 'ef6875872575574f584fc1300de4392b3ceb547f30a72f823a5632389a9dec1d'
SOURCE_SHA = '3cedfaef55dd224802d95291e26677fcf839a6f5b87ce6220f67a741ef5d8bb1'
STAR = [-1, 0, 0, 0]
FIXED = [-1, 0, 0, 0, 1, 1]
VERTEX_MAP = [0, 1, 4, 5, 2, 3]
TREE = (((), ()), (), ())
P43 = 'source/demos/v16.43-star-fiber-classification/'
P52 = 'source/demos/v16.52-recursive-ternary-composition/'


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify_sources(base):
    require(hashlib.sha256((base / 'SCOPE.md').read_bytes()).hexdigest() == SCOPE_SHA, 'frozen scope bytes')
    raw = (base / 'SOURCE_MANIFEST.json').read_bytes()
    require(hashlib.sha256(raw).hexdigest() == SOURCE_SHA, 'frozen source inventory bytes')
    manifest = json.loads(raw)
    require(manifest['source_commit'] == SOURCE_COMMIT, 'original source commit')
    seen = set()
    originals = set()
    for row in manifest['files']:
        name = row['file']
        path = Path(name)
        require(not path.is_absolute() and '..' not in path.parts and path.parts[0] == 'source', 'source path confinement')
        require(name == 'source/' + row['original_path'].removeprefix('ResearchHistory/UQCF-GEM/'), 'original source layout')
        require(row['original_path'].startswith('ResearchHistory/UQCF-GEM/'), 'source original root')
        require(name not in seen and row['original_path'] not in originals, 'duplicate source identity')
        seen.add(name)
        originals.add(row['original_path'])
        data = (base / path).read_bytes()
        blob = hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
        require(row['source_commit'] == SOURCE_COMMIT and row['bytes'] == len(data), 'source size/commit')
        require(row['sha256'] == hashlib.sha256(data).hexdigest() and row['git_blob'] == blob, 'source hash/blob: ' + name)
    require(len(seen) == 121, 'frozen 121 source identities')
    require({str(p.relative_to(base)) for p in (base / 'source').rglob('*') if p.is_file()} == seen, 'exact original source file set')


def load_module(name, file):
    spec = importlib.util.spec_from_file_location(name, file)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    require(Path(module.__file__).resolve() == file.resolve(), 'original module location')
    return module


def dump(out, name, value):
    (out / name).write_text(json.dumps(value, sort_keys=True, indent=2) + '\n', encoding='utf-8')


def copied(path):
    return [list(state) for state in path]


def permute(state, pi):
    result = [0] * len(state)
    for j, value in enumerate(state):
        result[pi[j]] = value
    return result


def vertex_transport(state, mapping):
    return [sum(1 << mapping[v] for v in range(len(mapping)) if mask >> v & 1) for mask in state]


def move(before, after):
    changed = [(j, a ^ b) for j, (a, b) in enumerate(zip(before, after)) if a != b]
    require(len(before) == len(after) and len(changed) == 1, 'one changed view')
    j, bit = changed[0]
    require(bit > 1 and bit & (bit - 1) == 0, 'one nonroot incidence')
    return {'view': j, 'node': bit.bit_length() - 1, 'add': bool(after[j] & bit)}


def as_views(state, n):
    return [[v for v in range(n) if mask >> v & 1] for mask in state]


def profile(parents, state):
    result = []
    for parent in range(len(parents)):
        children = [v for v in range(1, len(parents)) if parents[v] == parent]
        if not children:
            result.append(0)
            continue
        value = next(size for size in range(1, len(state) + 1)
                     if any(all(any(state[j] >> v & 1 for j in labels) for v in children)
                            for labels in itertools.combinations(range(len(state)), size)))
        result.append(value)
    return result


def authenticate(engine, parents, before, after):
    edit = move(before, after)
    require(not edit['add'], 'authentication requires actual loss')
    source = as_views(before, len(parents))
    target = as_views(after, len(parents))
    receipt = engine.atomic(parents, source, edit['view'], edit['node'])
    factor = engine.factor(parents, source, target)
    require(receipt['after'] == target and factor['after'] == target, 'authentic post-state adoption')
    require(factor['steps'] == [receipt], 'factor preserves complete authentic receipt')
    return receipt, factor


class Observer:
    """Read-only frame observer; references retained only to assign stable audit tokens."""

    def __init__(self, base):
        self.base = base
        self.graph = str((base / P43 / 'graph_producer.py').resolve())
        self.producer = str((base / P43 / 'producer.py').resolve())
        self.calls = []
        self.normalizations = []
        self.produce_entries = []
        self.active = {}
        self.active_normalizations = {}
        self.references = []
        self.tokens = {}

    def token(self, obj):
        key = id(obj)
        if key not in self.tokens:
            self.references.append(obj)
            self.tokens[key] = 'O' + str(len(self.references))
        return self.tokens[key]

    def frame_info(self, frame):
        return {'file': str(Path(frame.f_code.co_filename).resolve().relative_to(self.base)),
                'function': frame.f_code.co_name, 'line': frame.f_lineno}

    def __call__(self, frame, event, arg):
        filename = frame.f_code.co_filename
        function = frame.f_code.co_name
        local = frame.f_locals
        if filename == self.producer and function == 'produce' and event == 'call':
            self.produce_entries.append({'file': P43 + 'producer.py', 'function': 'produce',
                                         'domain': [list(x) for x in local['domain']]})
        if filename == self.producer and function == 'normalize':
            if event == 'call' and local['q'] == 3:
                row = {'start': list(local['state']), 'm': local['m'], 'k': local['k'], 'q': local['q'],
                       'caller': self.frame_info(frame.f_back), 'proof_call_id': None, 'return_path': None}
                self.normalizations.append(row)
                self.active_normalizations[id(frame)] = row
            elif event == 'return' and id(frame) in self.active_normalizations:
                self.active_normalizations.pop(id(frame))['return_path'] = copied(arg)
        if filename != self.graph or function != 'proof_path':
            return self
        key = id(frame)
        if event == 'call':
            caller = self.frame_info(frame.f_back)
            if caller['file'] == P43 + 'graph_producer.py' and caller['function'] == 'build':
                role = 'graph_component_pair'
            elif caller['file'] == P43 + 'producer.py' and caller['function'] == 'normalize':
                role = 'state_normalization'
            else:
                raise ValueError('unrecognized original proof caller')
            chain = []
            back = frame.f_back
            while back is not None:
                if back.f_code.co_filename in (self.graph, self.producer):
                    chain.append(self.frame_info(back))
                back = back.f_back
            row = {'call_id': len(self.calls) + 1, 'role': role, 'caller': caller,
                   'native_call_chain': chain, 'parents': list(local['p']), 'start': list(local['x']),
                   'target': list(local['y']), 'input_token': self.token(local['x']),
                   'working_token': None, 'input_unchanged': None, 'returned_path': None,
                   'snapshot_tokens': None, 'events': []}
            self.calls.append(row)
            self.active[key] = (row, local['x'])
            if role == 'state_normalization':
                self.active_normalizations[id(frame.f_back)]['proof_call_id'] = row['call_id']
        elif key in self.active:
            row, input_ref = self.active[key]
            if event == 'line' and frame.f_lineno == 28:
                working = local['state']
                row['working_token'] = self.token(working)
                row['events'].append({'kind': 'working_created', 'line': 28,
                                      'input_token': row['input_token'], 'working_token': row['working_token'],
                                      'same_object': working is input_ref, 'state': list(working)})
            elif event == 'line' and frame.f_lineno == 37:
                row['events'].append({'kind': 'donor_selected', 'line': 37,
                                      'source_leaf': local['xleaf'], 'target_label': local['target'],
                                      'donor_leaf': local['yleaf'], 'state': list(local['state']),
                                      'working_token': self.token(local['state'])})
            elif event == 'line' and frame.f_lineno == 43:
                state = list(local['state'])
                row['events'].append({'kind': 'write', 'line': 43, 'move': move(local['path'][-1], state),
                                      'state': state, 'working_token': self.token(local['state']),
                                      'path_length_before_append': len(local['path']),
                                      'source_leaf': local['xleaf'], 'target_label': local['target'],
                                      'donor_leaf': local['yleaf'], 'label': local['lab'],
                                      'vertices': list(local['vertices']), 'add': local['add'], 'vertex': local['v']})
            elif event == 'return':
                row['input_unchanged'] = list(input_ref) == row['start']
                row['returned_path'] = copied(arg)
                row['snapshot_tokens'] = [self.token(state) for state in arg]
                row['events'].append({'kind': 'return', 'line': frame.f_lineno,
                                      'working_token': self.token(local['state']),
                                      'working_state': list(local['state'])})
                self.active.pop(key)
        return self

    def run(self, producer):
        require(sys.gettrace() is None, 'unexpected existing trace hook')
        sys.settrace(self)
        try:
            return producer.produce(domain=((3, 3),))
        finally:
            sys.settrace(None)


def quiet_diagnostic(ternary, verifier, pi, quiet_receipt):
    start = permute([5, 23, 43], pi)
    post = permute([1, 23, 43], pi)
    start_dfs = vertex_transport(start, VERTEX_MAP)
    target = verifier.profile_check(TREE, 3, start_dfs)
    end_dfs = ternary.canonical(TREE, 3, target, order=list(pi))
    end = vertex_transport(end_dfs, VERTEX_MAP)
    trace = []
    failure = None
    try:
        path_dfs = ternary.normalize(start_dfs, TREE, 3, target, order=list(pi), trace=trace)
    except Exception as exc:
        path_dfs = copied(getattr(exc, 'path', [start_dfs]))
        original = getattr(exc, 'original', exc)
        failure = {'type': type(exc).__name__, 'original_type': type(original).__name__, 'message': str(original)}
    path = [vertex_transport(state, VERTEX_MAP) for state in path_dfs]
    peaks = None
    check_failure = None
    try:
        peaks = verifier.path_check(TREE, 3, target, path_dfs, start_dfs, end_dfs)
    except Exception as exc:
        check_failure = {'type': type(exc).__name__, 'message': str(exc)}
    profiles = []
    for state in path_dfs:
        try:
            profiles.append(verifier.profile_check(TREE, 3, state))
        except Exception as exc:
            profiles.append({'error': {'type': type(exc).__name__, 'message': str(exc)}})
    hits = [i for i in range(1, len(path)) if path[i - 1] == start and path[i] == post]
    event_step = hits[0] if hits else None
    first_receiver = None
    next_move = None
    receiver_quiet = None
    suffix_quiet = None
    if event_step is not None:
        if event_step + 1 < len(path):
            next_move = move(path[event_step], path[event_step + 1])
        for i in range(event_step + 1, len(path)):
            if path[i][pi[1]] != path[i - 1][pi[1]]:
                first_receiver = {'step': i, 'before': path[i - 1], 'after': path[i], 'move': move(path[i - 1], path[i])}
                break
        receiver_quiet = first_receiver is None
        suffix_quiet = event_step == len(path) - 1
    return {'permutation': list(pi), 'order': list(pi), 'tree': TREE, 'start': start, 'start_dfs': start_dfs,
            'target_profile': target, 'expected_end': end, 'expected_end_dfs': end_dfs,
            'path': path, 'path_dfs': path_dfs, 'profiles': profiles, 'trace': trace,
            'failure': failure, 'path_check_peaks': peaks, 'path_check_failure': check_failure,
            'quiet_event_step': event_step, 'quiet_receipt': quiet_receipt if event_step is not None else None,
            'first_post_event_move': next_move, 'first_receiver_change': first_receiver,
            'receiver_view': pi[1], 'receiver_quiet': receiver_quiet, 'suffix_quiet': suffix_quiet}


def run(base, out):
    verify_sources(base)
    out.mkdir(parents=True, exist_ok=True)
    sys.dont_write_bytecode = True
    load_module('graph_producer', base / P43 / 'graph_producer.py')
    load_module('graph_verifier', base / P43 / 'graph_verifier.py')
    producer = load_module('canonical_star_producer', base / P43 / 'producer.py')
    verifier = load_module('canonical_star_verifier', base / P43 / 'verifier.py')
    engine = load_module('canonical_atomic', base / 'source/demos/v16.26-consistency-increment-law/engine.py')
    construct = load_module('canonical_old_construct', base / 'source/demos/v16.39-theorem-validation/construct.py')
    load_module('coverage', base / P52 / 'coverage.py')
    ternary = load_module('canonical_ternary_producer', base / P52 / 'producer.py')
    ternary_verifier = load_module('canonical_ternary_verifier', base / P52 / 'verifier.py')

    observer = Observer(base)
    document = observer.run(producer)
    ordinary = producer.produce(domain=((3, 3),))
    equal = document == ordinary
    verification = verifier.verify(document, domain=((3, 3),))
    dump(out, 'ORIGINAL.json', {'schema_version': 1, 'source_commit': SOURCE_COMMIT,
                              'scope_commit': SCOPE_COMMIT, 'domain': [[3, 3]], 'document': document,
                              'verification': verification, 'ordinary_equal_traced': equal})
    dump(out, 'TRACE.json', {'schema_version': 1, 'observer': 'sys.settrace read-only',
                           'document_equal_ordinary': equal, 'produce_entries': observer.produce_entries,
                           'normalizations': observer.normalizations, 'calls': observer.calls})
    require(equal, 'ordinary/traced complete document mismatch')
    require(verification['outcome'] == 'STAR_CLASSIFICATION_VALIDATED'
            and verification['classification_failures'] == []
            and verification['construction_failures'] == []
            and verification['nonunit_pairs'] == 0, 'original scientific verifier did not validate classification/construction')

    entry = document['entries'][0]
    graph = entry['graph']
    states = graph['states']
    normalizations = {row['state']: row for row in entry['normalizations']}
    by_state = {tuple(state): i for i, state in enumerate(states)}
    cases = []
    for state_id, state in enumerate(states):
        q = graph['attained_profiles'][graph['profile_ids'][state_id]][0]
        if q != 3:
            continue
        path = [list(states[i]) for i in normalizations[state_id]['path']]
        losses = []
        for step in range(1, len(path)):
            edit = move(path[step - 1], path[step])
            if edit['add']:
                continue
            receipt, factor = authenticate(engine, STAR, path[step - 1], path[step])
            losses.append({'step': step, 'move': edit, 'before': path[step - 1], 'after': path[step],
                           'receipt': receipt, 'factor': factor,
                           'next_move': move(path[step], path[step + 1]) if step + 1 < len(path) else None})
        cases.append({'state_id': state_id, 'start': state, 'q': q, 'path': path, 'losses': losses})
    dump(out, 'PACKED.json', {'schema_version': 1, 'parents': STAR, 'k': 3, 'cases': cases})

    comparisons = []
    permutations = list(itertools.permutations(range(3)))
    for case in cases:
        for pi in permutations:
            transported = [permute(state, pi) for state in case['path']]
            actual_id = by_state[tuple(transported[0])]
            actual = [list(states[i]) for i in normalizations[actual_id]['path']]
            comparisons.append({'state_id': case['state_id'], 'start': case['start'], 'permutation': list(pi),
                                'transported_start': transported[0], 'transported_path': transported,
                                'actual_state_id': actual_id, 'actual_path': actual,
                                'transported_endpoint': transported[-1], 'actual_endpoint': actual[-1],
                                'path_equal': transported == actual, 'endpoint_equal': transported[-1] == actual[-1]})
    dump(out, 'PRESENTATION.json', {'schema_version': 1, 'convention': 'output[pi(j)]=input[j]', 'comparisons': comparisons})

    receipts = []
    rejections = []
    quiet_paths = []
    for pi in permutations:
        quiet_receipt = None
        for arm, start, source in [('active', [1, 23, 47], 2), ('quiet', [5, 23, 43], 0)]:
            before = permute(start, pi)
            after = permute([1, 23, 43], pi)
            receipt, factor = authenticate(engine, FIXED, before, after)
            receipts.append({'permutation': list(pi), 'arm': arm, 'before': before, 'after': after,
                             'source_view': pi[source], 'source_node': 2, 'receiver_view': pi[1],
                             'profile_before': profile(FIXED, before), 'profile_after': profile(FIXED, after),
                             'receipt': receipt, 'factor': factor})
            if arm == 'quiet':
                quiet_receipt = receipt
        state = permute([1, 23, 43], pi)
        q = profile(FIXED, state)
        classification = construct.classify(FIXED, 3, q, state, state)
        rejected = False
        error_type = None
        message = None
        try:
            construct.build(FIXED, 3, q, state, state)
        except Exception as exc:
            rejected = True
            error_type = type(exc).__name__
            message = str(exc)
        rejections.append({'permutation': list(pi), 'state': state, 'profile': q, 'classification': classification,
                           'rejected': rejected, 'exception_type': error_type, 'message': message})
        quiet_paths.append(quiet_diagnostic(ternary, ternary_verifier, pi, quiet_receipt))
    dump(out, 'FIXED_CONTROLS.json', {'schema_version': 1, 'parents': FIXED, 'vertex_map': VERTEX_MAP,
                                    'receipts': receipts, 'construct_rejections': rejections,
                                    'quiet_normalizations': quiet_paths})
    verify_sources(base)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output-dir', required=True, type=Path)
    parser.add_argument('--source-root', type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument('--scope-commit', default=SCOPE_COMMIT)
    args = parser.parse_args()
    require(args.scope_commit == SCOPE_COMMIT, 'frozen scope commit')
    run(args.source_root.resolve(), args.output_dir.resolve())


if __name__ == '__main__':
    main()
