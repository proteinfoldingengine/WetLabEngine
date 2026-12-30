"""Finite archive diagnostics for Batch 30. Python 3.10+, no dependencies.
Roles and labels here are zero based. Keep assertions enabled.
"""
from collections import Counter
from itertools import combinations
from math import comb
import json

if not __debug__:
    raise RuntimeError("Run without -O")


def sets(p, k):
    return map(frozenset, combinations(sorted(p), k))


def window(c, i):
    return frozenset(c[(i+j) % len(c)] for j in range(4))


def covers(rows, v, k):
    return {s for s in sets(range(v), k) if all(s & r for r in rows)}


def gaps(row, c):
    occupied = [i for i, r in enumerate(c) if r in row]
    if not occupied:
        return len(c)
    ends = occupied[1:] + [occupied[0]+len(c)]
    return sum(max(0, b-a-4) for a, b in zip(occupied, ends))


def windows(rows, c):
    n = len(c)
    misses = Counter()
    for r in rows:
        bad = [i for i in range(n) if not r & window(c, i)]
        assert len(bad) == gaps(r, c)
        misses.update(bad)
    good = set(range(n)) - misses.keys()
    pairs = sorted(i for i in good if (i+1) % n in good)
    gamma = sum(misses.values())
    assert gamma >= (n+1)//2 or pairs
    return dict(gamma=gamma, bad_starts=sorted(misses), adjacent=pairs)


def boundary(overlap):
    c = list(range(8))
    p = frozenset(c)
    omitted = list(sets(p, 3))
    if overlap:
        w, z = window(c, 0), window(c, 1)
        omitted.extend((w, z, w | z))
    else:
        omitted.extend(window(c, i) for i in range(0, 8, 2))
    rows = [p-t for t in omitted]
    data = windows(rows, c)
    h = covers(rows, 8, 4)
    assert not covers(rows, 8, 3)
    common = sum(frozenset((x+1) % 8 for x in s) in h for s in h)
    assert data["gamma"] == 4
    assert (len(data["adjacent"]), len(h), common) == (
        (5, 65, 61) if overlap else (0, 66, 62))
    return dict(data, covers=len(h), compatible=common)


