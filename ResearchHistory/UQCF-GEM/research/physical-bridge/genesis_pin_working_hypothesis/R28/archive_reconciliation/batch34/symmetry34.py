"""Symmetry-fixed primitive paths on packed full binary trees. Python 3.10+."""
import json
from collections import Counter
from functools import lru_cache
from itertools import permutations


@lru_cache(None)
def shapes(n):
    if n == 1:
        return ('.',)
    pairs = {tuple(sorted((a, b))) for i in range(1, n)
             for a in shapes(i) for b in shapes(n-i)}
    return tuple(sorted('('+a+b+')' for a, b in pairs))


def test(code):
    children, parent, depth, swaps = [], [], [], []
    chars = iter(code)

    def build(p, h):
        v = len(parent)
        parent.append(p)
        children.append(())
        depth.append(h)
        if next(chars) == '.':
            return v, '.'
        a, left = build(v, h+1)
        b, right = build(v, h+1)
        children[v] = a, b
        assert next(chars) == ')'
        if left == right:
            swaps.append((a, b, b-a))
        return v, '(' + left + right + ')'

    assert build(-1, 0) == (0, code)
    leaves = [v for v, c in enumerate(children) if not c]
    n = len(leaves)
    bits = [1 << i for i in range(n)]
    start = [0] * len(parent)
    for i, v in enumerate(leaves):
        start[v] = bits[i]
    for v in reversed(range(len(parent))):
        if children[v]:
            a, b = children[v]
            start[v] = start[a] | start[b]
    start = tuple(start)
    generators = []
    for a, b, length in swaps:
        g = list(range(len(parent)))
        g[a:b], g[b:b+length] = g[b:b+length], g[a:b]
        generators.append((g, {start[v]: start[g[v]] for v in leaves}))

    def fixed(v, bit):
        return all(g[v] == v and colors[bit] == bit for g, colors in generators)

    def loss(x):
        return sum(bool(x[c[0]] & x[c[1]]) for c in children if c)

    def moves(x, invariant=False, unit=True):
        for v in range(1, len(parent)):
            for bit in bits:
                if invariant and not fixed(v, bit):
                    continue
                value = x[v] ^ bit
                if not value or value & ~x[parent[v]]:
                    continue
                if any(x[c] & ~value for c in children[v]):
                    continue
                y = x[:v] + (value,) + x[v+1:]
                if not unit or loss(y) <= 1:
                    yield (v, bit), y

    def search(seed, invariant=True, unit=True, exclude=()):
        seen = {seed}
        stack = [seed]
        while stack:
            for _, y in moves(stack.pop(), invariant, unit):
                if y != exclude and y not in seen:
                    seen.add(y)
                    stack.append(y)
        return seen

    init = dict(moves(start, False, False))
    choices = {m: y for m, y in init.items() if fixed(*m)}
    vertices = [v for v in range(1, len(parent)) if all(g[v] == v for g, _ in generators)]
    fixed_leaves = [v for v in leaves if v in vertices]
    f = len(fixed_leaves)
    assert len(init) == sum(depth[v] for v in leaves)
    assert len(choices) == sum(depth[v] for v in fixed_leaves)
    assert all(loss(y) == 1 for y in init.values())
    assert (len(choices) == 1) == (f == 1 and depth[fixed_leaves[0]] == 1)
    out = dict(tree=code, leaves=n, fixed_leaves=f, openings=len(init), fixed=len(choices))
    if n <= 5 or len(choices) == 1:
        reach = search(start)
        packed = {tuple(s[v] for v in leaves) for s in reach if not loss(s)}
        expected = set()
        for perm in permutations(fixed_leaves):
            mapping = dict(zip(fixed_leaves, perm))
            expected.add(tuple(start[mapping.get(v, v)] for v in leaves))
        assert packed == expected
        out.update(states=len(reach), packed=len(packed))
    if len(choices) == 1:
        fixed_inner = [v for v in vertices if children[v]]
        center = next(i for i in children[0] if children[i])
        assert len(reach) == len(fixed_inner) + 1
        assert sum(len(list(moves(x, True))) for x in reach) == 2*(len(reach)-1)
        first = next(iter(choices.values()))
        steps = dict(moves(first, True))
        assert start in steps.values()
        assert len(steps) == (1 if not any(c in vertices for c in children[center]) else 3)
        out['after_first'] = len(steps)
    if n == 3:
        assert len(init) == 5 and len(choices) == 1
        for y in init.values():
            seen = search(y, invariant=False, exclude=start)
            assert sum(loss(z) == 0 for z in seen) == 5
        assert search(start, unit=False) == reach == {start, first}
        out['openings_times_other_targets'] = 25
    return out


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    rows = [test(t) for n in range(2, 10) for t in shapes(n)]
    print(json.dumps(dict(
        shapes=len(rows), by_leaves=dict(Counter(r['leaves'] for r in rows)),
        openings=sum(r['openings'] for r in rows),
        symmetry_fixed=sum(r['fixed'] for r in rows),
        small=[r for r in rows if r['leaves'] <= 5],
        unique=[r for r in rows if r['fixed'] == 1]), indent=2))
