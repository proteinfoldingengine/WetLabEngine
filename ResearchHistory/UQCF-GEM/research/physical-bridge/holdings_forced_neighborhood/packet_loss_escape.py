"""Exhaust the withdrawal-only continuations after a packet, with fixed initial targets."""
from collections import Counter
from functools import lru_cache
from itertools import permutations
import json

from first_operation_type import preparation
from fork_liveness import accepted_losses
from holdings_only_parent import children, targets
from packet_branch_point import packet
from two_sided_receiver import holdings
from write import clone_verifier


def replay(start, parents, u, v):
    nodes = children(parents)
    fixed = targets(start, nodes)
    opening = packet(start, u, v)
    assert not clone_verifier.verify_nested(opening, nodes, fixed, 8)
    first = tuple(map(frozenset, opening[-1]))
    # These two groups are disjoint from one another and from the opening.
    a, b = [2*i for i in range(4) if i not in {u//2, v//2}][:2]
    states = Counter()
    initial_options = Counter()
    terminals = []
    rejected_edges = 0
    cross_competitors = []
    cross_group = u//2 != v//2

    def available(rows):
        issues = set(clone_verifier.verify_nested(packet(rows, a, b), nodes, fixed, 8))
        assert issues <= {'global native deviation exceeds one'}
        return not issues

    @lru_cache(None)
    def visit(rows):
        nonlocal rejected_edges
        depth = sum(map(len, first)) - sum(map(len, rows))
        access = available(rows)
        states[depth, access] += 1
        next_states = []
        for (i, x), rec in accepted_losses(rows, parents).items():
            end = holdings(rec['after'], len(rows))
            assert end[i] == rows[i] - {x}
            transition = [[sorted(r) for r in table] for table in (rows, end)]
            issues = set(clone_verifier.verify_nested(transition, nodes, fixed, 8))
            assert issues <= {'global native deviation exceeds one'}
            if issues:
                assert cross_group and depth == 1
                fresh_reference = targets(rows, nodes)
                assert not clone_verifier.verify_nested(transition, nodes, fresh_reference, 8)
                rejected_edges += 1
                continue
            if rows == first:
                initial_options[available(end)] += 1
            next_states.append(end)
        if cross_group and depth in (1, 2):
            assert len(next_states) == 1
            # Once a singleton tip commits to keeping u or v, all subsequent
            # withdrawals remove the opposite color throughout the donor group.
            donor_tip = next(i for i in range(1, len(rows))
                             if start[i] == {v} and len(rows[i]) == 1)
            removed, = {u, v} - rows[donor_tip]
            changed = [i for i in range(len(rows)) if rows[i] != next_states[0][i]]
            site, = changed
            assert rows[site] - next_states[0][site] == {removed}
            assert start[site] == ({v} if depth == 1 else {v, v ^ 1})
            if depth == 1:
                # A distinct, nonempty M1 continuation on this same fixed reference.
                alternative = packet(rows, v, u)
                assert len(alternative) > 1
                cross_competitors.append(not clone_verifier.verify_nested(alternative, nodes, fixed, 8))
        if not next_states:
            if cross_group and rows != start:
                expected = tuple((r - {v}) | {u} if i and v in r else r
                                 for i, r in enumerate(start))
                assert rows == expected
            terminals.append((rows == start, access, depth))
            return Counter({(rows == start, access): 1})
        outcomes = Counter()
        for end in next_states:
            outcomes.update(visit(end))
        return outcomes

    paths = visit(first)
    def summarize(counter):
        return {str(k): n for k, n in sorted(counter.items())}

    return dict(states_by_losses_and_access=summarize(states),
                first_loss_options_by_access=summarize(initial_options),
                guard_rejected_loss_edges=rejected_edges,
                legal_reverse_packets_among_checked_cross_controls=sum(cross_competitors),
                terminal_states_by_restoration_access_depth=summarize(Counter(terminals)),
                maximal_paths_by_restoration_and_access=summarize(paths))


def main():
    start = preparation(4)
    parent = [-1]
    for i in (1, 6, 11, 16):
        parent.extend([0] + [i]*4)
    results = {}
    counts = Counter()
    for u, v in permutations(range(8), 2):
        name = 'siblings' if u//2 == v//2 else 'cross_group'
        summary = replay(start, tuple(parent), u, v)
        assert results.setdefault(name, summary) == summary
        counts[name] += 1
    print(json.dumps(dict(openings=counts, results=results), indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
