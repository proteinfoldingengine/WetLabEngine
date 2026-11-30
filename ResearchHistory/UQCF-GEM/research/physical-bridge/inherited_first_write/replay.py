"""Run from any directory with the sibling archived worker present."""
from collections import Counter
from functools import lru_cache
from itertools import permutations, product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] /
                       "one_loss_remote_receiver_geometry" / "normalizer"))
import producer
import verifier

LEAF = ()
BINARY = (LEAF, LEAF)


@lru_cache(None)
def native(tree, columns):
    k = len(columns)
    start = list(columns)
    target = verifier.profile_check(tree, k, start)
    path = producer.normalize(start, tree, k, target)
    _, _, end = verifier.model(tree, target, k)
    verifier.path_check(tree, k, target, path, start, end)
    edits = []
    for left, right in zip(path, path[1:]):
        [(j, bit)] = [(j, a ^ b) for j, (a, b) in enumerate(zip(left, right)) if a != b]
        edits.append((bit.bit_length() - 1, j, 1 if right[j] & bit else -1))
    return tuple(edits), target[0]


def outcomes(rows, k, tree, check_prefix=False):
    n = len(rows)
    full = (1 << k) - 1
    _, parents, _ = verifier.topology(tree)
    deficits = {(s, j, 1) for s, row in enumerate(rows) for j in range(k)
                if not row & (1 << j)}
    counts = Counter()
    prefix_checks = 0
    for sites in permutations(range(n)):
        if rows[sites[0]] != full or any(rows[sites[v]] & ~rows[sites[p]]
                                         for v, p in parents.items()):
            continue
        masks = [sum(1 << v for v, s in enumerate(sites) if rows[s] & (1 << j))
                 for j in range(k)]
        for labels in permutations(range(k)):
            edits, cover = native(tree, tuple(masks[j] for j in labels))
            def physical(edit):
                s, j, sign = edit
                return sites[s], labels[j], sign
            counts[physical(edits[0]) if edits else None] += 1
            if check_prefix and cover == 1:
                prefix = edits[:len(deficits)]
                assert {physical(e) for e in prefix} == deficits
                prefix_checks += 1
    return counts, prefix_checks


def census(n, k):
    full = (1 << k) - 1
    tree = (LEAF,) * (n - 1)
    summary = Counter()
    forced = {}
    for rows in product(range(1, full + 1), repeat=n):
        if full not in rows:
            continue
        counts, checks = outcomes(rows, k, tree, True)
        summary.update(states=1, presentations=sum(counts.values()), rank_one_prefix_checks=checks)
        if len(counts) == 1:
            event = next(iter(counts))
            if event is None:
                summary['unanimous_stop'] += 1
            else:
                forced[rows] = event
        holes = sum(k - row.bit_count() for row in rows)
        if holes == 1:
            s = next(i for i, row in enumerate(rows) if row != full)
            j = (full ^ rows[s]).bit_length() - 1
            assert set(counts) == {(s, j, 1)}
            summary['single_deficit'] += 1
        if holes == 0:
            assert set(counts) == {(s,j,-1) for s in range(n) for j in range(k)}
    summary['forced_first'] = len(forced)
    summary['forced_second'] = summary['different_site_second'] = 0
    for rows, (s, j, _) in forced.items():
        after = list(rows)
        after[s] ^= 1 << j
        second = forced.get(tuple(after))
        if second:
            summary['forced_second'] += 1
            summary['different_site_second'] += int(second[0] != s)
    return dict(summary)


def boundary(k):
    # Site and label permutations act transitively on single-deficit preparations.
    full = (1 << k) - 1
    rows = (full ^ 1,) + (full,) * 4
    result = {}
    for name, tree in [('star', (LEAF,)*4), ('binary_left',(BINARY,LEAF)),
                       ('binary_right',(LEAF,BINARY))]:
        counts, _ = outcomes(rows,k,tree)
        result[name] = {'presentations':sum(counts.values()),
                        'predicted_gain':counts[(0,0,1)],
                        'other_gains':sum(v for e,v in counts.items() if e and e[2]==1 and e!=(0,0,1)),
                        'losses':sum(v for e,v in counts.items() if e and e[2]==-1),
                        'stop':counts[None]}
    return result


if __name__ == '__main__':
    result = {'census':{f'{n}x{k}':census(n,k) for n in (3,4) for k in (2,3)},
              'five_site_boundary':{k:boundary(k) for k in (2,3)}}
    print(json.dumps(result, indent=2, sort_keys=True))
