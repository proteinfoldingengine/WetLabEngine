"""Batch 31. Finite diagnostics of A11.X2–X5, separate from the October proofs.
Run python3 anchors31.py with assertions enabled. No external input or packages.
"""
from functools import lru_cache
from itertools import combinations, permutations
import json

if not __debug__:
    raise RuntimeError("Keep assertions enabled")


@lru_cache(None)
def candidates(palette):
    return tuple(frozenset(h) for n in range(len(palette)+1)
                 for h in combinations(sorted(palette), n))


def tau(rows):
    return len(next(h for h in candidates(frozenset().union(*rows))
                    if all(h & r for r in rows)))


class Path:
    """Union bridges at labelled positions, checking every single incidence."""

    def __init__(self, rows, floors, allowed):
        self.rows = [set(r) for r in rows]
        self.palette = set().union(*rows)
        self.floors = floors
        self.allowed = allowed
        self.levels = []
        self.check()

    def check(self):
        assert len(self.rows) == len(self.floors)
        assert all(r <= self.palette and len(r) >= a >= 1
                   for r, a in zip(self.rows, self.floors))
        self.levels.append(tau(self.rows))
        assert self.levels[-1] in self.allowed

    def put(self, i, target):
        r = self.rows[i]
        for x in sorted(target-r):
            r.add(x)
            self.check()
        for x in sorted(r-target):
            r.remove(x)
            self.check()
        assert r == target


def singleton():
    # Every ordered anchor injection and unused replacement for m=2,3, k=m+2.
    count = 0
    for m in (2, 3):
        p = set(range(m+2))
        for labels in permutations(sorted(p), m):
            g = p-set(labels)
            for i, old in enumerate(labels):
                for new in sorted(g):
                    h = (g-{new}) | {old}
                    a = Path([{x} for x in labels]+[g, g], [1]*m+[2, 2], {m+1, m+2})
                    a.put(-1, h)
                    a.put(i, {old, new})
                    # At the union, dropping either guard admits an m-cover.
                    for j in (m, m+1):
                        assert tau(a.rows[:j]+a.rows[j+1:]) == m
                    a.put(i, {new})
                    a.put(-2, h)
                    assert len(a.levels) == 7 and a.rows[-2:] == [h, h]
                    assert set().union(*a.rows[:m]) == p-h
                    count += 1
    return dict(exchanges=count, moves_each=6, failed_single_guard_controls=2*count)


def residual():
    # q=5. Normalization can exceed q, even before using palette symmetry.
    p, r = set(range(6)), set(range(2, 6))
    rows = [{0, 2}, {1}, {2}, {3}, {4}, {5}, {0, 2, 3}, p-{5}]
    a = Path(rows, [1]*6+[3, 5], {5, 6})
    a.put(0, {0})
    a.put(6, r)
    a.put(7, p)
    assert a.levels[0] == 5 and set(a.levels[1:]) == {6}
    g = tau(a.rows[2:7])
    assert g == 4
    for i in range(2, 7):
        for x in sorted(r-a.rows[i]):
            a.put(i, a.rows[i] | {x})
            before, g = g, tau(a.rows[2:7])
            assert 0 <= before-g <= 1 and a.levels[-1] == 2+g
            if g == 3:
                return dict(full_levels=a.levels, residual_stop=g)
    raise AssertionError("Skipped residual target")


