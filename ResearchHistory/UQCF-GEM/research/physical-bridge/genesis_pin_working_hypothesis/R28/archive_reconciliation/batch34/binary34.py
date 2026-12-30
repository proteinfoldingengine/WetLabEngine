"""Exact and unit connectivity in finite full binary trees. Python 3.10+.

Run with assertions enabled. Every shape is ordered. A dot denotes a leaf.
Each nonroot support occupies k bits in preorder, low bits first.
The root is fixed. Search toggles every nonroot membership. Candidate class
signatures are used only to check the resulting endpoint partitions.
"""
from collections import Counter, defaultdict
from functools import cache
from itertools import product
from math import comb
import json


@cache
def shapes(n):
    if n == 1:
        return ('.',)
    return tuple('(' + a + b + ')' for i in range(1, n)
                 for a in shapes(i) for b in shapes(n-i))


def tree(code):
    """Link each vertex to its parent and record both child positions."""
    tokens = iter(code)
    parents, children = [], {}

    def parse(parent):
        pos = len(parents)
        parents.append(parent)
        if next(tokens) == '(':
            children[pos] = (parse(pos), parse(pos))
            assert next(tokens) == ')'
        return pos

    parse(None)
    assert next(tokens, None) is None
    return parents, children


def universe(parents, children, k):
    """Enumerate admitted states without using the proposed width formula."""
    palette = (1 << k)-1
    masks = [palette] * len(parents)
    forks = [children[i] for i in sorted(children)]
    groups = defaultdict(set)

    def visit(i, state):
        if i == len(masks):
            q = tuple(1 if masks[a] & masks[b] else 2 for a, b in forks)
            groups[q].add(state)
            return
        available = masks[parents[i]]
        s = available
        while s:
            masks[i] = s
            visit(i+1, state | (s << ((i-1)*k)))
            s = (s-1) & available

    visit(1, 0)
    return groups


def prediction(children, k, profile, allowed):
    """Return width, predicted class count, and masks distinguishing classes."""
    q = dict(zip(sorted(children), profile))

    @cache
    def width(i, lower=None):
        if i not in children:
            return 1
        a, b = (width(j, lower) for j in children[i])
        return a+b if q[i] == 2 and i != lower else max(a, b)

    def descend(i, size):
        if i not in children or size > width(i):
            return 1, 0
        if any(width(i, j) < width(i) for j in allowed):
            return 1, 0
        a, b = children[i]
        if q[i] == 1:
            ca, ma = descend(a, size)
            cb, mb = descend(b, size)
            return ca*cb, ma | mb
        ca, ma = descend(a, width(a))
        cb, mb = descend(b, width(b))
        # With the ambient palette known, its left block determines the right.
        block = ((1 << k)-1) << ((a-1)*k)
        return comb(size, width(a))*ca*cb, ma | mb | block

    if width(0) > k:
        return width(0), 0, 0
    return width(0), *descend(0, k)


def verify(target, vertices, flips, signature):
    """Flood the budget graph from exact endpoints. Compare both directions."""
    unseen = vertices.copy()
    keys = set()
    edges = 0
    remaining = len(target)
    for seed in target:
        if seed not in unseen:
            continue
        unseen.remove(seed)
        key = seed & signature
        assert key not in keys, 'one key in two graph components'
        keys.add(key)
        stack = [seed]
        while stack:
            state = stack.pop()
            if state in target:
                assert state & signature == key, 'different keys in one component'
                remaining -= 1
                # Unit searches need only the endpoint partition, never edge counts.
                if remaining == 0 and target is not vertices:
                    return len(keys), None
            for bit in flips:
                other = state ^ bit
                if target is vertices and other in vertices:
                    edges += 1
                if other in unseen:
                    unseen.remove(other)
                    stack.append(other)
    assert remaining == 0
    assert edges % 2 == 0
    return len(keys), edges // 2


def check(code, k, row, examples):
    parents, children = tree(code)
    groups = universe(parents, children, k)
    flips = [1 << j for j in range(k*(len(parents)-1))]
    forks = sorted(children)
    row['trees'] += 1
    for q in product((1, 2), repeat=len(forks)):
        w, expected, mask = prediction(children, k, q, ())
        states = groups.get(q, set())
        assert bool(states) == (k >= w), (code, k, q)
        if not states:
            row['infeasible'] += 1
            continue
        count, edges = verify(states, states, flips, mask)
        assert count == expected, (code, k, q, expected, count)
        row['attained'] += 1
        row['with_spare'] += int(k > w)
        row['disconnected'] += int(count > 1)
        row['states'] += len(states)
        row['exact_edges'] += edges
        row['components'] += count
        tests = [count]
        # An exact-connected fiber stays connected on every larger budget.
        if count > 1:
            for bits in range(1, 1 << len(forks)):
                allowed = []
                vertices = states.copy()
                for j, v in enumerate(forks):
                    if bits >> j & 1:
                        allowed.append(v)
                        other = q[:j] + (3-q[j],) + q[j+1:]
                        vertices.update(groups.get(other, ()))
                _, want, signature = prediction(children, k, q, allowed)
                got, _ = verify(states, vertices, flips, signature)
                assert got == want, (code, k, q, allowed, want, got)
                tests.append(got)
                row['unit_tests'] += 1
        if code == '((..)(..))' and k in (2, 3) and q in ((1, 2, 1), (1, 2, 2)):
            examples.append(dict(k=k, q=q, width=w, states=len(states),
                                 exact_edges=edges, classes=tests))


def run():
    if not __debug__:
        raise RuntimeError('Use Python without -O')
    rows, examples = [], []
    total = Counter()
    for leaves, limit in [(1, 4), (2, 4), (3, 4), (4, 4), (5, 3), (6, 2)]:
        for k in range(1, limit+1):
            row = Counter(infeasible=0, unit_tests=0)
            for code in shapes(leaves):
                check(code, k, row, examples)
            rows.append(dict(leaves=leaves, k=k, **row))
            total.update(row)
    return dict(totals=total,
                classes='Endpoint class counts by allowed mask. Bit 0 is root, '
                        'other bits follow internal preorder. Only mask 0 tested '
                        'when exact-connected.',
                balanced_four_leaf_examples=examples, cases=rows)


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
