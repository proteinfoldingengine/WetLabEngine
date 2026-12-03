"""Replay nested selection in the original v16.53 normalizer and independently check each endpoint."""
from collections import Counter
from itertools import permutations
import json
from pathlib import Path
import sys
from unittest.mock import patch

from rank_dispatch import edit
from width_selected_destination import layout, leaf, run


BASE = (0, 1, 2, 3)
OFFER = BASE + (4, 5)
HOLDINGS = {"A": (0,), "B": (1,), "C": (1, 2), "F": (3,)}
ORDERS = tuple(permutations(HOLDINGS))


def fixture(depth, selector, order, reverse):
    supports = {"O": OFFER + (6,), "S": (selector,), "T": (6,)}
    cells = {}
    bits = "10" if reverse else "01"

    def build(address):
        if len(address) < depth:
            name = "M" + address
            supports[name] = BASE if address else OFFER
            return name, tuple(build(address + b) for b in bits)
        name = "K" + address
        supports[name] = BASE
        siblings = ORDERS[int(address, 2) % len(ORDERS)] if order is None else order
        branches = []
        for letter in siblings:
            fork = name + letter
            supports[fork] = HOLDINGS[letter]
            for b in bits:
                supports[fork + b] = (min(HOLDINGS[letter]),)
            branches.append((fork, tuple(leaf(fork + b) for b in bits)))
        cells[name] = tuple(fork for fork, _ in branches)
        return name, tuple(branches)

    children = (leaf("S"), build(""), leaf("T"))
    return ("O", children[::-1] if reverse else children), supports, cells


def physical_edits(path, names, labels):
    result = []
    for before, after in zip(path, path[1:]):
        n, j, gain = edit(before, after)
        result.append((names[n], labels[j], gain))
    return result


def floor(rows):
    return min(len(row) - int(any(row & other for j, other in enumerate(rows) if i != j))
               for i, row in enumerate(rows))


