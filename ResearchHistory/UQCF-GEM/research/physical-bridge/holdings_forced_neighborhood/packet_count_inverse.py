"""Infer the rooted colored tree from flat packet edit counts on independent preparations."""
from collections import Counter
from itertools import combinations, permutations, product
import json

from first_operation_type import assignment_check, decoded_trees, preparation
from fork_liveness import accepted_losses
from holdings_only_parent import children, completions, normalize_on
from packet_branch_point import from_tips, layout, packet, shapes
from two_sided_receiver import holdings


def measure(rows, pairs):
    # The archived M1 producer/flat verifier do not receive a parent map.
    return {(u, v): len(packet(rows, u, v)) - 1 for u, v in pairs}


def reduced_measurement(rows, palette):
    """Measure one orientation per pair and both orientations along a star."""
    palette = tuple(palette)
    anchor = palette[0]
    pairs = list(combinations(palette, 2)) + [(v, anchor) for v in palette[1:]]
    measured = measure(rows, pairs)
    # Count(target,source) minus the reverse equals the source-target footprint size difference.
    offsets = {anchor: 0}
    for v in palette[1:]:
        offsets[v] = measured[anchor, v] - measured[v, anchor]
    matrix = dict(measured)
    for u, v in combinations(palette, 2):
        matrix[v, u] = measured[u, v] - offsets[v] + offsets[u]
    return matrix, len(measured)


def tip(color):
    return ("tip", color)


def hub(descendants):
    return ("hub", tuple(sorted(descendants)))


def inverse(palette, count):
    """Only the palette and scalar directed counts enter this decoder. At least two colors reach tips."""
    used = frozenset(v for v in palette if any(count[u, v] > 0 for u in palette if u != v))
    if len(used) < 2:
        raise ValueError("requires at least two represented tip colors")
    height = {v: max(count[u, v] for u in used if u != v) for v in used}
    common = {(u, v): height[v] - count[u, v] for u, v in permutations(used, 2)}
    assert all(value >= 0 and value == common[v, u] for (u, v), value in common.items())
    depth = {}
    for (v, u), level in common.items():
        group = frozenset(w for w in used if w == v or common[v, w] >= level)
        assert depth.setdefault(group, level) == level
    assert depth[used] == 0
    parents = {}
    for group in depth:
        if group == used:
            continue
        parent = min((larger for larger in depth if group < larger), key=len)
        assert depth[group] == depth[parent] + 1
        parents[group] = parent
    tips = {g: [] for g in depth}
    copies = {}
    for v in used:
        owner = min((g for g in depth if v in g), key=len)
        copies[v] = height[v] - depth[owner]
        assert copies[v] >= 1
        tips[owner].extend([tip(v)] * copies[v])

    def build(group):
        descendants = tips[group] + [build(g) for g, p in parents.items() if p == group]
        assert 2 <= len(descendants) <= 4
        return hub(descendants)

    return build(used), depth, copies


def reference(rows, parent):
    nodes = children(parent)

    def visit(site):
        if nodes[site]:
            return hub([visit(i) for i in nodes[site]])
        value, = rows[site]
        return tip(value)

    return visit(parent.index(-1))


def check(rows, parent):
    palette = sorted(rows[parent.index(-1)])
    counts = measure(rows, permutations(palette, 2))
    reduced, queries = reduced_measurement(rows, palette)
    assert reduced == counts
    observed, depths, copies = inverse(palette, reduced)
    assert observed == reference(rows, parent)
    return counts, depths, copies, queries


def census(k, max_size):
    stats = Counter()
    for size in range(3, max_size + 1):
        for shape in shapes(size):
            parent = layout(shape)
            ntips = sum(not kids for kids in children(parent))
            for color in product(range(k), repeat=ntips):
                rows, _ = from_tips(parent, color, k)
                stats["shape_color_assignments"] += 1
                if len(set(color)) < 2 or len(completions(rows)) != 1:
                    continue
                assert completions(rows) == (parent,)
                counts, ds, copies, _ = check(rows, parent)
                stats["verified_trees"] += 1
                stats["directed_counts"] += len(counts)
                stats["root_only_color_present"] += int(len(copies) < k)
                stats["repeated_tip_color"] += int(max(copies.values()) > 1)
                stats["internal_edges_present"] += int(len(ds) > 1)
    return dict(palette=k, max_sites=max_size, counts=dict(stats))