def pair():
    # All subsets of the 14 other singleton/pair supports on five labels.
    # Use tight original floors. Lowering a nonanchor floor only adds capacity.
    p, t = set(range(5)), {0, 1}
    r = p-t
    pool = [set(h) for h in candidates(frozenset(p)) if 1 <= len(h) <= 2 and h != t]
    excess = []
    for mask in range(1 << len(pool)):
        other = [s for j, s in enumerate(pool) if (mask >> j) & 1]
        if tau([t]+other) == 4:
            assert tau([s for s in other if s <= r]) in {2, 3}
            excess.append(sum(len(r)-len(s) for s in other)-len(r))
    assert min(excess) >= 1

    # All pairs on five labels. Transfer via an existing slot, then restore it.
    rows = [t]+[r-{x} for x in sorted(r)]+[{x, y} for x in sorted(t) for y in sorted(r)]
    a = Path(rows, [2]*len(rows), {3, 4})
    assert a.levels[0] == 4
    for i in range(4, len(rows)):
        a.put(i, r)
    # Removing the old owner before assigning the new one would allow a two-cover.
    assert tau([t, r]+a.rows[2:]) == 2
    for old, new, x in [(1, 4, 2), (2, 1, 3), (4, 2, 2)]:
        assert x not in a.rows[old] and x in a.rows[new]
        a.put(new, a.rows[new]-{x})
        a.put(old, a.rows[old] | {x})
    for i in range(4, len(rows)):
        a.put(i, rows[i])
    assert a.rows == [t, rows[2], rows[1]]+rows[3:] and a.levels[-1] == 4
    return dict(families=1 << len(pool), exact_four=len(excess), min_slack=min(excess),
                buffered_path_moves=len(a.levels)-1, premature_release_level=2)


def triple():
    # Actual exact-four saturated endpoints. Each residual bin owns one label.
    # Check all permutations, reusing the same three reserves at every swap.
    paths = swaps = omissions = 0
    for n in (2, 3, 4):
        t, r = set(range(3)), set(range(3, n+3))
        reserves = [(r-{x, y}) | (t-{u})
                    for x, y in combinations(sorted(r), 2) for u in sorted(t)]
        start = [t]+[r-{x} for x in sorted(r)]+reserves
        floors = list(map(len, start))
        assert sum(n-a for a in floors[1:]) == n
        assert tau([s for s in start if s <= r]) == 2
        for goal in permutations(sorted(r)):
            a = Path(start, floors, {3, 4})
            assert a.levels[0] == 4
            for j in range(n+1, len(start)):
                a.put(j, r)
            owners = sorted(r)
            for i, x in enumerate(goal):
                if owners[i] == x:
                    continue
                j, y = owners.index(x), owners[i]
                assert j > i and owners[j] != goal[j]
                mark = len(a.levels)
                assert a.levels[-1] == 3
                for u in sorted(t):
                    a.put(n+1+u, (r-{x, y}) | (t-{u}))
                a.put(i+1, r)
                a.put(j+1, r)
                # With both labels ownerless, leave any one reserve unprepared.
                for u in sorted(t):
                    bad = a.rows.copy()
                    bad[n+1+u] = r
                    assert all({u, x} & s for s in bad) and tau(bad) == 2
                    omissions += 1
                a.put(i+1, r-{x})
                a.put(j+1, r-{y})
                for u in sorted(t):
                    a.put(n+1+u, r)
                owners[i], owners[j] = x, y
                assert len(a.levels)-mark == 28 and a.levels[-1] == 3
                assert a.rows == [t]+[r-{z} for z in owners]+[r]*len(reserves)
                swaps += 1
            for j in range(n+1, len(start)):
                a.put(j, start[j])
            assert a.rows == [t]+[r-{x} for x in goal]+reserves and a.levels[-1] == 4
            paths += 1

    # X4 §9 and X5 §8. Failure of this preparation only.
    p = set(range(6))
    rows = list(map(set, combinations(sorted(p), 3)))
    assert tau(rows) == 4
    for t in rows:
        avoiding = [s for s in rows if not s & t]
        assert avoiding == [p-t] and tau(avoiding) == 1
        assert tau([t]+[p-t]*19) == 2
    return dict(saturated_paths=paths, swaps=swaps, moves_per_swap=28,
                failed_reserve_controls=omissions, failed_triple_anchors=len(rows))


if __name__ == "__main__":
    print(json.dumps(dict(X2=singleton(), X3=residual(), X4=pair(), X5=triple()),
                     indent=2, sort_keys=True))
