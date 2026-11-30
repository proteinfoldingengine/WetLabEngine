"""Test a packet alternative and the predicted branch point on finite loss-free trees."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product
import json

from first_operation_type import assignment_check, decoded_trees, preparation
from fork_liveness import accepted_losses
from holdings_only_parent import children, completions, normalize_on, targets
from two_sided_receiver import holdings
from write import case, clone_verifier, produce, tau


@lru_cache(None)
def shapes(size):
    if size == 1:
        return ((),)
    result = []
    for arity in range(2, min(4, size - 1) + 1):
        for splits in combinations(range(1, size - 1), arity - 1):
            bounds = (0,) + splits + (size - 1,)
            sizes = [j - i for i, j in zip(bounds, bounds[1:])]
            for parts in product(*(shapes(length) for length in sizes)):
                result.append(parts)
    return tuple(result)


def layout(shape):
    parents = []

    def visit(branch, p):
        i = len(parents)
        parents.append(p)
        for child in branch:
            visit(child, i)

    visit(shape, -1)
    return tuple(parents)


def from_tips(parent, colors, k):
    nodes = children(parent)
    rows = [None] * len(parent)
    tips = [i for i, kids in enumerate(nodes) if not kids]
    for i, color in zip(tips, colors):
        rows[i] = frozenset((color,))
    for i in reversed(range(len(rows))):
        if nodes[i]:
            rows[i] = frozenset.union(*(rows[j] for j in nodes[i]))
    rows[0] = frozenset(range(k))
    return tuple(rows), tips


def branch_point(parent, i, j):
    ancestors = set()
    while i != -1:
        ancestors.add(i)
        i = parent[i]
    while j not in ancestors:
        j = parent[j]
    return j


@lru_cache(maxsize=10000)
def packet(rows, u, v):
    matrix = list(map(sorted, rows))
    request = case("M1", "packet", len(rows[0]), [1] * len(rows), tau(matrix), matrix, [u, v])
    record = produce(request)
    assert record["status"] == "PASS" and not clone_verifier.verify_record(request, record)
    return record["path"]


def inspect(rows, parent, u, v):
    path = packet(rows, u, v)
    nodes = children(parent)
    original = targets(rows, nodes)
    end = tuple(map(frozenset, path[-1]))
    final = targets(end, nodes)
    drops = {site for site in original if original[site] != final[site]}
    assert all(original[i] - final[i] == int(i in drops) for i in original)
    issues = set(clone_verifier.verify_nested(path, nodes, original, len(rows[0])))
    assert issues == ({"global native deviation exceeds one"} if len(drops) > 1 else set())
    return drops, len(path) - 1


def minimum_pair_support(rows, parent, u, v):
    """Independent definition using every minimum transversal of each child family."""
    out = set()
    labels = tuple(sorted(rows[0]))
    for site, kids in enumerate(children(parent)):
        if not kids:
            continue
        for size in range(1, len(labels) + 1):
            covers = [set(group) for group in combinations(labels, size)
                      if all(rows[i].intersection(group) for i in kids)]
            if covers:
                if any({u, v} <= cover for cover in covers):
                    out.add(site)
                break
    return out


def small_census(k):
    counts = Counter()
    maximum = Counter()
    for size in range(3, 7):
        for shape in shapes(size):
            parent = layout(shape)
            ntips = sum(not kids for kids in children(parent))
            counts["ordered_shapes"] += 1
            for colors in product(range(k), repeat=ntips):
                rows, tips = from_tips(parent, colors, k)
                maps = completions(rows)
                assert parent in maps and not accepted_losses(rows, parent)
                by_color = {x: [i for i in tips if x in rows[i]] for x in range(k)}
                unique = len(maps) == 1
                counts["shape_and_coloring_preparations"] += 1
                counts["uniquely_reconstructed_preparations"] += int(unique)
                if unique:
                    assert all(len({parent[i] for i in family}) <= 1 for family in by_color.values())
                changes = 0
                for u, v in permutations(range(k), 2):
                    drops, edits = inspect(rows, parent, u, v)
                    assert drops == minimum_pair_support(rows, parent, u, v)
                    counts["directed_packets_all_preparations"] += 1
                    if unique:
                        fork = {branch_point(parent, i, j) for i in by_color[u] for j in by_color[v]}
                        assert len(fork) <= 1 and drops == fork
                        counts["directed_packets_on_unique_trees"] += 1
                        counts["exact_single_branch_point_drops"] += int(bool(fork))
                        changes += int(edits != 0)
                    maximum[len(drops)] += 1
                if unique:
                    assert changes >= 1
    return dict(palette=k, counts=dict(counts), drop_counts_all_preparations=dict(sorted(maximum.items())))


def balanced_counterexample():
    rows = preparation(4)
    parent, = decoded_trees(rows)
    by_kind = Counter()
    for u, v in permutations(sorted(rows[0]), 2):
        drops, edits = inspect(rows, parent, u, v)
        assert drops == minimum_pair_support(rows, parent, u, v)
        expected = 1 + 5 * (u // 2) if u // 2 == v // 2 else 0
        assert drops == {expected}
        by_kind["within_pair_two_tip_writes" if expected else "cross_pair_three_site_writes"] += 1
        assert edits == (2 if expected else 3)
    return dict(admitted_m1_packets=sum(by_kind.values()), changes=dict(by_kind),
                same_guard_and_floors_as_m4=True)


def active_cycle():
    # Three balanced blocks and a fourth with three distinct singleton tips.
    rows = list(preparation(4)[:-5])
    rows[0] = frozenset(range(9))
    rows += [frozenset({6, 7, 8})] + [frozenset({i}) for i in (6, 7, 8)]
    rows = tuple(rows)
    parent, = assignment_check(rows)
    drops, edits = inspect(rows, parent, 6, 7)
    path = packet(rows, 6, 7)
    assert edits == 1 and len(drops) == 1
    mid = tuple(map(frozenset, path[-1]))
    assert assignment_check(mid) == {parent}
    site, = [i for i in range(len(rows)) if rows[i] != mid[i]]
    rec = accepted_losses(mid, parent)[site, 6]
    assert holdings(rec["after"], len(rows)) == rows
    normalized = normalize_on(rows, parent)
    blocks3 = [kids for kids in children(parent) if kids and
               all(len(rows[i]) == 1 for i in kids) and len(kids) == 4]
    for part in blocks3:
        assert Counter(rows[i] for i in part) == Counter(mid[i] for i in part)
        assert sorted(Counter(normalized[i] for i in part).values()) == [1, 3]
    assert len(blocks3) == 3
    return dict(sites=len(rows), palette=9, uniquely_decoded_before_and_after_packet=True,
                packet=[6, 7], withdrawing_site=site, withdrawn_label=6,
                primitive_edits_per_cycle=2, balanced_blocks_persisting_on_every_cycle=3)


def matched_geometry():
    # Give the same two labels to all four hubs and two tips of each color per hub.
    parent, = decoded_trees(preparation(4))
    nodes = children(parent)
    rows = [frozenset({0, 1}) if kids else None for kids in nodes]
    for h in nodes[0]:
        for j, i in enumerate(nodes[h]):
            rows[i] = frozenset({int(j >= 2)})
    rows = tuple(rows)
    assert not accepted_losses(rows, parent)
    mixed_ends = normalize_on(rows, parent)
    assert all(sorted(Counter(mixed_ends[i] for i in nodes[h]).values()) == [1, 3] for h in nodes[0])
    mixed = [sorted(inspect(rows, parent, u, v)[0]) for u, v in ((0, 1), (1, 0))]
    assert all(set(x) == set(nodes[0]) for x in mixed)
    # The binary M4 keeps at most one u-only row, so at least three hubs lose rank.
    for u, v in ((0, 1), (1, 0)):
        matrix = list(map(sorted, rows))
        job = case("M4", "clone_sequence", 2, [1] * len(rows), tau(matrix), matrix,
                   {"operations": [[u, v]]})
        record = produce(job)
        assert record["status"] == "PASS" and not clone_verifier.verify_record(job, record)
        assert "global native deviation exceeds one" in clone_verifier.verify_nested(
            record["path"], nodes, targets(rows, nodes), 2)

    # Reattach only tips; the specific sites, colors, root, hubs and arities are fixed.
    alternative = list(parent)
    for x in (0, 1):
        same = [i for i, r in enumerate(rows) if r == {x}]
        for j, i in enumerate(same):
            alternative[i] = nodes[0][2 * x + j // 4]
    alternative = tuple(alternative)
    alt_nodes = children(alternative)
    assert all(len(a) == len(b) for a, b in zip(nodes, alt_nodes))
    assert all(rows[i] <= rows[p] for i, p in enumerate(alternative) if p != -1)
    # The physical storage order may not be topological for the alternative hubs.
    # M1 changes only tips in this binary example; every hub already holds both labels.
    alt = [sorted(inspect(rows, alternative, u, v)[0]) for u, v in ((0, 1), (1, 0))]
    assert alt == [[], []]
    losses = accepted_losses(rows, alternative)
    assert len(losses) == 4
    return dict(mixed_hubs_packet_rank_drop_sites=mixed, homogeneous_hubs_packet_rank_drop_sites=alt,
                homogeneous_hubs_atomic_options=sorted(losses), physical_holdings_identical=True,
                supplied_mixed_tree_only_family_among_four="normalization")


if __name__ == "__main__":
    print(json.dumps(dict(expanded_inventory=balanced_counterexample(),
                          small_trees=[small_census(k) for k in (2, 3)],
                          alternate_topologies=matched_geometry(), active_cycle=active_cycle()),
                     indent=2, sort_keys=True))
