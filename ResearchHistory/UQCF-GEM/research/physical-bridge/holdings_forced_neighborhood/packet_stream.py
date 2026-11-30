"""Read a hidden balanced matching along one evolving M1 history per matching."""
from collections import Counter
from itertools import permutations
import json

from holdings_only_parent import children, targets
from packet_branch_point import packet
from write import clone_verifier


def matchings(labels):
    if not labels:
        yield ()
        return
    first, *others = labels
    for mate in others:
        for rest in matchings([v for v in others if v != mate]):
            yield ((first, mate),) + rest


def discover(labels, observe):
    remaining = sorted(labels)
    result = []
    while len(remaining) > 2:
        pivot = remaining.pop(0)
        counts = {v: observe(v, pivot) for v in remaining}
        mates = [v for v, n in counts.items() if n == 2]
        assert len(mates) == 1 and set(counts.values()) == {2, 3}
        mate, = mates
        result.append((pivot, mate))
        remaining.remove(mate)
    return tuple(result + [tuple(remaining)])


def prepare(pairs):
    labels = tuple(range(8))
    rows = [frozenset(labels)]
    parents = [-1]
    for a, b in pairs:
        head = len(rows)
        parents.extend([0] + [head] * 4)
        rows.extend(map(frozenset, [(a, b), (a,), (a,), (b,), (b,)]))
    nodes = children(parents)
    rows = tuple(rows)
    return labels, rows, nodes


def trial(pairs):
    labels, rows, nodes = prepare(pairs)
    initial = targets(rows, nodes)
    history = []

    def observe(target, donor):
        nonlocal rows
        before = rows
        path = packet(before, target, donor)
        count = len(path) - 1
        rows = tuple(map(frozenset, path[-1]))
        assert rows == tuple(r | {target} if donor in r else r for r in before)
        flags = []
        for reference in (initial, targets(before, nodes)):
            errors = set(clone_verifier.verify_nested(path, nodes, reference, 8))
            assert errors <= {'global native deviation exceeds one'}
            flags.append(not errors)
        history.append((count, *flags))
        return count

    assert discover(labels, observe) == pairs
    return history


def fixed_closure(pairs):
    labels, start, nodes = prepare(pairs)
    initial = targets(start, nodes)
    opening = packet(start, 0, 1)
    assert len(opening) == 3 and not clone_verifier.verify_nested(opening, nodes, initial, 8)
    first = tuple(map(frozenset, opening[-1]))
    queue = [first]
    seen = {first}
    outcomes = Counter()
    for rows in queue:
        for u, v in permutations(labels, 2):
            path = packet(rows, u, v)
            errors = set(clone_verifier.verify_nested(path, nodes, initial, 8))
            if {u, v} != {0, 1}:
                assert errors == {'global native deviation exceeds one'}
                outcomes['refused'] += 1
                continue
            assert not errors
            end = tuple(map(frozenset, path[-1]))
            assert len(path) - 1 == (2 if rows == first and u == 1 else 0)
            outcomes['accepted'] += 1
            if end not in seen:
                seen.add(end)
                queue.append(end)
    assert len(seen) == 2
    return outcomes


def main():
    totals = Counter()
    first_failure = Counter()
    closure = Counter()
    for pairs in matchings(list(range(8))):
        if pairs[0] == (0, 1):
            closure.update(fixed_closure(pairs))
        history = trial(pairs)
        totals['matchings'] += 1
        totals['packets'] += len(history)
        totals['flat_writes'] += sum(h[0] for h in history)
        totals['fixed_target_passes'] += sum(h[1] for h in history)
        totals['per_call_target_passes'] += sum(h[2] for h in history)
        first_failure[next((i for i, h in enumerate(history, 1) if not h[1]), 0)] += 1
    print(json.dumps(dict(totals=totals, first_fixed_target_failure=first_failure,
                          sibling_opening_closure=closure),
                     indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
