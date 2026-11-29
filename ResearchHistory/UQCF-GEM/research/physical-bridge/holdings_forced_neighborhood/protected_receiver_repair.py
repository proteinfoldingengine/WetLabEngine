"""Test whether restoring the old rank requires changing a nominated receiver."""
from collections import Counter, deque
from itertools import permutations, product
import json

from anchored_withdrawal import all_completions
from write import clone_verifier
from exchange_boundary import difference, native_errors, nodes_of, profile, swap
from first_return_geometry import direct_rank, excursion, neighbor_states
from two_sided_receiver import admitted, branches_at, distance, layout, replay


def protected_census(m, k):
    # Multi-source search from every exact state, with updates to frozen rows omitted.
    ranks = {r: direct_rank(r, k) for r in product(range(1, 1 << k), repeat=m)}
    graph = {r: [] for r, rank in ranks.items() if rank >= m - 1}
    exact = {r for r, rank in ranks.items() if rank == m}
    for r in graph:
        for s in neighbor_states(r, k):
            if s in graph:
                i, = [i for i in range(m) if r[i] != s[i]]
                graph[r].append((i, s))
    total = recovered = 0
    for frozen_mask in range(1 << m):
        frozen = [i for i in range(m) if (frozen_mask >> i) & 1]
        queue = deque(exact)
        seen = set(exact)
        while queue:
            r = queue.popleft()
            for i, s in graph[r]:
                if i not in frozen and s not in seen:
                    seen.add(s)
                    queue.append(s)
        for rows in graph:
            union = 0
            disjoint = True
            for i in frozen:
                if rows[i] & union:
                    disjoint = False
                union |= rows[i]
            possible = disjoint and k - union.bit_count() >= m - len(frozen)
            assert possible == (rows in seen)
        total += len(graph)
        recovered += len(seen)
    return dict(siblings=m, palette=k, tables_in_band=len(graph), table_and_frozen_sets=total,
                can_recover_with_frozen_rows=recovered)


def edit(rows, i, label):
    new = list(rows)
    new[i] = rows[i] ^ {label}
    return tuple(new)


def next_options(rows, names, parents, nodes, targets):
    legal = 0
    exact = []
    for i in range(1, len(names)):
        for x in rows[0]:
            end = edit(rows, i, x)
            if not admitted(end, parents) or native_errors([rows, end], nodes, targets):
                continue
            legal += 1
            if profile(end, nodes) == targets:
                exact.append([names[i], x, x in end[i]])
    return legal, exact


def exact_first_endpoints(start, sites, h, nodes, targets):
    """Search only the four leaf rows; validate a full-network path to every endpoint."""
    initial = tuple(start[i] for i in sites)
    queue = deque([initial])
    parent = {initial: None}
    lengths = []
    while queue:
        state = queue.popleft()
        for i, x in product(range(len(sites)), sorted(start[h])):
            if state[i] == {x}:
                continue
            nxt = edit(state, i, x)
            if nxt in parent:
                continue
            q = clone_verifier.covering_number(nxt)
            if q < len(sites) - 1:
                continue
            parent[nxt] = state
            if q == len(sites) - 1:
                queue.append(nxt)
                continue
            trail = []
            row_state = nxt
            while row_state is not None:
                full = list(start)
                for s, r in zip(sites, row_state):
                    full[s] = r
                trail.append(tuple(full))
                row_state = parent[row_state]
            path = list(reversed(trail))
            assert not native_errors(path, nodes, targets)
            assert all(profile(f, nodes) != targets for f in path[:-1])
            assert profile(path[-1], nodes) == targets
            lengths.append(len(path) - 1)
    assert len(lengths) == 24
    return dict(sorted(Counter(lengths).items()))


