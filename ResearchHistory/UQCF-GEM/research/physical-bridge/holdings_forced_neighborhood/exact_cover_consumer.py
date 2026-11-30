"""Test the stock v16.43 minimum cover as the cause of a receiver's first loss."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, permutations, product
import json
import gzip
import hashlib
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "demos/v16.43-star-fiber-classification"))
import producer
import verifier

PALETTE = tuple(range(4))


@lru_cache(None)
def covers(rows):
    for size in range(1, 5):
        found = [mask for mask in range(1, 16) if mask.bit_count() == size
                 and all(mask & row for row in rows)]
        if found:
            return tuple(found)
    raise ValueError(rows)


def columns(rows):
    return tuple(1 + sum(1 << (i+1) for i, row in enumerate(rows) if row & (1 << x))
                 for x in PALETTE)


def decode(state):
    return tuple(sum(1 << x for x in PALETTE if state[x] & (1 << i)) for i in range(1, 5))


def audit(path, start, q):
    assert tuple(path[0]) == columns(start)
    q_values = []
    for s in path:
        rows = decode(s)
        assert all(rows) and columns(rows) == tuple(s)
        q_values.append(covers(rows)[0].bit_count())
    graph = dict(states=path, profile_ids=list(range(len(path))),
                 attained_profiles=[[n] for n in q_values])
    assert tuple(path[-1]) == verifier.canonical(4, 4, q)
    assert verifier.path_valid(list(range(len(path))), 0, len(path)-1, graph, q, 0)


def census():
    # Fix the observed doubleton at row zero. Site/color relabeling covers every receiver.
    fixed = defaultdict(Counter)
    strong = defaultdict(Counter)
    for suffix in product(range(1, 16), repeat=3):
        rows = (3,) + suffix
        state = columns(rows)
        sizes = tuple(col.bit_count()-1 for col in state)
        minimum = covers(rows)
        keep = {mask & 3 for mask in minimum}
        if keep not in ({1}, {2}):
            continue
        key = (state[:2], minimum[0].bit_count())
        side, = keep
        fixed[key][side] += 1
        if max(sizes) <= 2:
            strong[key, sizes, tuple(r.bit_count() for r in rows)][side] += 1
    return {name:sum(x[1]*x[2] for x in groups.values())
            for name, groups in [('fixed_footprints_and_rank', fixed),
                                 ('also_named_sizes_and_width_two', strong)]}


def presented(physical, sites, labels):
    return tuple(sum(1 << labels.index(x) for x in PALETTE if physical[i] & (1 << x))
                 for i in sites)


@lru_cache(None)
def archive():
    file = Path(producer.__file__).parent / 'evidence/science/scientific/CERTIFICATE.json.gz'
    data = file.read_bytes()
    assert hashlib.sha256(data).hexdigest() == 'f2de35e7f7fea13621c332cae71dbdc69da63cf8dd806827601fa90b07145a25'
    doc = json.loads(gzip.decompress(data))
    entry, = [e for e in doc['entries'] if (e['m'],e['k']) == (4,4)]
    states = entry['graph']['states']
    return entry, {tuple(state):i for i,state in enumerate(states)}


def run_pair(left, right):
    entry, lookup = archive()
    graph = entry['graph']
    trials = 0
    for sites, labels in product(permutations(PALETTE), repeat=2):
        endpoints = []
        for original, retained in ((left, 0), (right, 1)):
            rows = presented(original, sites, labels)
            q = covers(rows)[0].bit_count()
            assert q == 2
            path = producer.normalize(columns(rows), 4, 4, q)
            audit(path, rows, q)
            idx = lookup[columns(rows)]
            record = entry['normalizations'][idx]
            assert record['state'] == idx and record['q'] == q
            assert path == [graph['states'][i] for i in record['path']]
            assert verifier.path_valid(record['path'], idx, lookup[verifier.canonical(4,4,q)], graph, q, 0)
            receiver = sites.index(0)
            changed = next(decode(s)[receiver] for s in path if decode(s)[receiver] != rows[receiver])
            assert changed == 1 << labels.index(retained)
            endpoints.append(path[-1])
        assert endpoints[0] == endpoints[1]
        trials += 1
    return trials


def detour(start, retained):
    # Reverse the stock first receiver loss while retaining exact cover and endpoint.
    q = 2
    wrong = (start[0] ^ (1 << retained), *start[1:])
    assert covers(wrong)[0].bit_count() > q
    for i, x in product(range(1, 4), PALETTE):
        edit = list(start)
        edit[i] ^= 1 << x
        edit = tuple(edit)
        if not all(edit) or covers(edit)[0].bit_count() != q:
            continue
        reverse = (wrong[0], *edit[1:])
        if covers(reverse)[0].bit_count() == q:
            path = [columns(start), columns(edit)] + producer.normalize(columns(reverse), 4, 4, q)
            audit(path, start, q)
            return dict(other_site=i, toggled_label=x, edits_to_reverse_first_loss=2)
    raise AssertionError('no single outside edit enables the wrong receiver loss')


if __name__ == '__main__':
    # Rows are D,A,B,C. Bits 1,2,4,8 denote labels a,b,c,d.
    left, right = (3,9,6,4), (3,5,10,4)
    # One external singleton flips, sacrificing the matched c and d multiplicities.
    single_left, single_right = (3,5,10,8), right
    assert covers(left) == (5,) and covers(right) == (6,)
    assert covers(single_left) == (9,)
    print(json.dumps(dict(archive_identity_indices=[archive()[1][columns(rows)] for rows in (left,right,single_left)], census=census(), matched_presentations=run_pair(left,right),
                          one_site_presentations=run_pair(single_left,single_right),
                          endpoint_detours=[detour(left,0), detour(right,1)]),
                     indent=2, sort_keys=True))
