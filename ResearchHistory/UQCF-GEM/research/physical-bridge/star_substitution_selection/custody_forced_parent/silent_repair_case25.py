"""Check the single analytical case-25 witness against three archived operations."""
from hashlib import sha1
from importlib.util import module_from_spec, spec_from_file_location
from itertools import permutations
import json
from pathlib import Path
import sys


def pinned(root, name, relative, digest):
    path = root / 'ResearchHistory/UQCF-GEM/demos' / relative
    raw = path.read_bytes()
    assert sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest() == digest
    spec = spec_from_file_location(name, path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def reproduce(root):
    producer = pinned(root, 'membership', 'v16.52-recursive-ternary-composition/producer.py',
                      '90108c926299ca7cb66dca6acc4530bafcdb4a7e')
    atomic = pinned(root, 'atomic', 'v16.26-consistency-increment-law/engine.py',
                    'c10ac57f988a439144e21898bd2b33ece0838a9b')
    verifier = pinned(root, 'verifier', 'v16.26-consistency-increment-law/verify.py',
                      '91cd1e507e955683e744fbdbb0745cac19d66cb3')
    glue = pinned(root, 'overlap', 'v16.23-overlap-descent/engine.py',
                  'b18f52109ccff9c7dc77542d3b8f3e5d5989102a')
    spec = producer.specs()[25]
    tree = producer.TREES[spec['tree']]
    masks = producer.initial(tree, spec['k'], spec['q'], spec['permutation'], spec['mode'])
    assert masks == [103, 107, 115]
    children = producer.layout(tree)
    parents = tuple(next((u for u, cs in enumerate(children) if v in cs), -1)
                    for v in range(len(children)))
    runs = []
    for donor, helper in permutations(range(3), 2):
        leaf = donor + 2
        holdings = masks[:]
        # Each list identifies original sites within its own role.
        units = [{v: [v] for v in range(7) if mask >> v & 1} for mask in masks]
        frames = []
        packets = []
        for edit in (None, (helper, '+'), (donor, '-'), (donor, '+'), (helper, '-')):
            views = [tuple(sorted(u)) for u in units]
            if edit:
                role, sign = edit
                if sign == '+':
                    assert leaf not in units[role] and parents[leaf] in units[role]
                    units[role][leaf] = []
                else:
                    receipt = atomic.atomic(parents, views, role, leaf)
                    verifier.verify_atomic(receipt)
                    packet = units[role].pop(leaf)
                    units[role][parents[leaf]].extend(packet)
                    packets.append(packet)
                holdings[role] ^= 1 << leaf
            views = [tuple(sorted(u)) for u in units]
            assert holdings == [sum(1 << v for v in view) for view in views]
            grades = [tuple(len(u[v]) for v in view) for u,view in zip(units,views)]
            try:
                source = tuple(map(int, glue.glue_many(parents, views, grades, positive=True)))
            except ValueError:
                source = None
            if source is not None:
                for view, grade in zip(views, grades):
                    assert glue.push(parents, tuple(range(7)), view, source) == grade
            frames.append(dict(branch_rank=producer.coordinate(holdings, children[1]), source=source))
        assert holdings == masks and packets == [[leaf], []]
        assert [f['branch_rank'] for f in frames] == [3, 2, 2, 2, 3]
        assert [f['source'] is not None for f in frames] == [False, False, True, True, True]
        assert frames[-1]['source'] == tuple(0 if v in (1,leaf) else 1 for v in range(7))
        runs.append(dict(donor=donor, helper=helper, original=leaf, receiver=parents[leaf], frames=frames))
    return dict(case=25, spec=spec, initial_masks=masks, runs=runs)


if __name__ == '__main__':
    print(json.dumps(reproduce(Path(sys.argv[1])), indent=2))
