"""First exact repairs after one copy, with and without symmetry at intermediate frames."""
from collections import deque
from functools import lru_cache
from itertools import combinations, permutations, product
import json

from first_return_geometry import direct_rank, excursion, stock_path
from write import clone_verifier
from exchange_boundary import native_errors, nodes_of, profile
from two_sided_receiver import layout, replay
from anchored_withdrawal import all_completions


def permutation(rows):
    assert all(x.bit_count() == 1 for x in rows) and len(set(rows)) == len(rows)
    return tuple(x.bit_length() - 1 for x in rows)


def toggle(rows, cell):
    i, j = cell
    return rows[:i] + (rows[i] ^ (1 << j),) + rows[i+1:]


def cell_orbits(m, generators):
    remaining = {(i, j) for i in range(m) for j in range(m)}
    result = []
    while remaining:
        initial = min(remaining)
        orbit = {initial}
        queue = [initial]
        for i, j in queue:
            for g in generators:
                end = (g[i], g[j])
                if end not in orbit:
                    queue.append(end)
                    orbit.add(end)
        result.append(tuple(sorted(orbit)))
        remaining -= orbit
    return result


def fixed(p, generators):
    return all(p[g[i]] == g[p[i]] for g in generators for i in range(len(p)))


def spectator_generators(m):
    group = []
    for i in range(2, m-1):
        g = list(range(m))
        g[i], g[i+1] = g[i+1], g[i]
        group.append(tuple(g))
    return group


@lru_cache(None)
def rank(rows):
    return direct_rank(rows, len(rows)) if all(rows) else -1


def step(rows, cells, retain=False, first_return=True):
    """Every proper subset of the batch can be a serialization prefix."""
    end = rows
    for cell in cells:
        end = toggle(end, cell)
    if (retain and not end[0] & 2) or rank(end) < len(rows)-1:
        return None
    for size in range(1, len(cells)):
        for subset in combinations(cells, size):
            mid = rows
            for cell in subset:
                mid = toggle(mid, cell)
            if rank(mid) < len(rows)-1 or (first_return and rank(mid) == len(rows)):
                return None
    return end


def search(m, moves, retain):
    identity = tuple(1 << i for i in range(m))
    first = toggle(identity, (0, 1))
    queue = deque([first])
    parents = {first: None}
    endpoints = {}
    while queue:
        rows = queue.popleft()
        for cells in moves:
            end = step(rows, cells, retain)
            if end is None or end in parents:
                continue
            parents[end] = (rows, cells)
            if rank(end) == m:
                endpoints[permutation(end)] = end
            else:
                queue.append(end)
    return parents, endpoints


def witness(parents, end):
    batches = []
    while parents[end] is not None:
        end, cells = parents[end]
        batches.append(cells)
    return list(reversed(batches))


def census(m):
    group = spectator_generators(m)
    cells = cell_orbits(m, [])
    orbits = cell_orbits(m, group)
    singleton = [o for o in orbits if len(o) == 1]
    _, free = search(m, cells, False)
    _, retained = search(m, cells, True)
    _, serial = search(m, singleton, True)
    parent, joint = search(m, orbits, True)
    expected = sorted(p for p in permutations(range(m)) if p[0] == 1)
    assert sorted(retained) == expected and len(free) == len(list(permutations(range(m))))
    allowed = [p for p in expected if fixed(p, group)]
    assert set(serial) <= set(joint) <= set(allowed)
    for p in expected:
        path = excursion(p)
        stock_path(path, 1)
        assert path[1][0] == {0, 1} and all(1 in s[0] for s in path[1:])
    return dict(sites=m, unrestricted=len(free), retained=len(retained),
                fixed_endpoints=allowed, symmetric_primitives=sorted(serial),
                symmetric_batches=sorted(joint), reachable_batch_boundaries=len(parent),
                batch_examples={str(p):witness(parent, end) for p, end in sorted(joint.items())})


def every_batch(rows, group):
    # Any orbit in a safe union must itself have every ordering legal.
    orbits = [o for o in cell_orbits(len(rows), group)
              if step(rows, o, first_return=False) is not None]
    accepted = {}
    for count in range(1, len(orbits)+1):
        for subset in combinations(orbits, count):
            cells = tuple(cell for orbit in subset for cell in orbit)
            end = step(rows, cells, first_return=False)
            if end is not None:
                accepted[cells] = end
    return accepted


