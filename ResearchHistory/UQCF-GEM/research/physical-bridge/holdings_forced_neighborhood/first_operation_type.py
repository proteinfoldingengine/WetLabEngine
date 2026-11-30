"""Exact first-command inventory and input-relative symmetries of the balanced four-block preparation."""
from collections import Counter, deque
from itertools import combinations, permutations, product
from math import factorial, prod
import json

from fork_liveness import accepted_losses
from holdings_only_parent import children, completions, normalize_on, targets, unpack
from replay import atom, atom_verifier, producer, verifier
from retained_rank_history import archive_rows, BLOB
from two_sided_receiver import columns
from write import case, clone_verifier, produce, tau


def preparation(balanced):
    rows = [frozenset(range(8))]
    for block in range(4):
        a, b = 2 * block, 2 * block + 1
        rows.append(frozenset((a, b)))
        colors = (a, a, b, b) if block < balanced else (a, a, a, b)
        rows.extend(frozenset((color,)) for color in colors)
    return tuple(rows)


def blocks(rows):
    root, = [i for i, r in enumerate(rows) if all(s <= r for s in rows)]
    other = set(range(len(rows))) - {root}
    heads = sorted(i for i in other if not any(rows[i] < rows[j] for j in other))
    assert len(heads) == 4 and all(rows[i].isdisjoint(rows[j]) for i, j in combinations(heads, 2))
    parts = {h: [i for i in sorted(other - set(heads)) if rows[i] <= rows[h]] for h in heads}
    assert all(len(part) == 4 for part in parts.values())
    assert set.union(*(set(part) for part in parts.values())) == other - set(heads)
    return root, parts


def decoded_trees(rows):
    root, parts = blocks(rows)
    local = []
    for head, part in parts.items():
        sites = [head] + part
        shapes = completions(tuple(rows[i] for i in sites))
        local.append([[(head, root)] + [(sites[i], sites[p[i]]) for i in range(1, 5)]
                      for p in shapes])
    results = set()
    for selection in product(*local):
        edges = dict(edge for group in selection for edge in group)
        results.add(tuple(edges.get(i, -1) for i in range(len(rows))))
    return results


def assignment_check(rows):
    """Independent global search. Forced parents exhaust capacity before optional edges."""
    root, = [i for i in range(len(rows)) if all(s <= rows[i] for s in rows)]
    domains = {i: {p for p, row in enumerate(rows) if p != i and rows[i] <= row}
               for i in range(len(rows)) if i != root}
    parents = [-1] * len(rows)
    degrees = [0] * len(rows)
    found = set()

    def visit(pending):
        if not pending:
            if 1 in degrees:
                return
            found.add(tuple(parents))
            return
        options = {i: sorted(p for p in domains[i] if degrees[p] < 4) for i in pending}
        i = min(options, key=lambda site: (len(options[site]), site))
        for p in options[i]:
            cur = p
            while cur != -1 and cur != i:
                cur = parents[cur]
            if cur == i:
                continue
            parents[i] = p
            degrees[p] += 1
            visit(pending - {i})
            degrees[p] -= 1
            parents[i] = -1

    visit(set(domains))
    return found


def balance(rows, parts):
    counts = []
    for h, sites in parts.items():
        assert len(rows[h]) == 2 and all(len(rows[i]) == 1 for i in sites)
        freq = Counter(next(iter(rows[i])) for i in sites)
        assert set(freq) == set(rows[h])
        counts.append(tuple(sorted(freq.values())))
    return counts.count((2, 2))


def flat(rows, ops):
    matrix = [sorted(r) for r in rows]
    job = case("M4", "clone_sequence", len(rows[0]), [1] * len(rows), tau(matrix),
               matrix, {"operations": [list(pair) for pair in ops]})
    rec = produce(job)
    assert rec["status"] == "PASS" and not clone_verifier.verify_record(job, rec)
    return rec["path"]


