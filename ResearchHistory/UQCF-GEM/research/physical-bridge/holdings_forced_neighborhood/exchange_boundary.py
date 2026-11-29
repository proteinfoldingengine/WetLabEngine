"""Decode exchange boundaries, find ambiguous continuations, and test the native rank guard."""
from collections import Counter
from itertools import combinations
import json

from anchored_withdrawal import all_completions, anchored
from replay import atom, atom_verifier
from two_sided_receiver import (
    ExchangePath, admitted, branches_at, columns, distance, holdings, interrupted_control,
    layout, leaf_groups, replay,
)
from write import clone_verifier
from model import plain


def swap(rows, a, b):
    path = ExchangePath(rows)
    path.swap_roots(a, b)
    return path.vertices


def difference(left, right):
    i, = [i for i, (a, b) in enumerate(zip(left, right)) if a != b]
    label, = left[i] ^ right[i]
    return i, label, label in right[i]


def mass(rows):
    return sum(map(len, rows))


def observable_overlaps(rows, groups):
    return [pair for group in groups for pair in combinations(group, 2)
            if rows[pair[0]] & rows[pair[1]]]


def segment(frames):
    """Parse completed operation boundaries from signed unit changes in total holdings."""
    floor = mass(frames[0])
    boundary, blocks = 0, []
    for i in range(1, len(frames)):
        total = mass(frames[i])
        assert abs(total - mass(frames[i - 1])) == 1
        if total <= floor:
            blocks.append((boundary, i))
            boundary = i
            floor = total
    return blocks, boundary


def certify(frames, parents):
    """Replay each inferred action against its inferred operands; reject unfinished jobs."""
    blocks, last = segment(frames)
    if last != len(frames) - 1 or not all(admitted(row, parents) for row in frames):
        return False
    for a, b in blocks:
        old, new = frames[a], frames[b]
        if mass(new) < mass(old):
            site, label, added = difference(old, new)
            if added or b != a + 1 or site == 0:
                return False
            if any(label in old[i] for i, p in enumerate(parents) if p == site):
                return False
        else:
            changed = [i for i in range(len(old)) if old[i] != new[i]]
            if len(changed) != 2 or swap(old, *changed) != frames[a:b + 1]:
                return False
    return True


def nodes_of(parents):
    return [[i for i, p in enumerate(parents) if p == v] for v in range(len(parents))]


def profile(rows, nodes):
    return {v: clone_verifier.covering_number([rows[i] for i in kids])
            for v, kids in enumerate(nodes) if kids}


def native_errors(frames, nodes, targets):
    return clone_verifier.verify_nested([plain(f) for f in frames], nodes, targets, len(frames[0][0]))


def fork_panel():
    # The same first edit can belong to a small or a larger exchange.
    results = []
    for n in (1, 2, 5, 16, 64):
        rows = (frozenset(range(n + 3)), frozenset({0}), frozenset(range(n + 1)),
                frozenset(range(n + 2)), frozenset({0, n + 2}))
        a = swap(rows, 1, 2)
        b = swap(rows, 1, 3)
        parents = (-1, 0, 0, 0, 0)
        nodes = nodes_of(parents)
        q = profile(rows, nodes)
        assert q == {0: 1}
        assert not native_errors(a, nodes, q) and not native_errors(b, nodes, q)
        assert a[:n + 1] == b[:n + 1]
        next_actions = [difference(path[n], path[n + 1]) for path in (a, b)]
        assert next_actions == [(2, 1, False), (1, n + 1, True)]
        assert certify(a, parents) and certify(b, parents)
        # The same-sign balanced word can be fabricated by adding and undoing
        # the same entry. The replay check rejects this as an effective exchange.
        impostor = [rows, a[1], rows]
        assert segment(impostor)[0] == [(0, 2)] and not certify(impostor, parents)
        results.append(dict(common_opening_writes=n, next_actions=next_actions,
                            profile=q, both_exact=all(profile(s, nodes) == q for s in a + b)))
    return results


def orientation_example():
    # Both orientations are reached after exactly one completed swap from a common input.
    parents = (-1, 0, 0, 0)
    roots = (frozenset({0, 1}), frozenset({0}), frozenset({0}), frozenset({1}))
    first, second = swap(roots, 2, 3), swap(roots, 1, 3)
    paths = [p + swap(p[-1], 1, 2)[1:] for p in (first, second)]
    hub = len(first) + 1
    assert all(certify(path, parents) for path in paths)
    assert paths[0][hub] == paths[1][hub]
    nodes = nodes_of(parents)
    assert all(not native_errors(path, nodes, profile(roots, nodes)) for path in paths)
    next_actions = [difference(p[hub], p[hub + 1]) for p in paths]
    assert next_actions == [(1, 0, False), (1, 1, False)]
    assert all(segment(path)[0] == [(0, 4), (4, 8)] for path in paths)
    return dict(primitive_index=hub, common_frame=plain(paths[0][hub]),
                known_second_pair=[1, 2], next_actions=next_actions)


