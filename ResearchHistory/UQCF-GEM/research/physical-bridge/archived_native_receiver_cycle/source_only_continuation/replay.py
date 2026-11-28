"""Compare second receiver calls on verified paths differing initially only at S."""
from collections import Counter, defaultdict
from itertools import combinations, permutations
from pathlib import Path
import json
import sys
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parents[3] / 'demos/v16.53-four-child-boundary'))
import producer
import verifier
from guarded_width_record import fixture
from width_selected_destination import layout
from recursive_exchange import physical_edits


def initial_masks(names, supports, palette):
    return [sum(1 << i for i, n in enumerate(names) if x in supports[n]) for x in palette]


def observe(shape, names, start, profile, palette):
    old = producer.normalize
    calls = []
    descendants = {i for i, n in enumerate(names) if n.startswith('A') and n != 'A'}
    inside = sum(1 << i for i in descendants)

    def record(state, t, k, q, *args, **kwargs):
        caller = sys._getframe(1)
        selected = caller.f_code.co_name == 'child_call' and caller.f_locals['t'] == shape
        if selected and caller.f_locals['c'] == names.index('A'):
            f = caller.f_locals
            current = tuple(f['current'])
            command = tuple(palette[i] for i in f['labels'])
            local_names = [names[v] for v in f['vs']]
            child_path = old(state, t, k, q, *args, **kwargs)
            word = tuple(physical_edits(child_path, local_names, command))
            calls.append((tuple(x & ~inside for x in current), command, tuple(q), current, word))
            return child_path
        return old(state, t, k, q, *args, **kwargs)

    with patch.object(producer, 'normalize', record):
        path = producer.normalize(start, shape, len(palette), profile)
    verifier.path_check(shape, len(palette), profile, path, start,
                        verifier.model(shape, profile, len(palette))[2])
    assert len(calls) == 2
    return calls[1]


def scan(order, source='S'):
    palette = tuple(range(8))
    tree, supports = fixture('A', order)
    shape, names = layout(tree)
    reference = initial_masks(names, supports, palette)
    profile = verifier.profile_check(shape, 8, reference)
    groups = defaultdict(list)
    failures = Counter()
    admitted = 0
    for mask in range(1, 256):
        candidate = reference.copy()
        for i in palette:
            if mask & (1 << i):
                candidate[i] |= 1 << names.index(source)
            else:
                candidate[i] &= ~(1 << names.index(source))
        try:
            admissible_profile = verifier.profile_check(shape, 8, candidate)
        except verifier.InterfaceNotPreserved:
            continue
        if admissible_profile != profile:
            continue
        admitted += 1
        try:
            record = observe(shape, names, candidate, profile, palette)
        except producer.ConstructionFailure as exc:
            failures[str(exc)] += 1
            continue
        groups[record[:3]].append((mask, record[3], record[4]))
    counts = Counter()
    example = None
    for key, runs in groups.items():
        for (a, state_a, word_a), (b, state_b, word_b) in combinations(runs, 2):
            counts['matched_pairs'] += 1
            counts['different_interior'] += state_a != state_b
            counts['different_edit_word'] += word_a != word_b
            counts['active_vs_inactive'] += bool(word_a) != bool(word_b)
            if word_a != word_b and example is None:
                example = dict(source_masks=[a,b], states=[state_a,state_b], words=[word_a,word_b])
    return dict(order=''.join(order), source=source, admitted=admitted, failures=dict(failures),
                verified=sum(map(len, groups.values())), counts=dict(counts), example=example)


if __name__ == '__main__':
    for source in ('S', 'U', 'B'):
        for order in permutations('SABU'):
            print(json.dumps(scan(order, source), sort_keys=True), flush=True)
