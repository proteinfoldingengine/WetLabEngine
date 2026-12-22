"""Exact comparisons of allowed repair locations on binary and ternary trees.

Python 3.10+, standard library. Run without -O. One child order per unordered
shape, with every label and every vertex distinguished in each actual graph.
An internal vertex's value is the smallest number of labels meeting all its
child supports. Each support has k bits, in preorder from the low end. The
root has the full palette and is not stored. A dot in a shape denotes a leaf.
"""
from collections import Counter, defaultdict
from functools import cache
from itertools import product
from math import factorial, prod
import json


@cache
def shapes(n):
    if n == 1:
        return ('.',)
    out = set()
    for d in (2, 3):
        for sizes in product(range(1, n), repeat=d):
            if sum(sizes) == n:
                for kids in product(*(shapes(m) for m in sizes)):
                    out.add('(' + ''.join(sorted(kids)) + ')')
    return tuple(sorted(out))


def parse(code):
    parent, children, stack = [], {}, []
    for c in code:
        if c == ')':
            assert len(children[stack.pop()]) in (2, 3)
            continue
        i = len(parent)
        if i:
            children[stack[-1]].append(i)
        parent.append(stack[-1] if i else None)
        if c == '(':
            children[i] = []
            stack.append(i)
        else:
            assert c == '.'
    assert not stack
    return parent, children


@cache
def cover_table(k, d):
    """Explicitly minimize over candidate hitting sets, independently of widths."""
    colors = range(1, 1 << k)
    covers = sorted(colors, key=int.bit_count)
    return {row: next(c.bit_count() for c in covers if all(c & s for s in row))
            for row in product(colors, repeat=d)}


def graph(parent, children, k, profiles):
    """Enumerate all admitted states and quotient by exact connectivity."""
    index = {q: -i-1 for i, q in enumerate(profiles)}
    rules = [(kids, cover_table(k, len(kids))) for kids in children.values()]
    masks = [(1 << k)-1] * len(parent)
    tags = {}

    def add(i, x):
        if i == len(parent):
            q = tuple(table[tuple(masks[j] for j in kids)] for kids, table in rules)
            tags[x] = index[q]
            return
        p = masks[parent[i]]
        s = p
        while s:
            masks[i] = s
            add(i+1, x | (s << ((i-1)*k)))
            s = (s-1) & p
    add(1, 0)

    # Negative tags denote unexplored profiles. A nonnegative tag is an
    # exact component number. Keep each cross-edge when its later component
    # is explored. No width or class prediction enters the graph.
    flips = tuple(1 << j for j in range(k*(len(parent)-1)))
    groups, links = defaultdict(list), defaultdict(set)
    reps, diffs, sizes, owner = [], [], [], []
    lookup = tags.get
    for seed, label in tags.items():
        if label >= 0:
            continue
        q = profiles[-label-1]
        c = len(reps)
        groups[q].append(c)
        owner.append(q)
        reps.append(seed)
        tags[seed] = c
        stack = [seed]
        size = diff = 0
        while stack:
            x = stack.pop()
            size += 1
            diff |= seed ^ x
            for bit in flips:
                y = x ^ bit
                t = lookup(y)
                if t == label:
                    tags[y] = c
                    stack.append(y)
                elif t is not None and 0 <= t < c:
                    links[c].add(t)
                    links[t].add(c)
        sizes.append(size)
        diffs.append(diff)
    assert sum(sizes) == len(tags)
    # Distinct adjacent profiles differ by one at just one coordinate.
    # For one target and a total budget of one, distinct off-target
    # profiles cannot be adjacent. Visiting the same neighboring component
    # therefore joins exactly the target components incident to it.
    bridges = defaultdict(list)
    for u, adj in links.items():
        by_target = {}
        for v in sorted(adj):
            target = owner[v]
            delta = [abs(a-b) for a, b in zip(owner[u], target)]
            assert sum(delta) == 1
            first = by_target.setdefault(target, v)
            if first != v:
                bridges[target].append((1 << delta.index(1), first, v))
    return groups, reps, diffs, sizes, bridges


