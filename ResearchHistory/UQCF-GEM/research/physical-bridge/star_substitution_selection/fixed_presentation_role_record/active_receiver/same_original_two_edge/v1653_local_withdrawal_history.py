"""Compare complete local observation histories before a stock withdrawal."""
from itertools import groupby, zip_longest
import json

from v1653_live_withdrawal_screen import remote_pair, subtree_totals, would_block
from v1653_terminal_source_reachability import (
    basis, binary, edit_stream, leaf, producer, read, stock, toggle, verifier,
)

FIELDS = ("memberships", "site_grades", "subtree_totals",
          "live_rank", "target_rank", "width")
CUT = (2, 2, False)


def prepare(spacers, two_forks):
    branch = (binary, binary)
    for _ in range(spacers):
        branch = (branch, leaf)
    tree = (((branch, binary, (leaf, leaf, leaf)), leaf, leaf, leaf), leaf, leaf, leaf)
    children, _, internal = verifier.topology(tree)
    hub = 3
    for _ in range(spacers):
        hub = children[hub][0]
    first, second = children[hub]
    forks = {first, second} if two_forks else {first}
    holdings = [{0} for _ in children]
    holdings[:3] = [{0, 1, 2, 3}, {0, 2, 3}, {0, 2}]
    for v in producer.vertices(producer.layout(tree), 3):
        if children[v] and (v != second or two_forks):
            holdings[v] = {0, 2}
    for v in forks:
        holdings[children[v][1]] = {2}
    initial = [sum(1 << v for v in children if r in holdings[v]) for r in range(4)]
    ranks = [2 if v in forks else 1 for v in internal]
    return tree, ranks, initial


def history(tree, ranks, initial, two_forks):
    children, _, internal = verifier.topology(tree)
    source = basis(len(children), children[2][1])
    path, peak = stock(tree, ranks, initial)
    assert peak <= 1
    before_cut = edit_stream(path).index(CUT)
    prefix = path[:before_cut + 1]
    projections = read(tree, prefix, source, range(len(prefix)))
    targets = dict(zip(internal, ranks))
    widths = producer.data(tree, ranks)[2]
    frames = []
    for frame_id, masks in enumerate(prefix):
        _, grades, _, _ = projections[frame_id]
        totals = subtree_totals(children, grades)
        live = dict(zip(internal, verifier.profile_check(tree, 4, masks)))
        frames.append(tuple((
            tuple((m >> v) & 1 for m in masks),
            tuple(row[v] for row in grades),
            tuple(row[v] for row in totals),
            live.get(v), targets.get(v), widths[v],
        ) for v in children))
    assert not would_block(children, ranks, totals)
    assert would_block(children, ranks, totals, CUT) == two_forks
    return frames, len(path) - 1


def distance_from_cut(tree):
    children, parents, _ = verifier.topology(tree)
    distances = {CUT[0]: 0}
    queue = [CUT[0]]
    for v in queue:
        neighbors = children[v] + ([parents[v]] if v in parents else [])
        for u in neighbors:
            if u not in distances:
                distances[u] = distances[v] + 1
                queue.append(u)
    return distances


def change_history(frames, sites):
    projected = (tuple(frame[v] for v in sites) for frame in frames)
    return [state for state, _ in groupby(projected)]


def compare(spacers):
    # Reproduce the published matched endpoints and the distinct recoverability
    # witnesses before addressing the new question about their histories.
    baseline = remote_pair(spacers)
    histories = []
    for two, row in zip((False, True), baseline["two_runs"]):
        tree, ranks, start = prepare(spacers, two)
        frames, stock_edits = history(tree, ranks, start, two)
        assert (len(frames)-1, stock_edits) == (row["precut"], row["complete_stock_edits"])
        histories.append(frames)
    distances = distance_from_cut(tree)
    results = []
    for radius in range(max(distances.values()) + 1):
        sites = sorted(v for v, distance in distances.items() if distance <= radius)
        left, right = (change_history(h, sites) for h in histories)
        match = left == right
        first = next((i for i, (a, b) in enumerate(zip_longest(left, right)) if a != b), None)
        detail = []
        if first is not None and first < min(len(left), len(right)):
            for v, av, bv in zip(sites, left[first], right[first]):
                delta = {field: [a, b] for field, a, b in zip(FIELDS, av, bv) if a != b}
                if delta:
                    detail.append({"site": v, "difference": delta})
        results.append(dict(radius=radius, sites=len(sites),
                            local_state_counts=[len(left), len(right)],
                            whole_history_equal=match, initial_equal=left[0]==right[0],
                            precut_equal=left[-1]==right[-1], first_difference_index=first,
                            first_difference=detail))
    initial_split = next(row for row in results if not row["initial_equal"])
    final_split = next(row for row in results if not row["precut_equal"])
    assert final_split["radius"] == baseline["first_different_distance"]
    split = next(row for row in results if not row["whole_history_equal"])
    assert all(not row["whole_history_equal"] for row in results[split["radius"]:])
    return dict(sites=len(distances), spacers=spacers,
                cut_after_global_edits=[len(h)-1 for h in histories],
                first_history_difference=split["radius"],
                first_initial_difference=initial_split["radius"],
                first_precut_difference=final_split["radius"],
                results=results[:max(final_split["radius"], split["radius"])+1])


