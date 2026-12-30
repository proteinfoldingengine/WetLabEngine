"""Batch 36. Finite controls for the new palette bound, separate from v16.54.
Run python anchors36.py with assertions enabled. Letters are label names.
"""
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
import json

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


@lru_cache(maxsize=20000)
def covers(rows):
    names = sorted(frozenset().union(*rows))
    for size in range(1, len(rows)+1):
        good = [frozenset(h) for h in combinations(names, size)
                if all(r.intersection(h) for r in rows)]
        if good:
            return good
    raise AssertionError("Empty row")


def tau(rows):
    return len(covers(rows)[0])


def pack(rows):
    for n in range(len(rows), 0, -1):
        for group in combinations(range(len(rows)), n):
            sets = [rows[i] for i in group]
            if len(frozenset().union(*sets)) == sum(map(len, sets)):
                return list(group)
    raise AssertionError("Empty family")


def gap(rows):
    q = tau(rows)
    nu = len(pack(rows))
    active = len(frozenset().union(*rows))
    deficit = sum(map(len, rows)) - len(rows) + q - active
    assert 2 * (q - nu) <= deficit
    return deficit


def route(rows, palette, q):
    """Check the whole path from one compact tuple to the common q-1 form."""
    floors = list(map(len, rows))
    dest = sorted(range(len(rows)), key=lambda i: (floors[i], i))[:q-1]
    guard = pack(rows)[:q-1]
    assert len(guard) == q-1 and tau(rows) == q
    moves = list(zip(sorted(set(guard)-set(dest)), sorted(set(dest)-set(guard))))
    source = {j:i for i,j in moves}
    final = [palette] * len(rows)
    names = sorted(palette)
    images = {}
    for j in dest:
        i = source.get(j, j)
        n = floors[j]
        assert floors[i] >= n
        final[j] = frozenset(names[:n])
        images.update(zip(sorted(rows[i])[:n], names[:n]))
        del names[:n]
    images.update(zip(sorted(palette - set(images)), names))
    assert set(images.values()) == set(palette)
    state = list(rows)
    steps = 0

    def replace(target, high):
        nonlocal steps
        for adding in (True, False):
            for i, goal in enumerate(target):
                edits = goal - state[i] if adding else state[i] - goal
                for x in sorted(edits):
                    state[i] = state[i] ^ {x}
                    assert state[i] <= palette and len(state[i]) >= floors[i]
                    assert q-1 <= tau(tuple(state)) <= high
                    steps += 1
        assert state == target

    seen = {x:x for x in palette}
    for x in sorted(palette):
        left, right = seen[x], images[x]
        if left == right:
            continue
        swap = {left:right, right:left}
        replace([frozenset(swap.get(t,t) for t in r) for r in state], q)
        assert tau(tuple(state)) == q
        seen = {t:swap.get(u,u) for t,u in seen.items()}
    assert seen == images
    replace([s if i in guard else palette for i,s in enumerate(state)], q)
    assert tau(tuple(state)) == q-1
    for i,j in moves:
        nxt = state.copy()
        nxt[j] = state[i]
        replace(nxt, q-1)
        nxt = state.copy()
        nxt[i] = palette
        replace(nxt, q-1)
    replace(final, q-1)
    assert tau(tuple(state)) == q-1
    return steps


def test(code, k):
    rows = tuple(map(frozenset, code.split()))
    palette = frozenset("abcdefghijklmnopqrstuvwxyz"[:k])
    assert frozenset().union(*rows) <= palette
    q = tau(rows)
    cap = sum(map(len, rows)) - len(rows) + q
    goal = min(k, cap)
    ends = set()
    nmarks = 0

    def split(current, marks):
        used = frozenset().union(*current)
        assert all(x in r for x,r in zip(marks, current))
        assert tau(current) == q
        if len(used) == goal:
            ends.add(current)
            return
        # Unused names are interchangeable. Try every row and source.
        y = min(palette - used)
        choices = 0
        for i,row in enumerate(current):
            for x in sorted(row - {marks[i]}):
                if sum(x in r for r in current) < 2:
                    continue
                choices += 1
                bridge = current[:i] + (row | {y},) + current[i+1:]
                assert tau(bridge) == q
                split(current[:i] + (bridge[i] - {x},) + current[i+1:], marks)
        assert choices

    for h in covers(rows):
        for marks in product(*(sorted(row & h) for row in rows)):
            assert frozenset(marks) == h
            nmarks += 1
            split(rows, marks)
    assert ends and all(gap(r) == cap-goal for r in ends)
    nus = sorted(set(len(pack(r)) for r in ends))
    if k >= cap - 1:
        assert nus == [q]
    if k >= cap - 3:
        assert min(nus) >= q - 1
    # Check a full alignment and guard route for the first eligible endpoint
    # in a fixed lexical order. Other endpoints above are packing checks.
    ordered = sorted(ends, key=lambda rs: tuple(sorted(r) for r in rs))
    cost = next((route(r, palette, q) for r in ordered if len(pack(r)) >= q-1), None)
    return dict(rows=code, k=k, q=q, marked_choices=nmarks, compact_ends=len(ends),
                unused_at_end=k-goal, excess=cap-goal, packing_numbers=nus,
                one_guarded_route_steps=cost)


def main():
    # Every unordered four-row family on four labels, including repeats.
    supports = [frozenset(s) for d in range(1, 5) for s in combinations("abcd", d)]
    cases = list(combinations_with_replacement(supports, 4))
    tight = sum(gap(s) == 2*(tau(s)-len(pack(s))) for s in cases)
    checks = [test("ab bc ac d", k) for k in (4, 5, 7)]
    checks += [test("ab bc ac de ef df", k) for k in (6, 7, 8, 9)]
    checks += [test("abg bc ac de ef df", 8), test("ab bc cd de ef fg", 7)]
    assert checks[0]["packing_numbers"] == [2]
    assert checks[3]["packing_numbers"] == [2]
    assert checks[4]["packing_numbers"] == [3]
    # The double triangle lacks a three-row packing at the start, yet two
    # primitive steps reach one. This initial test does not prove a barrier.
    escape = [tuple(map(frozenset, (head + " bc ac de ef df").split()))
              for head in ("ab", "abd", "ad")]
    trace = [[tau(r), len(pack(r))] for r in escape]
    assert trace == [[4, 2], [3, 2], [3, 3]]
    print(json.dumps(dict(four_row_families=len(cases), equality_cases=tight,
                          examples=checks, escape_tau_and_packing=trace), indent=2))


if __name__ == "__main__":
    main()
