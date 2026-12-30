"""One-location barriers. Run with Python 3.10+ and assertions enabled."""
from collections import deque
from functools import lru_cache
from itertools import permutations, product
import json


@lru_cache(None)
def hit(supports):
    """Choose a label from a smallest remaining set, then hit the residual family."""
    if not supports:
        return 0
    first = min(supports, key=int.bit_count)
    return 1 + min(hit(frozenset(s for s in supports if not s & bit))
                   for bit in bits(first))


def bits(x):
    while x:
        yield x & -x
        x &= x - 1


def profile(x, k):
    center = x[k]
    assert all(0 < a < 1 << k for a in x)
    assert all(a & center == a for a in x[k+1:])
    return hit(frozenset(x[:k+1])), hit(frozenset(x[k+1:]))


def witness(k, sides, inside, fixed):
    """Construct paths between the standard lists and two arbitrary permutations."""
    colors = tuple(1 << i for i in range(k))
    full = (1 << k) - 1
    x = list(colors + (full,) + colors)
    trace = [tuple(x)]

    def replace(i, target):
        for bit in bits(target & ~x[i]):
            x[i] |= bit
            trace.append(tuple(x))
        for bit in bits(x[i] & ~target):
            x[i] ^= bit
            trace.append(tuple(x))

    def swap(i, j):
        a, b = x[i], x[j]
        replace(j, a | b)
        replace(i, a | b)
        replace(i, b)
        replace(j, a)

    def inner(target):
        for p, c in enumerate(target, k+1):
            replace(p, x[p] | c)
        for p, c in enumerate(target, k+1):
            replace(p, c)

    for i, b in enumerate(sides):
        a = x[i]
        if a == b:
            continue
        j = x.index(b, i+1, k)
        if fixed:
            inner((a,) * k)
            replace(k, a)
            replace(i, b)
            replace(j, a)
            replace(k, full)
        else:
            swap(i, j)
    if fixed:
        inner(inside)
    else:
        for i, b in enumerate(inside, k+1):
            if x[i] != b:
                swap(i, x.index(b, i+1))
    assert trace[-1] == sides + (full,) + inside
    for previous, current in zip(trace, trace[1:]):
        assert sum((a ^ b).bit_count() for a, b in zip(previous, current)) == 1
    q = [profile(x, k) for x in trace]
    assert q[0] == q[-1] == (k, k)
    if fixed:
        assert all(r == k for r, v in q)
    assert max(2*k-r-v for r, v in q) == (k-1 if fixed else 1)
    assert max(max(k-r, k-v) for r, v in q) == (k-1 if fixed else 1)
    assert max((r != k)+(v != k) for r, v in q) == 1
    return len(q)-1


def reachable(k, cap, free):
    """Independent flood fill using explicit covers. No restriction to witness edits."""
    colors = tuple(1 << i for i in range(k))
    x = colors + ((1 << k)-1,) + colors
    masks = sorted(range(1, 1 << k), key=int.bit_count)

    @lru_cache(None)
    def size(family):
        return next(h.bit_count() for h in masks if all(h & a for a in family))

    seen = {x}
    queue = deque([x])
    while queue:
        u = queue.popleft()
        for i, a in enumerate(u):
            for bit in colors:
                v = u[:i] + (a ^ bit,) + u[i+1:]
                if not v[i] or v in seen or any(b & ~v[k] for b in v[k+1:]):
                    continue
                outer = k - size(v[:k+1])
                inner = k - size(v[k+1:])
                if (outer and 'R' not in free) or (inner and 'V' not in free):
                    continue
                if outer + inner <= cap:
                    queue.append(v)
                    seen.add(v)
    targets = [p for p in permutations(colors) if p != colors]
    reached = sum(p + (x[k],) + q in seen for p, q in product(targets, repeat=2))
    return [len(seen), reached]


def symmetry():
    # Binary fork, both centers full. A relabeling plus two sibling swaps.
    start = (1, 2, 1, 2)
    end = (2, 1, 1, 2)

    def flip(x):
        return tuple(((x[i] & 1) << 1) | ((x[i] & 2) >> 1) for i in (1, 0, 3, 2))

    assert flip(start) == start and flip(end) == end
    # First moves can only be additions to leaves. Fix right star's profile.
    moves = [start[:i]+(3,)+start[i+1:] for i in range(2)]
    assert {flip(v) for v in moves} == set(moves) and all(flip(v) != v for v in moves)
    for v in moves:
        penultimate = (2, 3, 1, 2) if v[0] == 3 else (3, 1, 1, 2)
        route = [start, v, (3, 3, 1, 2), penultimate, end]
        assert [hit(frozenset(z[:2])) for z in route] == [2, 1, 1, 1, 2]
        assert all(sum((a ^ b).bit_count() for a, b in zip(x, y)) == 1
                   for x, y in zip(route, route[1:]))
    return dict(viable_first_moves=len(moves), invariant_first_moves=0)


def run():
    if not __debug__:
        raise RuntimeError('Run without -O')
    results = []
    for k in range(2, 11):
        colors = tuple(1 << i for i in range(k))
        transposed = (2, 1) + colors[2:]
        targets = [p for p in permutations(colors) if p != colors] if k <= 4 else [transposed]
        for p, q in product(targets, repeat=2):
            for fixed in (False, True):
                witness(k, p, q, fixed)
        row = dict(k=k, target_pairs=len(targets)**2,
                   moving_peak=1, fixed_peak=k-1,
                   swap_lengths=[witness(k, transposed, transposed, f) for f in (False, True)])
        if k <= 3:
            tests = [(1, 'RV'), (k-1, 'R'), (k-2, 'V'), (k-1, 'V')]
            checks = [reachable(k, c, f) for c, f in tests]
            assert [n for _, n in checks] == [len(targets)**2, 0, 0, len(targets)**2]
            row['reachable_states_and_targets'] = {f'{f}_{c}': x for (c, f), x in zip(tests, checks)}
        results.append(row)
    return dict(two_level=results, fork_symmetry=symmetry())


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
