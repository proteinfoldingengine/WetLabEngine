"""Coordinator checks of two examples in the Batch 35 review, after review.

Run with Python 3.10+ and assertions enabled. No input files or dependencies.
Bits 1, 2 and 4 stand for labels a, b and c. The fixed root has mask 7.
"""
from collections import Counter
from itertools import product

if not __debug__:
    raise RuntimeError("Run without -O so checks are enabled")


def subsets(p):
    return [q for q in range(1, 8) if q & p == q]


def triangle():
    # Keep labels fixed. Sort within forks and then sort the branches.
    start = ((1, 2), (2, 4), (1, 4))

    def canonical(forks):
        return sorted(tuple(sorted(pair)) for pair in forks)

    matches = Counter()
    for flags in product([0, 1], repeat=3):
        forks = tuple(pair[::-1] if flip else pair for pair, flip in zip(start, flags))
        assert canonical(forks) == canonical(start)
        matches[sum(x == y for x, y in zip(sum(start, ()), sum(forks, ())))] += 1
    assert matches == {6: 1, 4: 3, 2: 3, 0: 1}

    # Every exact fork has two nonempty, disjoint leaves. Enumerate their
    # parent palettes too. A root cover of size two excludes a common label.
    valid = 0
    for p in product(range(1, 8), repeat=3):
        if min(x.bit_count() for x in p) < 2 or p[0] & p[1] & p[2]:
            continue
        assert sorted(p) == [3, 5, 6]  # any two labels hit all three
        options = [[(x, y) for x in subsets(v) for y in subsets(v) if not x & y]
                   for v in p]
        for forks in product(*options):
            assert canonical(forks) == canonical(start)
            valid += 1
    assert valid == 48
    print("Triangle: 8 orientations, 48 exact assignments, 1 unordered snapshot")


def classes(pairs, target, allowed):
    # Each pair lists child indices for one binary vertex. Its hit number
    # is 1 for intersecting child masks, 2 otherwise. Parent precedes child.
    vertices = 1 + 2 * len(pairs)
    parents = {v: i for i, kids in enumerate(pairs) for v in kids}
    assert len(parents) == vertices - 1 and all(i < v for v, i in parents.items())
    states, exact = set(), set()

    def visit(s):
        if len(s) < vertices:
            for mask in subsets(s[parents[len(s)]]):
                visit(s + (mask,))
            return
        wrong = {i for i, (a, b) in enumerate(pairs)
                 if (1 if s[a] & s[b] else 2) != target[i]}
        if wrong <= {allowed}:
            states.add(s)
            if not wrong:
                exact.add(s)

    visit((7,))
    n = len(exact)
    groups = []
    while exact:
        stack = [exact.pop()]
        states.remove(stack[0])
        size = 1
        while stack:
            s = stack.pop()
            for i in range(1, vertices):
                for bit in (1, 2, 4):
                    neighbor = s[:i] + (s[i] ^ bit,) + s[i + 1:]
                    if neighbor in states:
                        states.remove(neighbor)
                        stack.append(neighbor)
                        if neighbor in exact:
                            size += 1
                            exact.remove(neighbor)
        groups.append(size)
    return n, sorted(groups)


if __name__ == "__main__":
    triangle()
    chain = classes([(1, 6), (2, 5), (3, 4)], [2, 1, 2], 2)
    blocked = classes([(1, 8), (2, 3), (4, 5), (6, 7)], [2, 1, 2, 2], 2)
    print("Four leaves, exact endpoints and group sizes:", chain)
    print("Five leaves, exact endpoints and group sizes:", blocked)
    assert len(chain[1]) == 1 and len(blocked[1]) == 6
