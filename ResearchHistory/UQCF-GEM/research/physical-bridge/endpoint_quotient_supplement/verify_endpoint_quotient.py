#!/usr/bin/env python3
from itertools import combinations


def tau(rows):
    labels = sorted(set().union(*rows))
    for size in range(1, len(labels) + 1):
        if any(all(set(c) & row for row in rows) for c in combinations(labels, size)):
            return size
    raise AssertionError("uncovered table")


def minimum_covers(rows):
    q = tau(rows)
    labels = sorted(set().union(*rows))
    return {frozenset(c) for c in combinations(labels, q)
            if all(set(c) & row for row in rows)}


def first_edit(rows, x, y):
    return next(j for j, row in enumerate(rows) if y in row and x not in row)


def first_state(rows, i, x):
    answer = list(rows)
    answer[i] = answer[i] | {x}
    return tuple(answer)


def mask(rows, after_first, x, y):
    return frozenset(j for j, row in enumerate(rows)
                     if y in row and x not in after_first[j])


def endpoint(rows, x, y):
    return tuple(row | ({x} if y in row else set()) for row in rows)


def eligible(rows, i, x, y):
    q = tau(rows)
    return (y in rows[i] and x not in rows[i]
            and first_edit(rows, x, y) == i
            and any({x, y} <= cover for cover in minimum_covers(rows))
            and tau(endpoint(rows, x, y)) == q - 1)


def main():
    # Prospectively frozen exact domain: the three literal fixtures in RESULT.md only.
    positive = tuple(map(frozenset, ({1, 2}, {1, 2}, {0}, {3})))
    x = 0
    i = 0
    b = first_state(positive, i, x)
    assert minimum_covers(positive) == {frozenset({0, 1, 3}), frozenset({0, 2, 3})}
    assert all(eligible(positive, i, x, y) for y in (1, 2))
    assert {mask(positive, b, x, y) for y in (1, 2)} == {frozenset({1})}
    assert endpoint(positive, x, 1) == endpoint(positive, x, 2)
    assert [tau(positive), tau(b), tau(endpoint(positive, x, 1))] == [3, 3, 2]

    adverse = tuple(map(frozenset, ({1, 2}, {1}, {2}, {0})))
    b2 = first_state(adverse, 0, 0)
    assert all(eligible(adverse, 0, 0, y) for y in (1, 2))
    assert mask(adverse, b2, 0, 1) == frozenset({1})
    assert mask(adverse, b2, 0, 2) == frozenset({2})
    assert endpoint(adverse, 0, 1) != endpoint(adverse, 0, 2)
    assert [tau(adverse), tau(b2), tau(endpoint(adverse, 0, 1))] == [3, 3, 2]

    incompatible = tuple(map(frozenset, ({1}, {1}, {0}, {2})))
    assert first_edit(incompatible, 0, 1) == 0
    assert not (first_edit(incompatible, 0, 1) == 1)

    print("PASS: fixed endpoint-quotient fixtures and adverse controls")


if __name__ == "__main__":
    main()
