"""A11.I11/X1 replay and two schedule controls. Python 3.10+, assertions enabled."""
import json
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations


def intervals():
    """All orders for two disjoint swaps of four singleton roots, floor one."""
    pairs = list(map(set, combinations(range(4), 2)))
    # Event 2i removes i, 2i+1 adds i xor 1. Each endpoint has tau four.
    counts = Counter()
    for order in permutations(range(8)):
        pos = [order.index(e) + 1 for e in range(8)]
        floor_ok = all(pos[2*i+1] < pos[2*i] for i in range(4))
        covered = [0] * len(pairs)
        for k, h in enumerate(pairs):
            for i in range(4):
                d = pos[2*i] if i in h else 0
                b = pos[2*i+1] if (i ^ 1) in h else 9
                if d < b:
                    covered[k] |= (1 << b) - (1 << d)
        roots = [{i} for i in range(4)]
        direct_floor = True
        for s in range(9):
            if s:
                e = order[s-1]
                i = e // 2
                if e % 2:
                    roots[i].add(i ^ 1)
                else:
                    roots[i].remove(i)
            direct_floor &= all(roots)
            for h, mask in zip(pairs, covered):
                assert bool(mask & (1 << s)) == any(h.isdisjoint(r) for r in roots)
        assert floor_ok == direct_floor
        pair_ok = all(mask == (1 << 9)-1 for mask in covered)
        counts[f"floors={floor_ok},pairs={pair_ok}"] += 1
    assert len(counts) == 4 and sum(counts.values()) == 40320
    # Interval bounded by deletion and addition, plus a retained common label.
    path = [{0, 2}, {2}, {1, 2}]
    assert [s for s, r in enumerate(path) if r.isdisjoint({0, 1})] == [1]
    assert all(not r.isdisjoint({0, 2}) for r in path)
    return dict(orders=40320, prefixes_per_order=9, pairs_per_prefix=6, results=counts)


def code(indices):
    return sum(1 << i for i in indices)