def predictor(children, k, target):
    """Return width and a function giving class count and frozen support bits."""
    q = dict(zip(children, target))
    bit = {i: 1 << j for j, i in enumerate(children)}

    @cache
    def width(i, lowered=None):
        if i not in children:
            return 1
        ws = [width(j, lowered) for j in children[i]]
        r = q[i] - int(i == lowered)
        if r == 1:
            return max(ws)
        if r == len(ws):
            return sum(ws)
        assert r == 2 and len(ws) == 3
        return max(max(ws), (sum(ws)+1)//2)

    @cache
    def releases(i):
        return sum(bit[j] for j in children if q[j] > 1 and width(i, j) < width(i))

    def descend(i, n, allowed):
        if i not in children or n > width(i):
            return 1, 0
        assert n == width(i)
        kids = children[i]
        ws = [width(j) for j in kids]
        free = (allowed & bit[i]) or any(allowed & releases(j) for j in kids)
        if q[i] == 1:
            subtrees = [(j, n) for j in kids]
        elif q[i] == len(kids):
            if free:
                return 1, 0
            subtrees = None
        elif sum(ws) < 2*n or free:
            subtrees = [(j, n) for j in kids if width(j) == n]
        else:
            assert sum(ws) == 2*n
            subtrees = None
        count, signature = 1, 0
        if subtrees is None:
            # A frozen ordered partition of either labels or omitted labels.
            parts = ws if q[i] == len(kids) else [n-w for w in ws]
            assert sum(parts) == n
            count = factorial(n) // prod(map(factorial, parts))
            subtrees = list(zip(kids, ws))
            for j in kids:
                signature |= ((1 << k)-1) << ((j-1)*k)
        for j, size in subtrees:
            factor, mask = descend(j, size, allowed)
            count *= factor
            signature |= mask
        return count, signature

    return width(0), lambda allowed: descend(0, k, allowed)


def compare(components, bridges, reps, diffs, allowed, mask, where):
    """Compute actual connectivity before comparing keys in both directions."""
    root = {c: c for c in components}

    def find(c):
        while root[c] != c:
            root[c] = root[root[c]]
            c = root[c]
        return c

    for location, a, b in bridges:
        if allowed & location:
            root[find(a)] = find(b)
    to_key, to_component = {}, {}
    for c in components:
        assert not (diffs[c] & mask), ('key changed inside exact component', where)
        g, key = find(c), reps[c] & mask
        assert to_key.setdefault(g, key) == key, ('merged keys', where)
        assert to_component.setdefault(key, g) == g, ('split key', where)
    return len(to_key)


def check(code, k, row, examples):
    parent, children = parse(code)
    profiles = list(product(*(range(1, len(t)+1) for t in children.values())))
    groups, reps, diffs, sizes, bridges = graph(parent, children, k, profiles)
    row.update(trees=1, states=sum(sizes), exact_components=len(reps))
    for q in profiles:
        width, predict = predictor(children, k, q)
        assert (width <= k) == (q in groups), (code, k, q, width)
        if width > k:
            row['infeasible'] += 1
            continue
        row['attained'] += 1
        row['with_spare'] += int(width < k)
        row['disconnected'] += int(len(groups[q]) > 1)
        counts = []
        for allowed in range(1 << len(q)):
            expected, mask = predict(allowed)
            where = code, k, q, allowed
            count = compare(groups[q], bridges[q], reps, diffs, allowed, mask, where)
            assert count == expected, (where, count, expected)
            counts.append(count)
        row['mask_checks'] += len(counts)
        if (code, k, q) in EXAMPLES:
            examples.append(dict(shape=code, k=k, target=q, width=width,
                                 endpoints=sum(sizes[c] for c in groups[q]),
                                 classes=counts))


EXAMPLES = [
    ('((...)..)', 2, (2, 2)),
    ('((...)..)', 3, (2, 3)),
    ('((..)..)', 2, (2, 2)),
    ('((..)..)', 3, (2, 2)),
    ('((..)(..)(..))', 3, (2, 2, 2, 2)),
    ('(((..)..)..)', 2, (2, 2, 2)),
    ('(((..)..)..)', 3, (2, 2, 2)),
]


def run():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    rows, examples, total = [], [], Counter()
    for leaves, limit in [(1, 4), (2, 4), (3, 4), (4, 4), (5, 3), (6, 2), (7, 2)]:
        for k in range(1, limit+1):
            row = Counter()
            for code in shapes(leaves):
                check(code, k, row, examples)
            rows.append(dict(leaves=leaves, k=k, **row))
            total.update(row)
    for code in ['(((..)..)..)', '((..)(..)(..))']:
        row = Counter()
        check(code, 3, row, examples)
        rows.append(dict(shape=code, k=3, **row))
        total.update(row)
    assert len(examples) == len(EXAMPLES)
    return dict(key='Classes by allowed mask, bit 0 root and later bits in '
                'internal preorder. All masks tested on each attainable profile. '
                'A leaves row covers every unordered shape of that size once.',
                totals=total, examples=examples, cases=rows)


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