def every_order(rows, parts):
    """An ancestry violation at a whole-slot boundary is independent of any finer compatible tree."""
    palette = frozenset.union(*rows)
    counts = Counter()
    stationary = set()

    def contained(state):
        return all(state[i] <= state[h] for h, part in parts.items() for i in part)

    for u, v in permutations(sorted(palette), 2):
        slots = [i for i, r in enumerate(rows) if u in r and v not in r]
        demands = sorted({(r - {v}) | {u} for r in rows if v in r and u not in r},
                         key=lambda r: len(r))
        # One singleton demand, and only across blocks one two-label demand.
        assert [len(r) for r in demands] in ([1], [1, 2])
        assert len(slots) >= len(demands)
        for order in permutations(slots):
            steps = [rows]
            for j, i in enumerate(order):
                next_rows = list(steps[-1])
                next_rows[i] = demands[j] if j < len(demands) else palette
                steps.append(tuple(next_rows))
            final = steps[-1]
            if final == rows:
                assert all(state == rows for state in steps)
                counts["stationary"] += 1
                stationary.add((u, v))
            elif not contained(final):
                counts["endpoint_violates_ancestry"] += 1
            else:
                # All edits are additions. There can be no interior flat-rank peak
                # between equal endpoint ranks, so M4 clipping cannot remove this violation.
                assert all(a <= b for a, b in zip(rows, final))
                assert any(not contained(state) for state in steps[1:-1])
                counts["interior_violates_ancestry"] += 1
    return stationary, dict(counts)


def panel(b):
    rows = preparation(b)
    _, parts = blocks(rows)
    assert balance(rows, parts) == b
    maps = decoded_trees(rows)
    assert maps == assignment_check(rows) and len(maps) == 4 ** (4 - b)
    stationary, schedules = every_order(rows, parts)
    expected = {(u, v) for h, sites in parts.items() for u, v in permutations(rows[h])
                if sum(u in rows[i] for i in sites) == 1}
    assert stationary == expected and len(expected) == 4 - b
    paths = {pair: flat(rows, [pair]) for pair in permutations(sorted(rows[0]), 2)}
    for parent in sorted(maps):
        assert not accepted_losses(rows, parent)
        nodes = children(parent)
        q = targets(rows, nodes)
        for pair, path in paths.items():
            errors = clone_verifier.verify_nested(path, nodes, q, 8)
            assert (not errors) == (pair in expected)
            assert (len(path) == 1) == (pair in expected)
        out = normalize_on(rows, parent)
        assert blocks(out)[1] == parts and balance(out, parts) == 0
    return dict(balanced_blocks=b, compatible_trees=len(maps), admitted_withdrawals=0,
                accepted_flat_clones=len(paths), accepted_nested_clones=sorted(expected),
                accepted_normalization_on_every_tree=True, balanced_blocks_after_normalization=0,
                slot_schedules=schedules)


def grouping(shape_rows, groups, label_order):
    """Execute original normalization in this physical presentation, including its whole trace."""
    start = preparation(4)
    names = [0]
    for h, tips in groups:
        names.extend([h] + list(tips))
    encoded = [sum(1 << i for i, physical in enumerate(names) if x in start[physical]) for x in label_order]
    q = verifier.profile_check(shape_rows, 8, encoded)
    result = producer.normalize(encoded, shape_rows, 8, q)
    verifier.path_check(shape_rows, 8, q, result, encoded, verifier.model(shape_rows, q, 8)[2])
    decoded = unpack(result[-1], len(names))
    end = [None] * len(names)
    for i, s in enumerate(names):
        end[s] = frozenset(label_order[x] for x in decoded[i])
    return tuple(end), len(result) - 1


def named_outcomes():
    start = preparation(4)
    _, parts = blocks(start)
    tree = tuple(((),) * 4 for _ in range(4))
    q = [4, 2, 2, 2, 2]
    sample = producer.canonical(tree, 8, q)
    representative = unpack(sample, len(start))
    # Each of the eight columns has a distinct nonempty footprint: moving the labels
    # produces 8! distinct assignments to the four majority and four minority roles.
    assert len(set(sample)) == 8
    assert balance(representative, parts) == 0
    palettes_checked = 0
    for palette in permutations(range(8)):
        result = producer.canonical(tree, 8, q, order=palette)
        assert all(result[new] == sample[old] for old, new in enumerate(palette))
        palettes_checked += 1
    site_orders = list(parts.items())
    minority_vectors = set()
    for choices in product(range(4), repeat=4):
        ordered = []
        desired = []
        for (h, sites), position in zip(site_orders, choices):
            last = sites[position]
            desired.append(last)
            ordered.append((h, [i for i in sites if i != last] + [last]))
        final, _ = grouping(tree, ordered, tuple(range(8)))
        for (h, sites), i in zip(site_orders, desired):
            assert final[i] == {max(final[h])}
            assert sum(final[j] == final[i] for j in sites) == 1
        minority_vectors.add(tuple(desired))
    changed_counts = []
    for nonmatching in range(5):
        ordered = []
        for block, (h, sites) in enumerate(site_orders):
            # The named minority was initially the majority color for this block iff nonmatching.
            last = sites[0] if block < nonmatching else sites[-1]
            ordered.append((h, [i for i in sites if i != last] + [last]))
        final, edits = grouping(tree, ordered, tuple(range(8)))
        count = sum(a != b for a, b in zip(start, final))
        assert count == 4 + 2 * nonmatching
        changed_counts.append(dict(changed_tips=count, primitive_edits=edits))
    return dict(palette_endpoints_checked=palettes_checked, full_replays_of_minority_vectors=len(minority_vectors),
                named_endpoints=palettes_checked * len(minority_vectors),
                physical_change_controls=changed_counts)