@lru_cache(None)
def direct_openings(group):
    """Enumerate all subsets of the 12 initially absent cells, before applying symmetry."""
    m = 4
    base = tuple(1 << i for i in range(m))
    cells = [(i,j) for i in range(m) for j in range(m) if i != j]
    answer = set()
    for k in range(1,len(cells)+1):
        for batch in combinations(cells,k):
            chosen = frozenset(batch)
            if any({(g[i],g[j]) for i,j in batch} != chosen for g in group):
                continue
            rows = base
            for cell in batch:
                rows = toggle(rows,cell)
            as_sets = [{j for j in range(m) if mask & (1 << j)} for mask in rows]
            if clone_verifier.covering_number(as_sets) >= m-1:
                answer.add(chosen)
    return answer


def anchor_graph():
    start = (1, 2, 4, 8)
    group = [g for g in permutations(range(4)) if g[0] == 0]
    queue = [start]
    graph = {}
    for state in queue:
        graph[state] = every_batch(state, group)
        for end in graph[state].values():
            if end not in queue:
                queue.append(end)
    assert queue == [start, (15, 2, 4, 8), (14, 2, 4, 8)]
    assert [len(graph[state]) for state in queue] == [1, 2, 1]
    assert direct_openings(tuple(group)) == {frozenset(b) for b in graph[start]}
    assert not direct_openings(tuple(permutations(range(4))))
    assert not every_batch(start, list(permutations(range(4))))
    assert sum(step(start, o, first_return=False) is not None for o in cell_orbits(4, [])) == 12
    return dict(rows_as_bitmasks=queue, outgoing=[[queue.index(b) for b in graph[a].values()]
                                                 for a in queue],
                fully_symmetric_nonempty_openings=0, ordinary_single_openings=12)


def induced_action(rows, sites, labels):
    """Exact restriction of the full rooted automorphisms that preserve this hub."""
    local = set(sites)
    possible = []
    actual = []
    for g in permutations(range(len(sites))):
        remap = dict(zip(labels, (labels[j] for j in g)))
        if any(sum(x in r for r in rows) != sum(y in r for r in rows) for x, y in remap.items()):
            continue
        possible.append(g)
        if all(frozenset(remap.get(x, x) for x in row) == row
               for i, row in enumerate(rows) if i not in local):
            actual.append(g)  # extend g by permuting the corresponding H leaves; every other site fixed
    assert possible == actual
    return actual


def stock_serializations(rows, sites, labels, cells, nodes, targets):
    for order in permutations(cells):
        frames = [rows]
        for i, j in order:
            f = list(frames[-1])
            f[sites[i]] = f[sites[i]] ^ {labels[j]}
            frames.append(tuple(f))
        assert not native_errors(frames, nodes, targets)
    return frames[-1]


