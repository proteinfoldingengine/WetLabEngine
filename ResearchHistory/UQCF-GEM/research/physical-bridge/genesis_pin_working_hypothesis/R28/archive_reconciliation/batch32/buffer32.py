"""Batch 32 diagnostics. Python 3.12, no dependencies. Slots are zero-based.
O1 and B2 use archived mechanisms. The five-block R3 comparison is a new control.
"""
import json
from itertools import combinations, permutations, product

if not __debug__:
    raise RuntimeError("Keep assertions enabled")


def subsets(p, lo, hi):
    for n in range(lo, hi+1):
        yield from map(set, combinations(sorted(p), n))


def tau(rows):
    # Every cover must select a label from the shortest remaining root.
    if not rows:
        return 0
    return 1+min(tau([r for r in rows if x not in r]) for x in min(rows, key=len))


def path(a, c, floors, steps, q):
    rows = [set(r) for r in a]
    levels = [tau(rows)]
    assert levels[0] == q and all(len(r) >= f >= 1 for r, f in zip(rows, floors))
    for i, target in steps:
        root = rows[i]
        for x in sorted(target-root) + sorted(root-target):
            root ^= {x}
            assert len(root) >= floors[i]
            levels.append(tau(rows))
        assert root == target
    assert rows == c and levels[-1] == q and set(levels) <= {q-1, q}
    return len(levels)-1


def one_overlap():
    # q=3. All ordered disjoint triples on four labels. I=(0,1), J=(0,2).
    roots = list(subsets(set(range(4)), 1, 2))
    ends = [list(a) for a in product(roots, repeat=3) if tau(a) == 3]
    weak = 0
    for a, c in product(ends, repeat=2):
        exclusive = [a[1], c[2]]
        weak += tau(exclusive) == 1
        assert tau(exclusive+[a[0] | c[0]]) >= 2
        floors = [min(len(s), len(t)) for s, t in zip(a, c)]
        path(a, c, floors, [(i, c[i]) for i in (2, 0, 1)], 3)
    return dict(endpoint_pairs=len(ends)**2, exclusive_roots_insufficient=weak)


def blocks(count, h):
    return [set(range(i*h, (i+1)*h)) for i in range(count)]


def cycle():
    # Row 883, h=3. I=(0,1,2), J=(0,1,3). E occupies slot 4.
    x, y, z, w = blocks(4, 3)
    p, e = x | y | z | w, {0, 3, 4}
    a, c = [x, y, z, w, e], [y, x, w, z, e]
    assert tau(a) == tau(c) == 4
    assert tau([x | y, x | y, z, z, e]) == 2
    # F0=(z,z) omits the old buffer. Retain only disjoint old/new misses.
    obligations = {}
    for h in subsets(p, 0, 2):
        if h & z:
            old = {i for i in (0, 1) if not h & a[i]}
            new = {i for i in (0, 1) if not h & c[i]}
            if not old & new:
                assert len(old) == len(new) == 1
                obligations[frozenset(h)] = (new.pop(), old.pop())
    assert p-set().union(*obligations) == w
    assert set(obligations.values()) == {(0, 1), (1, 0)}

    def orders(b):
        # Each order must satisfy every obligation still hitting the buffer.
        required = {edge for h, edge in obligations.items() if h & b}
        allowed = set()
        for i, j in [(0, 1), (1, 0)]:
            first = tau([a[i] | c[i], a[j], z, z, b])
            second = tau([c[i], a[j] | c[j], z, z, b])
            assert (min(first, second) >= 3) == (required <= {(i, j)})
            if min(first, second) >= 3:
                allowed.add((i, j))
        return allowed

    # A replacement missing all previously visible obstructions can expose others.
    old_q = [h for h in obligations if h & e]
    bad = {1, 2, 5}
    assert all(not h & bad for h in old_q)
    assert not orders(e) and not orders(bad)
    counts = [0, 0, 0]
    for b in subsets(p, 3, len(p)):
        valid = orders(b)
        counts[len(valid)] += 1
        assert (len(valid) == 2) == (b == w)
    for i, j in sorted(orders(w)):
        steps = [(4, w), (3, z), (i, c[i]), (j, c[j]), (2, w), (4, e)]
        assert path(a, c, [3]*5, steps, 4) == 36
    return dict(obstructions=len(obligations), visible_before_replacement=len(old_q),
                supports_by_number_of_safe_orders=counts, moves_per_buffered_order=36)


def adaptive(h):
    # New R3 control. Five disjoint h-label blocks. Keep buffer index 0 fixed.
    a = blocks(5, h)
    c = [a[i] for i in (3, 4, 0, 1, 2)]
    p = set().union(*a)

    def pool(rows):
        return p-set().union(*(s for s in subsets(p, 0, 3) if all(s & r for r in rows)))

    fixed = adaptive_only = neither = 0
    for order in permutations((1, 2, 3, 4)):
        state, pools = a.copy(), []
        for i in order:
            state[i] = a[i] | c[i]
            w = pool(state[1:])
            if h == 1:
                # Directly compare every legal buffer to the computed safe pool.
                for b in subsets(p, 1, 5):
                    assert (tau(state[1:]+[b]) >= 4) == (b <= w)
            pools.append(w)
            state[i] = c[i]
        if len(set.intersection(*pools)) >= h:
            fixed += 1
        elif min(map(len, pools)) >= h:
            adaptive_only += 1
        else:
            neither += 1
        if order == (1, 2, 3, 4):
            assert pools == [a[0] | a[1], a[1], a[2], a[2] | a[3]]
            boundary = [c[1], c[2], a[3], a[4]]
            assert pool(boundary) == a[1] | a[2]
            assert tau(boundary+[a[1] | a[2]]) == 4
            steps = [(0, a[1]), (1, c[1]), (2, c[2]), (0, a[2]),
                     (3, c[3]), (4, c[4]), (0, c[0])]
            assert path(a, c, [h]*5, steps, 5) == 14*h
    assert (fixed, adaptive_only, neither) == (18, 2, 4)
    return dict(floor=h, fixed_possible=fixed, adaptive_only=adaptive_only,
                neither=neither, example_moves=14*h)


if __name__ == "__main__":
    print(json.dumps(dict(O1=one_overlap(), B2=cycle(), R3=[adaptive(h) for h in (1, 3)]),
                     indent=2, sort_keys=True))