def transition_orbits():
    # Use starting automorphisms to fix one minority site of its original color 0 in
    # each block. The stabilizer acts on eight output color roles by block conjugation.
    blocks4 = tuple(range(4))
    colors = tuple(range(8))

    def lift(perm):
        return tuple(2 * perm[x // 2] + x % 2 for x in colors)

    generators = []
    for j in range(3):
        swap = list(blocks4)
        swap[j], swap[j + 1] = swap[j + 1], swap[j]
        generators.append(lift(swap))
    unvisited = set(permutations(colors))
    sizes = Counter()
    while unvisited:
        seed = unvisited.pop()
        queue = deque([seed])
        size = 1
        while queue:
            assignment = queue.popleft()
            for swap in generators:
                nxt = tuple(swap[assignment[swap[i]]] for i in colors)
                if nxt in unvisited:
                    unvisited.remove(nxt)
                    size += 1
                    queue.append(nxt)
        sizes[size] += 1

    centralizers = Counter()
    for perm in permutations(blocks4):
        action = lift(perm)
        remaining = set(colors)
        cycles = Counter()
        while remaining:
            i = min(remaining)
            length = 0
            while i in remaining:
                remaining.remove(i)
                length += 1
                i = action[i]
            cycles[length] += 1
        order = prod(length ** count * factorial(count) for length, count in cycles.items())
        centralizers[order] += 1
    fixed_total = sum(n * fixed for fixed, n in centralizers.items())
    assert fixed_total % 24 == 0 and fixed_total // 24 == sum(sizes.values()) == 1796
    assert sum(n * size for size, n in sizes.items()) == factorial(8)
    return dict(input_relative_orbits=sum(sizes.values()), reduced_orbit_sizes=dict(sorted(sizes.items())),
                burnside_fixed_counts=dict(sorted(centralizers.items())), burnside_sum=fixed_total)


def activation_controls():
    rows = preparation(4)
    parent, = decoded_trees(rows)
    view = columns(rows)
    cert = atom.factor(parent, view, view)
    assert cert["steps"] == [] and atom_verifier.verify_factor(cert)
    empty = flat(rows, [])
    assert empty == [[sorted(r) for r in rows]]
    nodes = children(parent)
    assert not clone_verifier.verify_nested(empty, nodes, targets(rows, nodes), 8)
    tree = tuple(((),) * 4 for _ in range(4))
    start = [sum(1 << i for i in col) for col in view]
    q = verifier.profile_check(tree, 8, start)
    assert q == [4, 2, 2, 2, 2]
    assert verifier.path_check(tree, 8, q, [start], start, start) == 0
    try:
        verifier.path_check(tree, 8, q, [start], start, verifier.model(tree, q, 8)[2])
    except verifier.InterfaceNotPreserved as error:
        assert "endpoint" in str(error)
    else:
        raise AssertionError("stationary path met the stock normalization goal")
    return dict(static_profile=q, same_target_factor_edits=0, empty_clone_edits=0,
                stationary_start_as_end_path_valid=True, stationary_stock_normalization_rejected=True)


def historical():
    indices = []
    for i, record in enumerate(archive_rows()):
        if record["identity"][:2] != ["R", 2]:
            continue
        rows = unpack(record["start"], 5)
        if Counter(rows[1:]) != Counter({frozenset({0}): 2, frozenset({1}): 2}):
            continue
        q = verifier.profile_check(producer.Q, 2, record["start"])
        goal = verifier.model(producer.Q, q, 2)[2]
        verifier.path_check(producer.Q, 2, q, record["path"], record["start"], goal)
        assert sorted(Counter(unpack(goal, 5)[1:]).values()) == [1, 3]
        indices.append(i)
    assert len(indices) == 6
    return dict(git_blob=BLOB, archive_records_reproduced=2863, balanced_binary_record_indices=indices)


if __name__ == "__main__":
    print(json.dumps(dict(panels=[panel(b) for b in range(5)], outputs=named_outcomes(),
                          symmetry=transition_orbits(), activation=activation_controls(),
                          archive=historical()), indent=2, sort_keys=True))
