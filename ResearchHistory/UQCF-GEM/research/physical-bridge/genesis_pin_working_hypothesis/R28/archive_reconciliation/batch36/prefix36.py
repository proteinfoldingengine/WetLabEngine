"""Bounded verification of the prefix reduction. Run python prefix36.py."""
from itertools import combinations, combinations_with_replacement
from fractions import Fraction
from math import comb
import json

if not __debug__:
    raise RuntimeError("Enable assertions")


def tau(rows):
    p = sorted(set().union(*rows))
    for n in range(len(p) + 1):
        if any(all(set(x) & r for r in rows) for x in combinations(p, n)):
            return n
    raise ValueError(rows)


def retirement(rows, j, p, q):
    state = list(rows)
    floors = list(map(len, rows))
    last = len(rows)-1
    n = 0

    def change(i, goal):
        nonlocal n
        for x in sorted(state[i] ^ goal):
            state[i] = state[i] ^ {x}
            n += 1
            assert floors[i] <= len(state[i]) and state[i] <= p
            assert tau(state) == q
        assert state[i] == goal

    change(j, p)
    if j != last:
        change(j, state[last])
        change(last, p)
    assert tau(state[:-1]) == q and state[-1] == p
    return n


def small():
    p = frozenset('abcd')
    options = [frozenset(g) for n in range(1, 5) for g in combinations(sorted(p), n)]
    families = heavy = critical = tested = changes = mixed = 0
    for r in range(3, 7):
        for rows in combinations_with_replacement(options, r):
            q = tau(rows)
            if q < 3:
                continue
            families += 1
            weight = sum(Fraction(1, comb(len(s)+q-1, len(s))) for s in rows)
            removable = [j for j in range(r) if tau(rows[:j]+rows[j+1:]) == q]
            if not removable:
                critical += 1
                assert weight <= 1
            if weight > 1:
                heavy += 1
                mixed += (len(rows[0]) != len(rows[-1]))
                assert removable
            for j in removable:
                tested += 1
                changes += retirement(rows, j, p, q)
    assert mixed and critical and changes
    return dict(exact_families=families, critical=critical, weight_above_one=heavy,
                mixed_above_one=mixed, retirements=tested, individual_edits=changes)


def demo():
    start = ('abcd','d','ac','ab','bc')
    floors = [1,1,2,2,2]
    def play(edits):
        a = list(map(set, start))
        out = []
        for event in ['start'] + edits:
            if event != 'start':
                i, op, x = event
                r = a[int(i)-1]
                assert (x in r) == (op == '-')
                r.symmetric_difference_update({x})
            assert all(len(r) >= f for r, f in zip(a, floors))
            out.append([event, [''.join(sorted(r)) for r in a], tau(a)])
        return out
    safe = play(['1-a','1-d','5+a','5+d','1-c','4+c','4+d'])
    early = play(['5+a','5+d','1-a','1-d','1-c','4+c','4+d'])
    assert [z[2] for z in safe] == [3]*8
    assert [z[2] for z in early] == [3,2,2,2,3,3,3,3]
    assert early[-1] == safe[-1]
    return dict(copy_first=safe, release_first=early)


def ceilings():
    w = lambda n: Fraction(1,15) + Fraction(n-1,35)
    assert w(34) == Fraction(106,105) and w(33) < 1
    return dict(q=5, maximum_floor=3, all_rows=comb(7,3), all_labels=2*35+1,
                one_two_rows=33, one_two_labels=2*33-1+1)


if __name__ == '__main__':
    print(json.dumps(dict(four_labels=small(), example=demo(), bounds=ceilings()), indent=2))