def compartment_controls(ready, h, local, labels, spare, nodes, targets):
    """Try two independent swaps with a second rank defect or a borrowed label."""
    a, b, c, d = local
    x, y, u, v = labels

    def trace(moves):
        path = [ready]
        for i, label in moves:
            path.append(edit(path[-1], i, label))
        return path

    opening = [(a, y), (a, x)]
    closing = [(b, x), (b, y)]
    # The first swap stays open; the second temporarily reaches its own deficit of one.
    overlap = trace(opening + [(c, v), (c, u), (d, u), (d, v)] + closing)
    # The spare permits the second pair to remain disjoint at every primitive frame.
    borrowed = trace(opening + [(h, spare), (c, spare), (c, u), (d, u), (d, v),
                                (c, v), (c, spare), (h, spare)] + closing)
    assert overlap[-1] == borrowed[-1] and profile(borrowed[-1], nodes) == targets
    errors = native_errors(overlap, nodes, targets)
    assert errors and set(errors) == {'global native deviation exceeds one'}
    assert not native_errors(borrowed, nodes, targets)
    for path, peak in ((overlap, 2), (borrowed, 1)):
        costs = [sum(abs(rank - targets[i]) for i, rank in profile(frame, nodes).items())
                 for frame in path]
        assert costs[0] == costs[-1] == 0 and min(costs[1:-1]) == 1 and max(costs) == peak
        assert all(not (frame[a] | frame[b]) & {u, v} and not (frame[c] | frame[d]) & {x, y}
                   for frame in path)
    return dict(two_unit_edits=len(overlap) - 1, two_unit_rejected_by_old_guard=True,
                borrowed_label=spare, one_unit_borrowing_edits=len(borrowed) - 1,
                first_exact_endpoint=borrowed[-1])


def network_replay(depth):
    names, stages, _ = replay(depth)
    ready = stages[-1]
    tree, = all_completions(dict(zip(names, stages[0])))
    parents = layout(names, tree)
    nodes = nodes_of(parents)
    targets = profile(ready, nodes)
    _, branches = branches_at(names, tree)
    h, q5, w, p1 = [names.index(s) for s in ('H', 'Q5', 'W', 'P1')]
    local = nodes[h]
    opening = swap(ready, q5, w)
    middle = opening[2]
    assert middle[q5] == middle[w] == {0, 5}
    start = edit(middle, q5, 0)
    assert start[q5] == {5}
    legal, exact = next_options(start, names, parents, nodes, targets)
    assert exact == [['W', 5, False]]

    # Test *every ordering* of the three necessary edits, for every label in the root.
    detours = {}
    for z in sorted(start[0] - start[h]):
        for moves in permutations(((h, z), (q5, z), (q5, 5))):
            path = [start]
            for i, x in moves:
                path.append(edit(path[-1], i, x))
            if native_errors(path, nodes, targets):
                continue
            if profile(path[-1], nodes) != targets:
                continue
            assert moves == ((h, z), (q5, z), (q5, 5))
            assert z in start[p1] and all(f[w] == {0, 5} for f in path)
            assert all(profile(f, nodes) != targets for f in path[:-1])
            detours[z] = distance(path[-1], branches) - distance(start, branches)
    eligible = start[p1] - start[h]
    assert set(detours) == eligible
    assert set(detours.values()) == {-1, 1}

    # A ten-edit single excursion carrying out two disjoint transpositions at H.
    inner = excursion((1, 0, 3, 2))
    labels = [next(iter(ready[i])) for i in local]
    path = []
    for frame in inner:
        changed = list(ready)
        for i, row in zip(local, frame):
            changed[i] = frozenset(labels[x] for x in row)
        path.append(tuple(changed))
    assert path[0] == ready and not native_errors(path, nodes, targets)
    assert profile(path[-1], nodes) == targets
    assert all(profile(f, nodes) != targets for f in path[1:-1])
    controls = compartment_controls(ready, h, local, labels, min(eligible), nodes, targets)
    assert controls.pop('first_exact_endpoint') == path[-1]
    return dict(depth=depth, sites=len(names), all_admissible_next_edits=legal,
                double_swap_controls=controls,
                exact_in_one_edit=exact, held_fixed='W', smallest_fixed_W_repair=3,
                first_exact_H_assignments_by_edits=exact_first_endpoints(start, local, h, nodes, targets),
                shortest_fixed_W_labels_and_readout_change=detours,
                double_swap_edits=[(names[i], x, add)
                                   for i, x, add in (difference(a, b) for a, b in zip(path, path[1:]))])


if __name__ == '__main__':
    print(json.dumps(dict(protected_stars=[protected_census(m, k) for m, k in
                                          ((2, 2), (2, 3), (3, 3), (3, 4), (4, 4))],
                          whole_networks=[network_replay(d) for d in (2, 3, 4)]),
                     indent=2, sort_keys=True))