def worked():
    rows = preparation(4)
    parent, = decoded_trees(rows)
    counts, depths, copies, queries = check(rows, parent)
    assert Counter(counts.values()) == {2: 8, 3: 48}
    assert copies == {i: 2 for i in range(8)}
    assert sorted(depths.values()) == [0, 1, 1, 1, 1]
    normalized = normalize_on(rows, parent)
    completions_after = decoded_trees(normalized)
    assert completions_after == assignment_check(normalized) and len(completions_after) == 256
    after_counts = measure(normalized, permutations(range(8), 2))
    inferred, _, after_copies = inverse(range(8), after_counts)
    reference_types = {reference(normalized, p) for p in completions_after}
    assert inferred in reference_types and len(reference_types) == 16
    internal_counts = {sum(bool(kids) for kids in children(p)) for p in completions_after}
    assert internal_counts == set(range(5, 10))
    return dict(initial_sites=len(rows), full_queries=len(counts), measured_queries_sufficient=queries,
                response_histogram=dict(sorted(Counter(counts.values()).items())),
                clusters=[dict(colors=sorted(g), depth=depths[g]) for g in sorted(depths, key=lambda g: (len(g), sorted(g)))],
                copies=copies, after_same_rows_named_trees=len(completions_after),
                after_same_counts_distinct_color_preserving_shapes=len(reference_types),
                after_possible_internal_site_counts=sorted(internal_counts), after_decoder_effective_tip_weights=after_copies)


def deep(levels):
    shape = ((), (), ())
    for _ in range(levels - 1):
        shape = (shape, (), (), ())
    parent = layout(shape)
    ntips = sum(not kids for kids in children(parent))
    colors = [0, 0] + list(range(1, ntips - 1))
    k = len(set(colors))
    rows, _ = from_tips(parent, colors, k)
    assert assignment_check(rows) == {parent}
    counts, depths, copies, queries = check(rows, parent)
    return dict(internal_levels=levels, sites=len(rows), palette=k, measured=queries, full=len(counts),
                deepest_recovered_internal_depth=max(depths.values()), repeated_color_copies=copies[0])


def first_event_readout():
    rows = preparation(4)
    parent, = decoded_trees(rows)

    def signature(state):
        return tuple(sorted(sum(x in row for row in state) for x in rows[0]))

    start = signature(rows)
    normalized = signature(normalize_on(rows, parent))
    assert start == (4,) * 8 and normalized == (3,) * 4 + (5,) * 4
    expected = {"within": (4,) * 7 + (6,), "cross": (4,) * 7 + (7,)}
    totals = Counter()
    for u, v in permutations(range(8), 2):
        end = tuple(map(frozenset, packet(rows, u, v)[-1]))
        name = "within" if u // 2 == v // 2 else "cross"
        assert signature(end) == expected[name]
        totals[name] += 1
    assert len({start, normalized, *expected.values()}) == 4
    # A known starting tree can support a real closed history. This is an existence
    # witness; uniqueness of reconstruction at the intermediate tables is unnecessary.
    mid = tuple(map(frozenset, packet(rows, 0, 1)[-1]))
    changed = [i for i, r in enumerate(mid) if r != rows[i]]
    for i in changed:
        rec = accepted_losses(mid, parent)[i, 0]
        mid = holdings(rec["after"], len(rows))
    assert mid == rows and len(changed) == 2
    return dict(start=start, normalization=normalized, within_packet=expected["within"],
                cross_packet=expected["cross"], counted_packets=dict(totals),
                complete_calls_returning_to_identical_start=1 + len(changed))


def direction_control():
    # Retain the same six labeled tips; put the root at opposite ends of one internal edge.
    left = ((), (), (), ((), (), ()))
    right = (((), (), ()), (), (), ())
    p, q = layout(left), layout(right)
    a, _ = from_tips(p, range(6), 6)
    b, _ = from_tips(q, range(6), 6)
    assert completions(a) == (p,) and completions(b) == (q,)
    m, *_ = check(a, p)
    n, *_ = check(b, q)
    assert reference(a, p) != reference(b, q)
    assert all(m[u,v] + m[v,u] == n[u,v] + n[v,u] for u,v in combinations(range(6), 2))
    assert (m[0,3], m[3,0]) == (2, 1) and (n[0,3], n[3,0]) == (1, 2)
    rows, _ = from_tips(layout(((), (), ())), range(3), 3)
    after = tuple(map(frozenset, packet(rows, 0, 1)[-1]))
    fresh = len(packet(rows, 2, 0)) - 1
    successive = len(packet(after, 2, 0)) - 1
    assert (fresh, successive) == (1, 2)
    return dict(symmetric_pair_sums_equal=True, left_directed_example=[m[0,3], m[3,0]],
                right_directed_example=[n[0,3], n[3,0]], fresh_count=fresh,
                sequential_count_after_another_packet=successive)


if __name__ == "__main__":
    print(json.dumps(dict(census=[census(2, 7), census(3, 7), census(4, 6)],
                          balanced=worked(), depth_controls=[deep(i) for i in (2, 3, 4)],
                          controls=direction_control(), first_event=first_event_readout()),
                     sort_keys=True, indent=2))