def anchored_exchanges(depth):
    names, stages, _ = replay(depth)
    initial_tree, = all_completions(dict(zip(names, stages[0])))
    parents = layout(names, initial_tree)
    groups = leaf_groups(parents)
    positives = interior = peaks = 0
    for stage in stages:
        assert not observable_overlaps(stage, groups)
        for group in groups:
            for a, b in combinations(group, 2):
                path = swap(stage, a, b)
                first_site, copied, added = difference(stage, path[1])
                donor, = [s for s in group if s != first_site and copied in stage[s]]
                assert added and {donor, first_site} == {a, b}
                assert certify(path, parents)
                assert not observable_overlaps(path[-1], groups)
                for j, frame in enumerate(path[1:-1], 1):
                    assert observable_overlaps(frame, groups) == [(a, b)]
                    assert mass(frame) > mass(stage)
                    interior += 1
                    if len(stage[a]) == len(stage[b]) == 1:
                        # Include both possible orientations with the same unordered prior bundles.
                        other = swap(path[-1], a, b)
                        alternatives = {difference(p[t], p[t + 1]) for p in (path, other)
                                        for t in range(1, len(p) - 1) if p[t] == frame}
                        assert len(alternatives) == 1 + int(frame[a] == frame[b])
                        peaks += len(alternatives) == 2
                positives += 1
    # Concatenate actual exchanges and withdrawals without giving the decoder any offsets.
    arm = [stages[0]] + stages[1 + depth:]
    stream = [arm[0]]
    true_blocks = []
    for step, rows in enumerate(arm):
        a, b = names.index('W'), names.index('Q5')
        assert stream[-1] == rows
        for _ in range(2):
            begin = len(stream) - 1
            stream.extend(swap(stream[-1], a, b)[1:])
            true_blocks.append((begin, len(stream) - 1))
        assert stream[-1] == rows
        if step + 1 < len(arm):
            begin = len(stream) - 1
            stream.append(arm[step + 1])
            true_blocks.append((begin, begin + 1))
    recovered, last = segment(stream)
    assert recovered == true_blocks and last == len(stream) - 1 and certify(stream, parents)
    return dict(depth=depth, checked_exchanges=positives, checked_interior_frames=interior,
                singleton_midpoint_occurrences=peaks, stages=len(stages),
                mixed_trace_frames=len(stream), decoded_operations=len(recovered))


def frame_updates(depth):
    # Scan every one-entry alteration of the prepared initial state; keep T fixed.
    rows = anchored(depth)
    names = ['R'] + sorted(rows.keys() - {'R'})
    tree, = all_completions(rows)
    parents = layout(names, tree)
    nodes = nodes_of(parents)
    _, branches = branches_at(names, tree)
    start = tuple(rows[s] for s in names)
    baseline = distance(start, branches)
    q = profile(start, nodes)
    classes = Counter()
    examples = {}
    for i, site in enumerate(names):
        if site == 'T':
            continue
        for label in start[0]:
            changed = list(start)
            changed[i] = start[i] ^ {label}
            end = tuple(changed)
            if not admitted(end, parents) or end[0] != start[0]:
                continue
            if native_errors([start, end], nodes, q):
                continue
            if profile(end, nodes) != q:
                continue
            delta = distance(end, branches) - baseline
            classes[delta] += 1
            if site == 'H' and label in (1, 6):
                assert label in end[i] - start[i] and end[names.index('T')] == {0, 1}
                examples[label] = delta
    assert examples == {1: -1, 6: 1}
    return dict(depth=depth, original_targets=q, exact_changes_by_readout_delta=dict(classes),
                false_readouts_from_one_addition_at_H=examples)


def earlier_splices(depth):
    result = {}
    for reference in (False, True):
        control = interrupted_control(depth, reference)
        a, b = control['abandoned_exchange']
        prior = anchored(depth)
        tree, = all_completions(prior)
        names = ['R', a] + sorted(prior.keys() - {'R', a})
        parents = layout(names, tree)
        nodes = nodes_of(parents)
        start = tuple(prior[n] for n in names)
        q = profile(start, nodes)
        frames = swap(start, names.index(a), names.index(b))[:2]
        for s in control['withdrawals']:
            receipt = atom.atomic(parents, columns(frames[-1]), control['erased_label'], names.index(s))
            atom_verifier.verify_atomic(receipt)
            frames.append(holdings(receipt['after'], len(names)))
        costs = [sum(abs(v - q[i]) for i, v in profile(f, nodes).items()) for f in frames]
        errors = native_errors(frames, nodes, q)
        assert max(costs) == (2 if reference else 1)
        assert errors == (['global native deviation exceeds one'] if reference else [])
        assert not certify(frames, parents)
        result['up' if reference else 'down'] = dict(repair_costs=costs, native_errors=errors,
                                                    endpoint_exact=costs[-1] == 0)
    return result


def main():
    print(json.dumps(dict(shared_openings=fork_panel(), matched_pair=orientation_example(),
                          anchored=[anchored_exchanges(d) for d in (2, 3, 4)],
                          original_splices={d: earlier_splices(d) for d in (2, 3, 4)},
                          exact_rank_controls=[frame_updates(d) for d in (2, 3, 4)]),
                     indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