def example():
    # A label is (15-bit missing-root mask at D, copy). S is ordered by tuple,
    # not by numeric mask. The first coordinate of a normal is its high bit.
    roots = range(15)
    P = [(code(s), c) for s in combinations(roots, 8) for c in (0, 1)]
    assert len(set(P)) == len(P) == 12870
    normals = {}
    allocation = {0: [12, 13, 14], 1: [4, 5, 6, 7], 2: [8, 9, 10, 11], 3: [1, 2, 3, 15]}
    for category, classes in allocation.items():
        group = [x for x in P if x[0] & 3 == category]
        assert len(group) == 858*len(classes)
        normals.update({x: classes[k//858] for k, x in enumerate(group)})
    assert Counter(normals.values()) == {i: 858 for i in range(1, 16)}
    w = [8, 4, 1, 2, 3, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15]
    K = {v: code(i for i in roots if (w[i] & v).bit_count() % 2 == 0) for v in w}
    assert all(K[normals[x]] & 3 & ~x[0] == 0 for x in P)
    missed = {x: (x[0] & 3) | (K[normals[x]] & ~3) for x in P}
    D = [{x for x in P if not x[0] & (1 << i)} for i in roots]
    C = [{x for x in P if not missed[x] & (1 << i)} for i in roots]
    z0, z1 = P[-2:]
    U, V, W = (code(range(8)), 0), (code([0, *range(8, 15)]), 0), (code(range(1, 9)), 0)
    L = (code([0, 1, 3, 4, 5, 9, 10, 13]), 0)
    A = [{z0}, {z1}] + D[2:]
    floors = [1, 1] + [6006]*13
    assert list(map(len, A)) == floors and all(len(r) == 6006 for r in D)
    assert C[:2] == D[:2] and all(len(r) == 6864 for r in C[2:])

    # D: any two 8-subsets of 15 intersect. A: any three-cover must
    # include both z labels. C: test all triples of missing masks with repeats.
    assert all(x[0].bit_count() == 8 for x in P) and 2*8 > len(roots)
    assert all(r & {U, V, W} for r in D)
    assert z0[0] == z1[0] == code(range(7, 15)) and all(z0[0] & x[0] for x in P)
    assert all(r & {z0, z1, U, V} for r in A)
    masks = set(missed.values())
    assert len(masks) == 15 and all(a & b & c for a,b,c in combinations_with_replacement(masks, 3))
    assert [normals[x] for x in (z0, z1, W, U, L)] == [14, 14, 8, 1, 3]
    four = {z1, W, U, L}
    assert all(r & four for r in D[2:] + C)

    # Directed prefix: every state contains A and is contained in D.
    X = [r.copy() for r in A]
    prefix = 0
    for i in (0, 1):
        for x in sorted(C[i]-X[i]):
            assert x in D[i] and x not in X[i]
            X[i].add(x)
            prefix += 1
    assert X == D and prefix == 12010
    blocked = 0
    for i in roots:
        for x in set(P) - D[i]:
            y = (code(roots) ^ x[0] | (1 << i), 0)
            assert y in normals and y != x and x[0] & y[0] == (1 << i)
            blocked += 1
    assert blocked == 102960
    exits = [i for i in roots if len(D[i]) > floors[i]]
    assert exits == [0, 1] and all(C[i] == D[i] for i in exits)
    adds = sum(len(c-d) for d,c in zip(D,C))
    drops = sum(len(d-c) for d,c in zip(D,C))
    assert (adds, drops) == (46374, 35220)

    # Two successes differ only in where W enters root 0. A8 protects
    # repair of root 2. C2 then blocks both possible pairs through root 14.
    assert all(r.isdisjoint({z0, z1, W}) for r in (A[8], C[2]))
    assert W in C[0]-A[0]
    def repair(i):
        return [(i,x) for x in sorted(C[i]-A[i])] + [(i,x) for x in sorted(A[i]-C[i])]
    first = repair(2)
    bulk = [e for i in range(3,15) for e in repair(i)]
    last = [e for i in (0,1) for e in repair(i) if e != (0,W)]
    assert len(first) == 5742 and len(first)+len(bulk) == adds+drops
    target = {(i,x) for i in roots for x in A[i]^C[i]}
    assert len(target) == 93604
    def route(early):
        X = [r.copy() for r in A]
        remaining = target.copy()
        def step(i,x):
            remaining.remove((i,x))
            assert (x in X[i]) != (x in C[i])
            X[i] ^= {x}
            assert len(X[i]) >= floors[i]
        def guard(k, upper):
            assert X[0] in ({z0}, {z0,W}) and X[1] == {z1}
            assert X[k].isdisjoint(X[0] | X[1]) and all(r & upper for r in X)
        for e in first:
            step(*e)
            guard(8, {z0,z1,U,V})
        if early:
            step(0,W)
            guard(2, four)
            # Exact lower extreme, witnessed after the advanced event.
            q = (code([0,1,2,3,4,5,6,9]), 0)
            assert all(r & {z1,W,q} for r in X)
        for e in bulk:
            step(*e)
            guard(2, four if early else four | {z0})
        assert X[2:] == C[2:]
        if not early:
            # Both forced labels have the SAME normal. Even two additional
            # labels leave a missed root among 2..14. The five-cover was checked.
            assert all(missed[z0] & missed[z1] & a & b & ~3
                       for a,b in combinations_with_replacement(masks, 2))
            step(0,W)
        # Only additions inside C remain. Four hits now and survives to C.
        assert all(a <= c and a & four for a,c in zip(X,C))
        for e in last:
            step(*e)
        assert X == C and not remaining
    route(False)
    route(True)
    return dict(labels=len(P), w=w, normal_assignment="lexicographic (ascending tuple, copy), blocks of 858",
                by_mask_low_two_bits=allocation, normals_z0_z1_W_U_L=[14,14,8,1,3],
                tau_A_D_C=[4,3,4], prefix=prefix, blocked_additions_at_D=blocked,
                native_first_deletions=sum(len(D[i]) for i in exits), deletion_roots=exits,
                remaining_at_D=dict(additions=adds, deletions=drops, total=adds+drops),
                each_success=dict(additions=prefix+adds, deletions=drops, total=len(target)),
                late_W=dict(position=adds+drops+1, tau_at_preceding_prefix=5, peak=5),
                early_W=dict(position=len(first)+1, tau_after_W=3, peak=4))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    print(json.dumps(dict(I11=intervals(), X1=example()), indent=2, sort_keys=True))
