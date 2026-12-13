"""Combinatorial classification and physical-row reconstruction, independent of the worker."""
from collections import Counter
from itertools import combinations, permutations, product
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CHILDREN = {0: (1, 2, 5), 2: (3, 4), 5: (6, 7, 8)}
PARENT = {c: v for v, cs in CHILDREN.items() for c in cs}


def initial(k, remote):
    return (frozenset(range(k)), *map(frozenset, [[remote], [0, 1], [0], [0], [3, 4], [3], [3], [4]]))


def profile(rows):
    assert all(rows) and all(rows[c] <= rows[p] for c, p in PARENT.items())
    def minimum_cover(children):
        return next(n for n in range(1, len(children) + 1)
                    if any(all(rows[c].intersection(J) for c in children) for J in combinations(rows[0], n)))
    return tuple(minimum_cover(ch) for ch in CHILDREN.values())


def apply(rows, site, label, add):
    assert (label not in rows[site]) == add and site in PARENT
    out = list(rows)
    out[site] = rows[site] ^ {label}
    return tuple(out)


def sole_contraction(rows):
    options = []
    for site in PARENT:
        for label in rows[site]:
            try:
                ok = profile(apply(rows, site, label, False)) == (3, 1, 2)
            except AssertionError:
                ok = False
            if ok:
                options.append([site, label])
    return options


def joint(states):
    word = []
    for rows in states:
        observation = rows[:2] + rows[3:]
        if not word or word[-1] != observation:
            word.append(observation)
    return word


def audit(record, source, k=5, remote=2):
    start = initial(k, remote)
    states = [start]
    for e in bytes.fromhex(record['edits']):
        label, site = divmod(e // 2, 9)
        states.append(apply(states[-1], site, label, bool(e % 2)))
    cut, ret = record['cut'], record['readd']
    assert cut == record['first_anchor_after'] == 5 and states[cut - 1] == start
    assert sole_contraction(start) == [[2, 1]]
    assert states[cut] == apply(start, 2, 1, False)
    assert [states[cut][v] for v in (6, 7, 8)] == list(map(frozenset, [[3], [3], [4]]))
    guard = states[ret - 1]
    assert guard[1] == {0} and all(guard[v] == {remote} for v in (2, 3, 4))
    assert set(range(k)) - set.union(set(), *guard[1:]) == set(record['vacant'])
    assert record['donor'] == remote
    assert all(1 not in set.union(set(), *s[1:]) for s in states[cut:ret])
    rebuilt = guard
    footprint = (2, *source)
    for i, (v, z, add) in enumerate([(v, 1, True) for v in footprint] +
                                      [(v, remote, False) for v in reversed(footprint)]):
        rebuilt = apply(rebuilt, v, z, add)
        assert rebuilt == states[ret + i]
    assert all(s[v] == {1} for s in states[ret + 5:] for v in (2, 3, 4))
    assert all(sum(abs(a-b) for a,b in zip(profile(s), (3,1,2))) <= 1 for s in states)
    alternate = states[:cut] + [apply(s, 2, 1, True) for s in states[cut+1:ret]] + states[ret+1:]
    assert joint(states) == joint(alternate) and all(1 in s[2] for s in alternate)
    assert all(sum(len(x ^ y) for x,y in zip(a,b)) == 1 for a,b in zip(alternate, alternate[1:]))
    assert all(sum(abs(a-b) for a,b in zip(profile(s), (3,1,2))) <= 1 for s in alternate)
    if 'alternatives' in record:
        expected = []
        for child in CHILDREN[0]:
            for z in sorted(guard[child]):
                region = (child, *CHILDREN.get(child, ()))
                expected.append([child, z, [v for v in region if z in guard[v]]])
        assert expected == record['alternatives']
        assert [sorted(row) for row in guard] == record['guard_rows']
        word = []
        for s in states:
            if not word or sorted(s[3]) != word[-1]:
                word.append(sorted(s[3]))
        assert word == record['tip3_word']
    return states


def run():
    doc = json.loads((ROOT/'paths.json').read_bytes())
    flags = bytes.fromhex(doc['flags'])
    positives = {r['case']: r for r in doc['positives']}
    assert len(positives) == len(doc['positives'])
    totals = Counter()
    reached = set()
    domain = product(permutations((1,2,5)), permutations((3,4)), permutations((6,7,8)), permutations(range(5)))
    for n, (outer, source, anchor, pal) in enumerate(domain):
        pre = outer.index(2) < outer.index(5) and pal.index(0) < pal.index(1)
        offset = sum(2 if v == 5 else 1 for v in outer[:outer.index(2)])
        keep = pal[offset] == 1
        assert flags[n] == int(pre) + 2*int(keep)
        if pre and keep:
            assert outer == (1,2,5) and pal[:2] == (0,1)
            audit(positives[n], source)
            reached.add(n)
        totals[flags[n]] += 1
    assert n + 1 == len(flags) == 8640 and reached == set(positives)
    ref, first, second = doc['reference_and_pair']
    audit(ref, (3,4))
    left = audit(first, (3,4), 6, 2)
    right = audit(second, (3,4), 6, 5)
    assert [i for i in range(9) if left[0][i] != right[0][i]] == [1]
    assert left[-1] == right[-1] and first['tip3_word'] != second['tip3_word']
    assert [first['vacant'],second['vacant']] == [[1,5],[1,2]]
    different = [[i for i in (2,3,4) if a[i]!=b[i]] for a,b in zip(left,right)]
    assert len(left) == len(right) and all(different[i] == [2,3,4] for i in (17,18,19,20))
    # Two-leaf counterexamples if either root-boundary hypothesis is removed.
    rank = lambda a,b: 1 if a & b else 2
    shared_donor = [rank({0},{0}), rank({0,1},{0}), rank({1},{0})]
    occupied_destination = [rank({0},{1}), rank({0,1},{1}), rank({1},{1})]
    assert shared_donor == [1,1,2] and occupied_destination == [2,1,1]
    return dict(preanchor=totals[1]+totals[3], retained=totals[3], all_presentations=sum(totals.values()),
                exact_alternatives=ref['alternatives'], positives_checked=len(reached),
                sole_initial_exact_contraction=sole_contraction(left[0]),
                remote_intervention_initial_difference=[1], remote_guard_donors=[2,5],
                guard_frame=first['readd']-1, paired_common_endpoint=True,
                shared_donor_control=shared_donor, occupied_destination_control=occupied_destination)


if __name__ == '__main__':
    print(json.dumps(run(),sort_keys=True,separators=(',',':')))