def whole_network(depth):
    names, stages, _ = replay(depth)
    rows = stages[-1]
    tree, = all_completions(dict(zip(names, stages[0])))
    parents = layout(names, tree)
    nodes = nodes_of(parents)
    targets = profile(rows, nodes)
    hubs = [i for i, kids in enumerate(nodes)
            if len(kids) == 4 and all(not nodes[j] and len(rows[j]) == 1 for j in kids)
            and len(rows[i]) == targets[i] == 4]
    assert len(hubs) == 2
    results = []
    joint = list(rows)
    for h in hubs:
        sites = sorted(nodes[h])
        labels = [next(iter(rows[i])) for i in sites]
        groups = induced_action(rows, sites, labels)
        local = (1, 2, 4, 8)
        choices = every_batch(local, groups)
        assert len(groups) == 6 and len(choices) == 1
        opening, = choices
        receiver, = {sites[i] for i,j in opening}
        after = stock_serializations(rows, sites, labels, opening, nodes, targets)
        assert set(native_errors([rows, after], nodes, targets)) == {'native primitive violation'}
        for i in sites:
            joint[i] = after[i]
        choices_after = every_batch(choices[opening], groups)
        forward, = [cells for cells, end in choices_after.items() if end != local]
        last = stock_serializations(after, sites, labels, forward, nodes, targets)
        assert len(forward) == 1 and last[receiver] == after[receiver] - rows[receiver]
        results.append(dict(hub=names[h], receiver=names[receiver], original_label=labels[forward[0][1]],
                            copied=sorted(labels[j] for i,j in opening),
                            serializations=6, next_new_state_withdraws_original=True))
    assert sum(abs(targets[i]-v) for i,v in profile(tuple(joint), nodes).items()) == 2
    # Same-depth hubs have a direct automorphism interchanging the two full subtrees.
    a,b = hubs
    depths = []
    for h in hubs:
        k = 0
        while parents[h] >= 0:
            h = parents[h]
            k += 1
        depths.append(k)
    if depths[0] == depths[1]:
        assert parents[a] == parents[b]
        common, = rows[a] & rows[b]
        lab = {}
        for x,y in zip(sorted(rows[a]-{common}), sorted(rows[b]-{common})):
            lab[x], lab[y] = y, x
        ren = list(range(len(rows)))
        ren[a], ren[b] = b, a
        for u in nodes[a]:
            x, = rows[u]
            v, = [t for t in nodes[b] if rows[t] == {lab.get(x,x)}]
            ren[u], ren[v] = v, u
        assert all(rows[ren[i]] == {lab.get(x,x) for x in row} and
                   {ren[j] for j in nodes[i]} == set(nodes[ren[i]]) for i,row in enumerate(rows))
    assert (depths[0] == depths[1]) == (depth == 2)

    # Break the threefold equivalence by exactly one admissible external membership.
    h, opposite = names.index('H'), names.index('P2')
    changed = list(rows)
    assert 5 not in rows[opposite]
    changed[opposite] = rows[opposite] | {5}
    changed = tuple(changed)
    assert not native_errors([rows, changed], nodes, targets) and profile(changed,nodes) == targets
    sites = sorted(nodes[h])
    labels = [next(iter(rows[i])) for i in sites]
    groups = induced_action(changed, sites, labels)
    assert len(groups) == 2
    marked = every_batch((1,2,4,8), groups)
    assert direct_openings(tuple(groups)) == {frozenset(b) for b in marked}
    for cells in marked:
        stock_serializations(changed, sites, labels, cells, nodes, targets)
    minimal = [cells for cells in marked if not any(set(other) < set(cells) for other in marked)]
    return dict(depth=depth, sites=len(names), hub_openings=results, two_hubs_joint_deviation=2,
                rename_invariant_openings_across_both_hubs=0 if depth==2 else 2,
                one_external_addition=dict(site='P2', label=5, local_rows_unchanged=True,
                    hub_symmetries_before=6, hub_symmetries_after=len(groups),
                    nonempty_safe_invariant_batches=len(marked), inclusion_minimal=len(minimal)))


def joint_stock(panel):
    """Check every micro-ordering of the two-orbit response using the original verifier."""
    m = 4
    parent, exact = search(m, cell_orbits(m, spectator_generators(m)), True)
    chosen = (1,0,3,2)
    path = witness(parent, exact[chosen])
    start = tuple(frozenset({i}) for i in range(m))
    total = 0
    for orders in product(*(permutations(batch) for batch in path)):
        frames = [start]
        for i,j in [(0,1)] + [cell for order in orders for cell in order]:
            f = list(frames[-1])
            f[i] = f[i] ^ {j}
            frames.append(tuple(f))
        assert tuple(next(iter(r)) for r in frames[-1]) == chosen
        stock_path(frames, 1)
        total += 1
    assert panel['symmetric_primitives'] == [(1,0,2,3)]
    assert panel['symmetric_batches'] == [(1,0,2,3),chosen]
    return dict(batches_after_copy=len(path), total_edits_including_copy=len(frames)-1,
                all_serializations_stock_verified=total)


if __name__ == '__main__':
    panels = [census(m) for m in (2,3,4)]
    print(json.dumps(dict(single_distinguished_leaf=anchor_graph(), after_directed_copy=panels,
                          two_pair_witness=joint_stock(panels[-1]),
                          whole_networks=[whole_network(d) for d in (2,3,4)]),
                     indent=2, sort_keys=True))
