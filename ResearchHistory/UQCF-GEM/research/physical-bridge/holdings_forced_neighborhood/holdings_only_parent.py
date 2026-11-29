"""Recover each tree from holdings at call boundaries and audit the three original workers."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations
import json
from random import Random

from fork_liveness import accepted_losses
from reconstructed_copy import parent_search
from replay import producer, verifier
from two_sided_receiver import holdings
from write import case, clone_verifier, produce, tau


def preparation(n, paired):
    # Row indices are physical site names. No edges or target ranks leave this function.
    local = [set(range(n)), {0, 1}, {0}] + [{i} for i in range(2, n)]
    external = []
    k = n
    for _ in range(3):
        if paired:
            external.extend(({k, k + 1}, {k}, {k + 1}))
            k += 2
        else:
            external.append({k})
            k += 1
    return tuple(map(frozenset, [set(range(k))] + local + external))


def unpack(bits, size):
    return tuple(frozenset(x for x, column in enumerate(bits) if column & (1 << i))
                 for i in range(size))


def children(parents):
    return tuple(tuple(i for i, p in enumerate(parents) if p == v) for v in range(len(parents)))


def independent_blocks(rows):
    """Choose disjoint child blocks in a rooted tree, including equal-row alternatives."""
    roots = [i for i, row in enumerate(rows) if all(r <= row for r in rows)]
    found = set()
    for root in roots:
        sites = set(range(len(rows))) - {root}
        possible = {p: {i for i in sites if i != p and rows[i] <= rows[p]}
                    for p in range(len(rows))}
        hubs = sorted((p for p in sites if len(possible[p]) >= 2),
                      key=lambda p: (len(possible[p]), p))

        def assign(index, free, edges):
            if index == len(hubs):
                if not (2 <= len(free) <= 4 and free <= possible[root]):
                    return
                parents = dict(edges + [(i, root) for i in free])
                for leaf in sites:
                    visited = set()
                    at = leaf
                    while at != root:
                        if at in visited:
                            return
                        visited.add(at)
                        at = parents[at]
                found.add(tuple(parents.get(i, -1) for i in range(len(rows))))
                return
            p = hubs[index]
            assign(index + 1, free, edges)
            pool = sorted(free & possible[p])
            for size in range(2, min(4, len(pool)) + 1):
                for block in combinations(pool, size):
                    assign(index + 1, free.difference(block), edges + [(i, p) for i in block])

        assign(0, sites, [])
    return found


@lru_cache(None)
def completions(rows):
    roots = [i for i in range(len(rows)) if all(s <= rows[i] for s in rows)]
    result = set()
    for root in roots:
        order = [root] + [i for i in range(len(rows)) if i != root]
        for parent in parent_search(tuple(rows[i] for i in order)):
            mapped = [-1] * len(rows)
            for pos, p in enumerate(parent[1:], 1):
                mapped[order[pos]] = order[p]
            result.add(tuple(mapped))
    assert result == independent_blocks(rows)
    return tuple(sorted(result))


def unique(rows):
    parent, = completions(rows)
    return parent


def normalize(rows, reverse=False, frames=False):
    return normalize_on(rows, unique(rows), reverse, frames)


def normalize_on(rows, parent, reverse=False, frames=False):
    nodes = children(parent)
    sequence = []

    def visit(site):
        sequence.append(site)
        return tuple(visit(i) for i in sorted(nodes[site], reverse=reverse))

    shape = visit(parent.index(-1))
    palette = sorted(set.union(*map(set, rows)), reverse=reverse)
    encoded = [sum(1 << j for j, site in enumerate(sequence) if x in rows[site]) for x in palette]
    q = verifier.profile_check(shape, len(palette), encoded)
    goal = verifier.model(shape, q, len(palette))[2]
    path = producer.normalize(encoded, shape, len(palette), q)
    verifier.path_check(shape, len(palette), q, path, encoded, goal)
    def decode(frame):
        reordered = unpack(frame, len(rows))
        physical = [None] * len(rows)
        for j, site in enumerate(sequence):
            physical[site] = frozenset(palette[x] for x in reordered[j])
        return tuple(physical)

    return [decode(frame) for frame in path] if frames else decode(path[-1])


@lru_cache(None)
def cover(family):
    return clone_verifier.covering_number(family)


def targets(rows, nodes):
    return {p: cover(tuple(rows[i] for i in kids)) for p, kids in enumerate(nodes) if kids}


def m4_on_tree(rows, parent, u, v, diagnostics=None):
    """Physical site zero is the root for all calls to the flat archive in this replay."""
    assert parent[0] == -1
    matrix = [sorted(row) for row in rows]
    request = case("M4", "clone_sequence", len(rows[0]), [1] * len(rows), tau(matrix),
                   matrix, {"operations": [[u, v]]})
    record = produce(request)
    errors = clone_verifier.verify_record(request, record)
    if record["status"] == "REFUSED":
        assert record["path"] == [matrix] and errors == ["unjustified sufficient-condition refusal"]
        assert len({(r - {v}) | {u} for r in rows if v in r and u not in r}) > sum(
            u in r and v not in r for r in rows)
        return rows, "producer_refusal"
    assert record["status"] == "PASS" and not errors, errors
    nodes = children(parent)
    issues = clone_verifier.verify_nested(record["path"], nodes, targets(rows, nodes), len(rows[0]))
    if diagnostics is not None:
        diagnostics["nested_verifier_errors"] = sorted(set(issues))
    return tuple(map(frozenset, record["path"][-1])), "nested_rejection" if issues else "admitted"


def stock_inventory(rows):
    counted = Counter()
    parent = unique(rows)
    changes = []
    for u, v in permutations(sorted(rows[0]), 2):
        end, status = m4_on_tree(rows, parent, u, v)
        if status == "admitted":
            status = "stationary" if end == rows else "change"
            if status == "change":
                changes.append([u, v, [i for i in range(len(rows)) if end[i] != rows[i]]])
        counted[status] += 1
    return dict(counted), changes


def order_bound(rows):
    """Overapproximate label tie orders and all site storage orders. Never assume DFS numbering."""
    parent = unique(rows)
    nodes = children(parent)
    q = targets(rows, nodes)
    palette = rows[parent.index(-1)]

    def reason(state):
        if any(not state[i] <= state[p] for i, p in enumerate(parent) if p != -1):
            return "nesting"
        if sum(abs(q[p] - cover(tuple(state[i] for i in nodes[p]))) for p in q) > 1:
            return "cover_excursion"
        return None

    counts = Counter()
    for u, v in permutations(sorted(palette), 2):
        slots = [i for i, row in enumerate(rows) if u in row and v not in row]
        demands = sorted({(r - {v}) | {u} for r in rows if v in r and u not in r},
                         key=lambda row: (len(row), tuple(sorted(row))))
        if len(demands) > len(slots):
            counts["refused_pairs"] += 1
            continue
        for ordered in permutations(slots):
            for needs in permutations(demands):
                if list(map(len, needs)) != sorted(map(len, needs)):
                    continue
                partials = [rows]
                for j, i in enumerate(ordered):
                    state = list(partials[-1])
                    state[i] = needs[j] if j < len(needs) else palette
                    partials.append(tuple(state))
                end = partials[-1]
                if end == rows:
                    counts["stationary_schedules"] += 1
                    continue
                boundary = reason(end)
                if boundary:
                    counts["endpoint_" + boundary] += 1
                    continue
                # M4 clips a rank peak only on a return to the entry rank.
                # A componentwise monotone path cannot have such a peak. Its
                # completed slot replacements therefore remain in the archived path.
                increasing = all(a <= b for a, b in zip(rows, end))
                decreasing = all(a >= b for a, b in zip(rows, end))
                assert increasing or decreasing, (u, v, "unclassified nonmonotone clone")
                violation = next((reason(step) for step in partials[1:-1] if reason(step)), None)
                assert violation, (u, v, "possible changing clone requires stock replay")
                counts["interior_" + violation] += 1
    return dict(sorted(counts.items()))


def decoded_class(rows, parent, p, tips, n, width):
    nodes = children(parent)
    root = parent.index(-1)
    outer = nodes[root]
    active_colors = [next(iter(rows[i])) for i in tips]
    assert all(len(rows[i]) == 1 for i in tips)
    assert len(set(active_colors)) == width and len(tips) == n
    assert all(rows[i] == frozenset.union(*(rows[j] for j in nodes[i])) for i in outer)
    assert all(rows[i].isdisjoint(rows[j]) for i, j in combinations(outer, 2))
    assert all(len(nodes[i]) == 2 and len(rows[i]) == 2
               and all(len(rows[j]) == 1 for j in nodes[i]) for i in outer if i != p)
    assert len(rows[p]) == width


def renaming_check(rows):
    baseline = unique(rows)
    rng = Random(186)
    for _ in range(12):
        order = list(range(len(rows)))
        palette = sorted(rows[0])
        rng.shuffle(order)
        rng.shuffle(palette)
        renamed = tuple(frozenset(palette[x] for x in rows[i]) for i in order)
        expected = tuple(-1 if baseline[i] == -1 else order.index(baseline[i]) for i in order)
        assert unique(renamed) == expected


def interruption():
    rows = preparation(3, True)
    parent = unique(rows)
    cuts = accepted_losses(rows, parent)
    paths = [normalize(holdings(cuts[2, x]["after"], len(rows)), frames=True) for x in (1, 0)]
    low, high = paths
    assert all(unique(frame) == parent for path in paths for frame in path)
    assert low[2] == high[-1] and high[2] == low[0]
    assert normalize(low[2]) == high[-1]
    assert len(low[-1][1]) == 2 and len(high[-1][1]) == 3
    assert unique(high[1]) == parent and len(normalize(high[1])[1]) == 2
    rows4 = preparation(4, True)
    original = unique(rows4)
    cut = holdings(accepted_losses(rows4, original)[2, 1]["after"], len(rows4))
    frame = normalize(cut, frames=True)[2]
    alternatives = completions(frame)
    assert len(alternatives) == 2
    endings = [normalize_on(frame, alternative) for alternative in alternatives]
    assert endings[0] != endings[1] and {len(end[3]) for end in endings} == {1, 2}
    return dict(three_tip_frames=list(map(len, paths)), all_these_frames_have_the_same_unique_tree=True,
                low_frame_two_equals_entire_settled_high_table=True,
                resume_low_parent_width=2, restart_at_low_frame_two_width=3,
                high_frame_two_equals_postcut_low=True, restart_at_high_frame_one_width=2,
                four_tip_low_frame_two_trees=alternatives,
                four_tip_W_widths_on_restart=[len(end[3]) for end in endings])


def protected(n):
    rows = preparation(n, True)
    parent = unique(rows)
    choices = accepted_losses(rows, parent)
    renaming_check(rows)
    source, = {i for i, _ in choices}
    p = parent[source]
    assert set(choices) == {(source, 0), (source, 1)} and rows[source] == {0, 1}
    tips = children(parent)[p]
    assert rows[source] & frozenset.union(*(rows[i] for i in tips if i != source)) == {0}
    # A fifth root child permits a bypass and creates an additional raw withdrawal.
    bypass = list(parent)
    bypass[tips[-1]] = parent.index(-1)
    assert all(rows[i] <= rows[j] for i, j in enumerate(bypass) if j != -1)
    assert all(len(kids) != 1 for kids in children(bypass))
    extra = set(accepted_losses(rows, tuple(bypass))) - set(choices)
    assert extra == {(p, next(iter(rows[tips[-1]])))}
    first_counts, first_changes = stock_inventory(rows)
    arms = []
    for removed in (1, 0):
        rec = choices[source, removed]
        cut = holdings(rec["after"], len(rows))
        assert unique(cut) == parent
        width = n - int(removed == 1)
        assert rec["trigger"] == (removed == 0) and rec["delta_h"] == 0
        assert tuple((rec["tau_before"], rec["tau_after"])) == (n - 1, width)
        low_choices = accepted_losses(cut, unique(cut))
        assert set(low_choices) == ({(p, 1)} if removed == 1 else set())
        compact = holdings(low_choices[p, 1]["after"], len(rows)) if low_choices else cut
        assert unique(compact) == parent and not accepted_losses(compact, parent)
        decoded_class(compact, parent, p, tips, n, width)
        stock = {}
        bound = {}
        for label, state in (("post_cut", cut), ("after_available_withdrawal", compact),
                             ("normalized", normalize(cut)), ("reverse_normalized", normalize(cut, True))):
            assert unique(state) == parent
            count, changes = stock_inventory(state)
            assert not changes
            stock[label] = count
            bound[label] = order_bound(state)
            if label.endswith("normalized"):
                decoded_class(state, parent, p, tips, n, width)
                assert not accepted_losses(state, unique(state))
                assert [i for i, kids in enumerate(children(unique(state)))
                        if i != parent.index(-1) and len(kids) == n] == [p]
        arms.append(dict(removed=removed, trigger=rec["trigger"], before_parent_width=len(cut[p]),
                         stored_parent_width=width, remaining_atomic_options=sorted(low_choices),
                         tree_count_at_each_tested_return=1, stock_m4=stock, all_orders=bound))
    return dict(sites=len(rows), palette=len(rows[0]), active_tips=n, inferred_parents=parent,
                initial_atomic_choices=sorted(choices), parent_of_forced_source=p, initial_m4=first_counts,
                initial_changing_clone_sites=first_changes, arbitrary_site_label_renamings_checked=12,
                additional_atomic_choice_at_arity_five=sorted(extra), arms=arms)


def controls():
    shallow = []
    for n in (3, 4):
        rows = preparation(n, False)
        parent = unique(rows)
        s, = {i for i, _ in accepted_losses(rows, parent)}
        for removed in (1, 0):
            cut = holdings(accepted_losses(rows, parent)[s, removed]["after"], len(rows))
            end = normalize(cut)
            assert unique(cut) == unique(end) == parent
            p = parent[s]
            assert len(end[p]) == n - int(removed == 1)
            if removed == 1:
                u, v = n - 1, max(rows[0])
                other, status = m4_on_tree(end, parent, u, v)
                assert status == "admitted" and other != end
                maps = completions(other)
                roots = sorted({m.index(-1) for m in maps})
                assert len(roots) == 2
                shallow.append(dict(active_tips=n, first_scope_widths=[n - 1, n],
                                    clone=[u, v], possible_roots=roots, compatible_trees=len(maps)))
    rows = preparation(3, True)
    parent = unique(rows)
    other, status = m4_on_tree(rows, parent, 2, 1)
    assert status == "admitted" and unique(other) == parent
    changed = [i for i in range(len(rows)) if rows[i] != other[i]]
    assert changed == [4] and rows[2] == other[2]
    end = normalize(other)
    maps = completions(end)
    hubs = {next(i for i, kids in enumerate(children(m)) if len(kids) == 3) for m in maps}
    assert len(end[1]) == 1 and len(maps) == len(hubs) == 4
    low_cut = holdings(accepted_losses(rows, parent)[2, 1]["after"], len(rows))
    compact = normalize(low_cut)
    # Put both duplicate singleton slots before P in the actual flat worker.
    order = [0, 2, 4, 1] + [i for i in range(len(rows)) if i not in (0, 2, 4, 1)]
    shuffled = tuple(compact[i] for i in order)
    decoded = unique(shuffled)
    interior = {}
    endpoint, verdict = m4_on_tree(shuffled, decoded, 0, 2, diagnostics=interior)
    assert verdict == "nested_rejection" and interior["nested_verifier_errors"] == ["native nesting"]
    assert all(endpoint[i] <= endpoint[p] for i, p in enumerate(decoded) if p != -1)
    nodes = children(decoded)
    initial_q, final_q = targets(shuffled, nodes), targets(endpoint, nodes)
    assert sum(abs(q - final_q[p]) for p, q in initial_q.items()) == 1
    interior.update(operation=[0, 2], physical_site_order=order, endpoint_nested=True,
                    endpoint_total_rank_deviation=1)
    return dict(original_sparse_controls=shallow, valid_endpoint_invalid_path=interior, third_possible_record=dict(
        call=[2, 1], changed_site=4, before=sorted(rows[4]), after=sorted(other[4]),
        named_source_unchanged=True, parent_width_after_normalization=1,
        compatible_trees_after_normalization=len(maps), possible_active_parents=sorted(hubs)))


if __name__ == "__main__":
    print(json.dumps(dict(protected=[protected(n) for n in (3, 4)], controls=controls(),
                          interruption=interruption()),
                     indent=2, sort_keys=True))