def replay(p, v, cover, depth, selector, order, reverse):
    tree, supports, cells = fixture(depth, selector, order, reverse)
    shape, names = layout(tree)
    palette = list(range(6, -1, -1) if reverse else range(7))
    entering = []
    calls = {}
    transfers = {name: [] for name in cells}
    original_normalize = p.normalize
    original_cover = cover.reconfigure

    def record_normalize(state, t, k, q):
        if entering:
            parent_names, parent_labels = entering[-1]
            invocation = sys._getframe(1).f_locals
            local_names = [parent_names[i] for i in invocation["vs"]]
            local_labels = [parent_labels[j] for j in invocation["labels"]]
        else:
            local_names, local_labels = names, palette
        entering.append((local_names, local_labels))
        try:
            path = original_normalize(state, t, k, q)
        finally:
            entering.pop()
        cell = local_names[0]
        if cell in cells:
            assert cell not in calls and local_labels[0] == selector
            assert set(local_labels) == set(OFFER)
            v.path_check(t, k, q, path, state, v.model(t, q, k)[2])
            calls[cell] = (local_names, local_labels, path)
        return path

    def record_cover(start, target, capacities, order):
        local_names, local_labels = entering[-1]
        cell = local_names[0]
        forks = cells[cell]

        def watch(frame, event, arg):
            if event == "call" and frame.f_globals is cover.__dict__ and frame.f_code.co_name == "transfer":
                args = frame.f_locals
                j = args["x"]
                transfers[cell].append((local_labels[j], forks[args["j"]], forks[args["owners"][j]]))

        previous = sys.getprofile()
        try:
            sys.setprofile(watch)
            return original_cover(start, target, capacities, order)
        finally:
            sys.setprofile(previous)

    with patch.object(p, "normalize", record_normalize), patch.object(cover, "reconfigure", record_cover):
        _, path = run(p, v, tree, supports, palette)
    stream = physical_edits(path, names, palette)
    assert calls.keys() == cells.keys()
    records = {}
    for cell, forks in cells.items():
        local_names, local_labels, local_path = calls[cell]
        desc = set(local_names[1:])
        local = physical_edits(local_path, local_names, local_labels)
        indices = [i for i, (n, _, _) in enumerate(stream) if n in desc][:len(local)]
        assert [stream[i] for i in indices] == local
        entry = [(j + 1, label) for j, (n, label, gain) in enumerate(stream[:indices[0]])
                 if n == cell and label in (4, 5) and gain]
        assert sorted(label for _, label in entry) == [4, 5]
        assert all(local_path[0][local_labels.index(j)] == 1 for j in (4, 5))
        if selector == 0:
            assert all(j not in (4, 5) for j, _, _ in transfers[cell])
            records[cell] = {"offered_label_transfers": 0, "entry": entry}
            continue
        assert [(j, source, dest) for j, source, dest in transfers[cell] if j in (4, 5)] == [
            (selector, forks[2], forks[0])]
        assert transfers[cell][0] == (selector, forks[2], forks[0])
        roots = [(i, n, gain) for i, (n, label, gain) in enumerate(local) if n in forks and label == selector]
        assert [(n, gain) for _, n, gain in roots[:5]] == [
            (forks[1], True), (forks[2], True), (forks[3], True), (forks[2], False), (forks[0], True)]
        prior_gains = [n for _, n, _ in roots[:3]]
        predicted_source = prior_gains[1]
        predicted_dest, = set(forks) - set(prior_gains)
        assert (predicted_source, predicted_dest) == transfers[cell][0][1:]
        leaf_names = [predicted_dest + b for b in "01"]
        local_finish = local_path[-1]
        leaf_edits = []
        for n in leaf_names:
            assert [j for j, mask in zip(local_labels, local_finish) if mask >> local_names.index(n) & 1] == [selector]
            at = next(i for i, e in enumerate(local) if e == (n, selector, True))
            assert at > roots[4][0]
            leaf_edits.append(indices[at] + 1)
        first_gain = roots[0][0]
        minima, ranks = [], []
        positions = [local_names.index(n) for n in forks]
        for state in local_path[first_gain:first_gain + 2]:
            rows = [{j for j, mask in zip(local_labels, state) if mask >> pos & 1} for pos in positions]
            minima.append(floor(rows))
            ranks.append(p.coordinate(state, positions))
        if tuple(n[-1] for n in forks) == tuple("ABCF"):
            assert minima == [0, 1] and ranks == [3, 3]
        records[cell] = dict(entry=entry, sender=predicted_source, receiver=predicted_dest,
                             gain_gain_gain_release_acquire=[indices[i] + 1 for i, _, _ in roots[:5]],
                             leaf_writes=leaf_edits, floor=minima, rank=ranks,
                             full_exit_leaf_holdings=[[j for j, mask in zip(palette, path[-1])
                                                       if mask >> names.index(n) & 1] for n in leaf_names])
    windows = []
    if selector in (4, 5):
        destination_leaves = [names.index(row["receiver"] + b) for row in records.values() for b in "01"]
        leaf_mask = sum(1 << n for n in destination_leaves)
        for i, state in enumerate(path):
            if all(mask & leaf_mask == (leaf_mask if label == selector else 0)
                   for label, mask in zip(palette, state)):
                if windows and windows[-1][1] == i - 1:
                    windows[-1][1] = i
                else:
                    windows.append([i, i])
        assert windows
    return dict(depth=depth, selector=selector, nodes=len(names), edits=len(stream),
                simultaneous_exclusive_frames=windows, cells=records)


def main(demos):
    sys.path.insert(0, str(demos / "v16.53-four-child-boundary"))
    import cover
    import producer as p
    import verifier as v
    standard = ORDERS[0]
    scale = [replay(p, v, cover, d, x, standard, False) for d in range(1, 6) for x in (4, 5)]
    for a, b in zip(scale[::2], scale[1::2]):
        assert len(a["cells"]) == 2 ** a["depth"]
        assert any(max(i, u) <= min(j, v) for i, j in a["simultaneous_exclusive_frames"]
                   for u, v in b["simultaneous_exclusive_frames"])
        for name, row in a["cells"].items():
            assert row["receiver"] == b["cells"][name]["receiver"]
    panel = Counter()
    for order in ORDERS:
        for reverse in (False, True):
            for x in (0, 4, 5):
                row = replay(p, v, cover, 1, x, order, reverse)
                panel["runs"] += 1
                panel["control_cells" if x == 0 else "selected_cells"] += len(row["cells"])
                if x:
                    for cell in row["cells"].values():
                        panel["floor_crossings"] += int(cell["floor"] == [0, 1] and cell["rank"] == [3, 3])
    mixed = [replay(p, v, cover, 3, x, None, True) for x in (4, 5)]
    return dict(scaling=scale, order_panel=dict(panel), mixed_orders=mixed)


if __name__ == "__main__":
    print(json.dumps(main(Path(sys.argv[1]).resolve()), indent=2))