def matched_duration():
    """Post-registration control. Reverse the prepared supports at two remote forks."""
    spacers = 8
    histories = []
    witnesses = []
    for two in (False, True):
        tree, ranks, start = prepare(spacers, two)
        ch, parents, internal = verifier.topology(tree)
        hub = 3
        for _ in range(spacers):
            hub = ch[hub][0]
        if two:
            for fork in ch[hub]:
                a, b = ch[fork]
                for r in (0, 2):
                    assert bool(start[r] & (1 << a)) != bool(start[r] & (1 << b))
                    start[r] ^= (1 << a) | (1 << b)
        frames, _ = history(tree, ranks, start, two)
        histories.append(frames)
        path, peak = stock(tree, ranks, start)
        cut = len(frames) - 1
        assert edit_stream(path)[cut] == CUT
        source = basis(len(ch), ch[2][1])
        if two:
            # Construct a faithful continuation from immediately before the loss.
            retrace = path[:cut+1] + list(reversed(path[:cut]))
            answers = read(tree, retrace, source, range(cut, len(retrace)))
            at = next(i for i in answers if answers[i][0] == source)
            completed = retrace[:at+1] + path[2*cut-at+1:]
            # In the actual post-cut record only role 0 can still carry the
            # source at site 2. Both nested rank-two forks must then incur loss.
            records = read(tree, path, source, [cut+1])[cut+1][1]
            totals = subtree_totals(ch, records)
            assert [r for r in range(4) if totals[r][2] > 0] == [0]
            inside = producer.vertices(producer.layout(tree), 2)
            forks = [v for v, rank in zip(internal, ranks) if rank == 2]
            assert len(forks) == 2 and set(forks) <= set(inside)
        else:
            # Construct a faithful continuation AFTER the stock withdrawal.
            detour = [path[-1]]
            inside = producer.vertices(producer.layout(tree), 1)
            for v in inside:
                if not path[-1][0] & (1 << v):
                    toggle(detour, 0, v)
            for v in reversed(inside):
                if path[-1][1] & (1 << v):
                    toggle(detour, 1, v)
            forward = path + detour[1:]
            at = len(forward) - 1
            assert read(tree, forward, source, [at])[at][0] == source
            completed = forward + detour[-2::-1]
        witness_peak = verifier.path_check(tree, 4, ranks, completed, start, path[-1])
        witnesses.append(dict(forks=1+int(two), initial_masks=start, stock_peak=peak,
                              recovery_frame_on_control=at, witness_peak=witness_peak,
                              recovery_control_starts="before cut" if two else "after cut"))

    left, right = histories
    assert len(left) == len(right) == 120
    distances = distance_from_cut(tree)
    results = []
    for radius in range(11):
        sites = sorted(v for v in ch if distances[v] <= radius)
        local_a, local_b = (change_history(h, sites) for h in histories)
        differences = [i for i, (af, bf) in enumerate(zip(left, right))
                       if any(af[v] != bf[v] for v in sites)]
        assert (local_a == local_b) == (radius < 10)
        results.append(dict(radius=radius, local_states=[len(local_a), len(local_b)],
                            whole_change_history_equal=local_a == local_b,
                            first_unequal_global_frame=differences[0] if differences else None,
                            unequal_global_frames=len(differences)))
    return dict(cut_after_global_edits=len(left)-1, sites=len(ch), witnesses=witnesses,
                observations=results)


if __name__ == "__main__":
    print(json.dumps(dict(registered_pairs=[compare(s) for s in (0, 2, 8)],
                          equal_duration_control=matched_duration()), indent=2))

