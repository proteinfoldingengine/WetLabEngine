"""Test the v16.54 M1 layers reader on completed common-fork M4 preparations."""
from copy import deepcopy
from functools import lru_cache
from itertools import combinations
from math import factorial
import json

from fork_record import NAMES, PRIOR, case, clone_verifier, produce, stock, trees, with_extra


def covers(rows):
    for size in range(1, 13):
        hits = [s for s in combinations(range(12), size) if all(row.intersection(s) for row in rows)]
        if hits:
            assert size == 4
            return set(hits)
    raise AssertionError('no cover')


def mask(labels):
    return sum(1 << label for label in labels)


def gain_x(packet):
    target, source = packet
    return target if source in PRIOR[NAMES.index('X')] and target not in PRIOR[NAMES.index('X')] else None


def order_counts(left, right):
    """Count all priority orders, pruning lexicographic ties in both cover families."""
    union = sorted(left | right)
    labels = set().union(*union)
    k = len(labels)
    family = lambda sets: mask(i for i, c in enumerate(union) if c in sets)
    having = {x: family([c for c in union if x in c]) for x in labels}

    @lru_cache(None)
    def used(candidates):
        return mask(x for x in labels if candidates & having[x])

    @lru_cache(None)
    def count(rem, a, b, pair_a, pair_b):
        if a == b:
            # Every surviving cover has the same membership prefix within each arm.
            assert pair_a == pair_b
            return 0, 0
        if not rem & used(a | b):
            x, y = gain_x(pair_a), gain_x(pair_b)
            ways = factorial(rem.bit_count())
            if (x is None) != (y is None):
                return ways, 0
            return 0, ways if x != y else 0
        one_gain = different_gains = 0
        for x in labels:
            bit = 1 << x
            if rem & bit:
                ax, bx = a & having[x], b & having[x]
                # If any eligible cover includes the next label, prefer such covers.
                z, w = count(rem ^ bit, ax or a, bx or b,
                             (x,pair_a[0]) if ax else pair_a,
                             (x,pair_b[0]) if bx else pair_b)
                one_gain += z
                different_gains += w
        return one_gain, different_gains

    n, d = count(mask(labels), family(left), family(right), (-1,-1), (-1,-1))
    count.cache_clear()
    scale = factorial(12) // factorial(k)
    total = factorial(12)
    return dict(active_labels=k, total=total, gain_vs_no_gain=n*scale,
                two_different_gains=d*scale, equal_X=total-(n+d)*scale)


def read(marker, tag, order, expected_covers, target=3):
    u = {2:8, 5:9}[marker]
    other_tag = {10:11, 11:10}[tag]
    _, _, errors, prep = stock(PRIOR, [(u,other_tag)])
    rows = prep[-1]
    assert not errors and rows == with_extra((marker,tag))
    ordering = {label:i for i,label in enumerate(order)}
    raw = [sorted(ordering[x] for x in row) for row in rows]
    request = case('M1','layers',12,[1]*13,target,raw,{'peak':4})
    record = produce(request)
    assert record['status'] == 'PASS' and not clone_verifier.verify_record(request,record)
    decoded = lambda step: tuple(frozenset(order[x] for x in row) for row in step)
    path = [decoded(step) for step in record['path']]
    original = [decoded(step) for step in record['facts']['original_path']]
    if target == 4:
        assert path == original == [rows]
        return None
    h = min(tuple(sorted(ordering[x] for x in c)) for c in expected_covers)
    witness = tuple(order[i] for i in h)
    # The second generated leg starts at the supplied holdings. Its endpoint is
    # preserved in the returned clipped path, whose initial state can differ.
    assert original.count(rows) == 1
    leg = original[original.index(rows):]
    t, s = witness[-1], witness[-2]
    expected = [rows]
    changed = []
    for i, row in enumerate(rows):
        if s in row and t not in row:
            nxt = list(expected[-1])
            nxt[i] = row | {t}
            expected.append(tuple(nxt))
            changed.append(NAMES[i])
    assert leg == expected and path[-1] == leg[-1]
    edges, = trees(rows)
    def valid(frame):
        return all(frame[NAMES.index(x)] <= frame[NAMES.index(p)] for x,p in edges)
    assert all(valid(frame) for frame in leg)
    end_x = sorted(path[-1][NAMES.index('X')])
    changed_x = gain_x((t,s))
    assert set(end_x) == PRIOR[NAMES.index('X')].union([] if changed_x is None else [changed_x])
    bad = deepcopy(record)
    bad['path'][-1][NAMES.index('X')] = []
    assert clone_verifier.verify_record(request,bad)
    return dict(cover=witness, packet=[t,s], changed_sites=changed, X=end_x,
                leg_frames=len(leg), full_return_path_preserves_tree=all(valid(frame) for frame in path))



def row_order_control(marker, paired_runs):
    """Count physical row orders preserving the original tree on both generated legs."""
    required = [set() for _ in NAMES]
    for tag, run in zip((10,11), paired_runs):
        rows = with_extra((marker,tag))
        edges, = trees(rows)
        changed = set(run['changed_sites'])
        for child, parent in edges:
            if child in changed and parent in changed:
                required[NAMES.index(child)].add(NAMES.index(parent))
        # If a child gains a label, its parent already holds it or gains it too.
        target = run['packet'][0]
        assert all(parent in changed or target in rows[NAMES.index(parent)]
                   for child, parent in edges if child in changed)
    prerequisites = [mask(indices) for indices in required]
    full = (1 << len(NAMES)) - 1

    @lru_cache(None)
    def ways(done):
        if done == full:
            return 1
        return sum(ways(done | (1 << i)) for i, needed in enumerate(prerequisites)
                   if not done & (1 << i) and not needed & ~done)

    return dict(total=factorial(len(NAMES)), valid_both=ways(0),
                required_before={NAMES[i]: sorted(NAMES[j] for j in needs)
                                 for i, needs in enumerate(required) if needs})


def main():
    table = {}
    order = (7,10,5,1,9,4,0,3,2,11,6,8)
    swap = {10:11, 11:10}
    exchanged_order = tuple(swap.get(x,x) for x in order)
    for marker in (2,5):
        rows = [with_extra((marker,x)) for x in (10,11)]
        assert tuple(frozenset(swap.get(x,x) for x in row) for row in rows[0]) == rows[1]
        families = [covers(m) for m in rows]
        assert len(families[0]) == len(families[1]) == 9
        assert len(set.intersection(*families)) == 8
        cases = {}
        for name, priority in [('numerical',tuple(range(12))),('tested_witness',order),
                               ('exchanged_priority',exchanged_order)]:
            cases[name] = [read(marker,tag,priority,f) for tag,f in zip((10,11),families)]
        for tag,f in zip((10,11),families):
            read(marker,tag,order,f,target=4)
        for a,b in zip(cases['tested_witness'],reversed(cases['exchanged_priority'])):
            assert a['changed_sites'] == b['changed_sites']
            assert [swap.get(x,x) for x in a['packet']] == b['packet']
        assert cases['numerical'][0]['X'] == cases['numerical'][1]['X']
        table[marker] = dict(all_orders=order_counts(*families), stock_cases=cases,
                             row_control=row_order_control(marker,cases['tested_witness']))
    assert table[2]['all_orders'] == table[5]['all_orders']
    print(json.dumps(table, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