def walk(v, masks, cycles, fixed):
    """Track exactly how many roots each candidate misses after each toggle."""
    p = frozenset(range(v))
    owner = list(range(v))
    rows = list(masks)
    start = rows[:]
    sizes = (2, 3, 4)
    misses = {k: Counter() for k in sizes}

    def adjust(row, sign):
        for k in sizes:
            for candidate in sets(p-row, k):
                misses[k][candidate] += sign
                assert misses[k][candidate] >= 0
                if not misses[k][candidate]:
                    del misses[k][candidate]

    for r in rows:
        adjust(r, 1)
    initial = covers(rows, v, 4)
    rho = min(misses[2].values())
    assert initial and not covers(rows, v, 3)
    trace = []
    hist = Counter()
    counts = []
    if not fixed:
        available = [initial]
        quads = set(sets(p, 4))
    edits = 0
    for c in cycles:
        test = windows(masks, c)
        rotation = dict(zip(c, c[1:]+c[:1]))
        before = rows[:]
        if fixed:
            chosen = window(c, test["adjacent"][0])
            keep = frozenset(x for x in p if owner[x] in chosen)
            assert len(keep) == 4 and all(r & keep for r in rows)
        owner = [rotation.get(i, i) for i in owner]
        goal = [frozenset(x for x in p if owner[x] in r) for r in masks]
        prior = edits
        for i, (old, new) in enumerate(zip(before, goal)):
            for x in sorted(new-old)+sorted(old-new):
                adjust(rows[i], -1)
                rows[i] ^= {x}
                adjust(rows[i], 1)
                edits += 1
                assert len(rows[i]) >= len(start[i])
                assert rows[i] >= old or rows[i] >= new
                assert len(misses[2]) == comb(v, 2)
                if fixed:
                    assert keep & rows[i]
                total = comb(v, 4)-len(misses[4])
                assert total > 0
                counts.append(total)
                if not fixed:
                    available.append(quads - misses[4].keys())
                hist[3 if len(misses[3]) < comb(v, 3) else 4] += 1
        assert rows == goal
        trace.append(dict(test, edits=edits-prior,
                          changed=sum(x != y for x, y in zip(before, goal))))
    end = covers(rows, v, 4)
    assert not covers(rows, v, 3)
    assert edits == sum(len(a ^ b) for a, b in zip(start, rows))
    assert len(end) == len(initial)
    assert rows == [frozenset(x for x in p if owner[x] in r) for r in masks]
    if fixed:
        assert [edits, len(initial), rho] == [2928, 900, 14]
        assert all(t["gamma"] == 0 and t["edits"] == 1464 for t in trace)
        assert all(a != b for a, b in zip(start, rows))
        assert [{x % 4 for x in r} for r in rows[-2:]] == [{3}, {1}]
        union = [a | b for a, b in zip(start, rows)]
        assert all(r & {0, 2} for r in union) and not covers(union, v, 1)
    else:
        assert not initial & end and len(initial) == 12
        overlap = Counter(len(a & b) for a in initial for b in end)
        assert overlap == {1:96, 2:48}
        assert (edits, min(counts), max(counts)) == (1392, 12, 138)
        assert hist == {3:396, 4:996}
        # Find the longest prefix with a single cover and earliest such suffix.
        first_loss, last_absence = max(
            (next(i for i,h in enumerate(available) if s not in h), sorted(s))
            for s in initial), min(
            (max(i for i,h in enumerate(available) if s not in h), sorted(s))
            for s in end)
        assert first_loss[0] > last_absence[0]+1
        trace[0].update(endpoint_label_intersections=overlap, prefix=first_loss[1], through=first_loss[0]-1,
                        suffix=last_absence[1], beginning=last_absence[0]+1)
    return dict(roots=len(rows), rho=rho, owner=owner, edits=edits,
                covers_each_endpoint=len(initial), common=len(initial & end),
                post_edit_covers=[min(counts), max(counts)], post_edit_tau=hist,
                cycles=trace)


def typed_counts():
    """One S and three R before AND after a role permutation."""
    tests = 0
    for p in range(1, 9):
        for n in range(3, 11):
            v = p+n
            typed = [t for t in sets(range(v), 4) if sum(x < p for x in t) == 1]
            passing = []
            for k in range(min(p, n)+1):
                # A canonical permutation per crossing count, not every bijection.
                pi = list(range(v))
                for x in range(k):
                    pi[x], pi[p+x] = p+x, x
                count = sum(sum(pi[x] < p for x in t) == 1 for t in typed)
                assert count == (p-k)*comb(n-k, 3) + k*k*comb(n-k, 2)
                passing.append(count)
                tests += 1
            assert (min(passing) > 0) == (n >= p+2)
    return dict(cases=tests, p3_full_exchange=[
        dict(n=n, eligible=3*comb(n, 3), compatible=9*comb(n-3, 2))
        for n in (4, 5, 6)])


def controls():
    p = frozenset(range(16))
    masks = [p-t for t in sets(p, 3)]
    masks += [frozenset(range(a, 16, 4)) for a in (0, 2)]
    x46 = walk(16, masks, [list(range(8)), list(range(8, 16))], True)
    p = frozenset(range(12))
    h = {window(list(range(a, a+6)), i) for a in (0, 6) for i in range(6)}
    masks = [p-t for t in sets(p, 4) if t not in h]
    relay = walk(12, masks, [[0, 6, 2, 8, 4, 10]], False)
    return dict(X43C=typed_counts(), X46=x46, alternating=boundary(False), overlap=boundary(True),
                X45_changed_destination=relay)


if __name__ == "__main__":
    print(json.dumps(controls(), indent=2, sort_keys=True))
