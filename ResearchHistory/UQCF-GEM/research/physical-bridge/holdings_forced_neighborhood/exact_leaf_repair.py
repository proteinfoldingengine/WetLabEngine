"""Classify exact-rank recovery by losses, and replay it on an archived worker."""
from collections import Counter
from functools import lru_cache
from itertools import permutations, product
import json

from exchange_boundary import native_errors, nodes_of, profile, swap
from anchored_withdrawal import all_completions
from replay import atom, atom_verifier
from two_sided_receiver import columns, holdings, layout, replay


def star_census(m):
    singles = tuple(1 << j for j in range(m))
    finals = list(permutations(singles))
    final_bit = {rows: 1 << i for i, rows in enumerate(finals)}
    universe = range(1, 1 << m)

    @lru_cache(None)
    def reachable(rows):
        if all(row.bit_count() == 1 for row in rows):
            return final_bit.get(rows, 0)
        mask = 0
        for i, row in enumerate(rows):
            if row.bit_count() > 1:
                for bit in singles:
                    if row & bit:
                        mask |= reachable(rows[:i] + (row ^ bit,) + rows[i + 1:])
        return mask

    passed = Counter()
    for rows in product(universe, repeat=m):
        found = reachable(rows)
        expected = sum(final_bit[p] for p in finals if all(row & bit for row, bit in zip(rows, p)))
        assert found == expected
        # Compute the original child-cover number independently of endpoint reachability.
        rank = min(choice.bit_count() for choice in universe if all(row & choice for row in rows))
        passed['all_tables'] += 1
        passed['recoverable'] += bool(found)
        if rank >= m - 1:
            passed['within_rank_band'] += 1
            passed['recoverable_in_band'] += bool(found)
            if found.bit_count() == 1:
                passed['unique_assignment_in_band'] += 1
    return dict(passed)


def complete_repair(depth):
    names, stages, _ = replay(depth)
    ready = stages[-1]  # terminal on the cut-of-1 arm of the preceding construction
    tree, = all_completions(dict(zip(names, stages[0])))
    parents = layout(names, tree)
    nodes = nodes_of(parents)
    q = profile(ready, nodes)
    assert q == profile(stages[0], nodes)
    pair = [names.index(s) for s in ('Q5', 'W')]
    path = swap(ready, *pair)
    assert len(path) == 5 and not native_errors(path, nodes, q)
    peak = path[2]
    assert peak[pair[0]] == peak[pair[1]] == {0, 5}
    assert profile(peak, nodes)[names.index('H')] == 3 and q[names.index('H')] == 4

    rejected_edges = []

    @lru_cache(None)
    def options(rows):
        accepted = {}
        views = columns(rows)
        for x in sorted(rows[0]):
            for i in range(len(names)):
                try:
                    receipt = atom.atomic(parents, views, x, i)
                except ValueError as exc:
                    assert str(exc) in ('leaf', 'non-leaf', 'same union')
                    continue
                atom_verifier.verify_atomic(receipt)
                new = holdings(receipt['after'], len(names))
                errors = native_errors([rows, new], nodes, q)
                if errors:
                    assert errors == ['global native deviation exceeds one']
                    rejected_edges.append((names[i], x))
                    continue
                accepted[names[i], x] = new
        return accepted

    @lru_cache(None)
    def goals(rows):
        result = {rows} if profile(rows, nodes) == q else set()
        for nxt in options(rows).values():
            result.update(goals(nxt))
        return result

    assert not options(ready)
    assert goals(path[1]) == {ready}
    assert goals(peak) == {ready, path[-1]}
    records = []
    for move, state in sorted(options(peak).items()):
        good = [other for other, end in options(state).items() if goals(end)]
        assert len(options(state)) == 2 and len(good) == 1
        follow, = good
        assert follow[0] != move[0] and follow[1] != move[1]
        assert goals(state) == {options(state)[follow]}
        records.append([move, follow])
    assert len(records) == 4
    return dict(depth=depth, sites=len(names), exact_global_endpoints=2,
                possible_first_losses_and_required_followons=records,
                exact_endpoints_after_first_addition_using_losses=1,
                rejected_by_full_rank_band=sorted(rejected_edges))


if __name__ == '__main__':
    print(json.dumps(dict(stars={m: star_census(m) for m in (2, 3, 4)},
                          global_replays=[complete_repair(d) for d in (2, 3, 4)]),
                     indent=2, sort_keys=True))
