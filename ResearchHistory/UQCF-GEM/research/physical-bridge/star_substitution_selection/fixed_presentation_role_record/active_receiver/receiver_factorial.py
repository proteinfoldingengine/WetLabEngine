"""One physical source cut, with independent variation of its packet and the readable role."""
from collections import Counter
from itertools import permutations, product
import json

from receiver_next_action import ATOM, EXACT, checked_call, edit, leaf_overlap, state_at_sites, verifier


def run_cell(order, a_leaves, b_leaves, roles, survivor, heavy):
    branches = {"A": a_leaves, "B": b_leaves, "C": ()}
    tree = tuple(tuple(() for _ in branches[b]) for b in order)
    names = ["R"]
    for b in order:
        names.extend((b, *branches[b]))
    holdings = dict(R=range(6), A=(0, 1, 2), X=(2,), Y=(0, 2), C=(3,),
                    B=(survivor, 4, 5), U=(4, 5) if heavy else (5,), V=(5,))
    children, parents, _ = verifier.topology(tree)
    ancestry = tuple(parents.get(i, -1) for i in children)
    views = [tuple(i for i, name in enumerate(names) if z in holdings[name]) for z in roles]
    custody = [{i: 1 << i for i in view} for view in views]
    cut_role = roles.index(4)
    cuts = ("U", "B") if heavy else ("B",)
    for source in cuts:
        site = names.index(source)
        receipt = ATOM.atomic(ancestry, views, cut_role, site)
        fine, coarse = views[cut_role], receipt["after"][cut_role]
        mass = custody[cut_role]
        if source == "B":
            assert receipt["parent"] == 0
            pre = tuple(tuple(vs) for vs in views)
            root_prior = tuple(row[0] for row in custody)
            # A prior origin can have left the current fine view during the U cut.
            packet = tuple(sorted(names[i] for i in children if mass[site] & (1 << i)))
            assert packet == (("B", "U") if heavy else ("B",))
        else:
            assert receipt["parent"] == names.index("B")
        pushed = EXACT.push_between(ancestry, fine, coarse, [mass[i] for i in fine])
        custody[cut_role] = {i: int(n) for i, n in zip(coarse, pushed)}
        views = receipt["after"]
    assert root_prior == (1,) * len(roles)
    root_after = tuple(custody[z][0] for z in range(len(roles)))
    assert root_after[cut_role] == 1 + sum(1 << names.index(n) for n in packet)
    start = [sum(1 << i for i in view) for view in views]
    initial_a = state_at_sites(start, names, roles, ("A", "X", "Y"))
    trace = []
    ranks, target, path = checked_call(tree, start, trace)
    anchor = trace[0]
    assert anchor["kind"] == "anchor" and anchor["end"] == 0
    assert {order[i] for i in anchor["pair"]} == {"A", "B"}
    assert roles[anchor["label"]] == survivor
    # Stock outer trace records child completion. The leading part of A's
    # child call starts directly after the preceding child (or the root read).
    end = 0
    for event in trace:
        if event["kind"] == "child_normalization":
            if names[event["child"]] == "A":
                break
            end = event["end"]
    else:
        raise AssertionError("no receiver call in outer trace")
    for state in path[:end+1]:
        assert state_at_sites(state, names, roles, ("A", "X", "Y")) == initial_a
    move = edit(path[end], path[end+1], names, roles)
    assert move[:2] == (a_leaves[0], "+")
    before, after = (leaf_overlap(state, names) for state in path[end:end+2])
    return dict(pre=pre, start=start, root_prior=root_prior, root_after=root_after,
                packet=packet, receiver=initial_a, ranks=ranks, endpoint=target,
                anchor=roles[anchor["label"]], move=move, overlap=(before, after), path=path)


def run():
    counts = {first: Counter() for first in "XY"}
    examples = {}
    for order, a, b, triple, reverse in product(permutations("ABC"), permutations("XY"),
                                                permutations("UV"), permutations(range(3)), (False, True)):
        roles = (5, 4, 3) + triple if reverse else triple + (3, 4, 5)
        cells = {(s, heavy): run_cell(order, a, b, roles, s, heavy)
                 for s, heavy in product((0, 1), (False, True))}
        stats = counts[a[0]]
        stats["four_cell_blocks"] += 1
        for key in ("receiver", "root_prior", "ranks", "endpoint"):
            assert all(cell[key] == cells[0, False][key] for cell in cells.values())
        for s in (0, 1):
            light, heavy = cells[s, False], cells[s, True]
            assert light["packet"] != heavy["packet"] and light["root_after"] != heavy["root_after"]
            for key in ("pre", "start", "anchor", "move", "overlap", "path"):
                assert light[key] == heavy[key]
            stats["packet_only_pairs_identical_full_paths"] += 1
        for heavy in (False, True):
            zero, one = cells[0, heavy], cells[1, heavy]
            assert zero["packet"] == one["packet"] and zero["root_after"] == one["root_after"]
            assert (zero["anchor"], one["anchor"]) == (0, 1)
            expected = (0, 1) if a[0] == "X" else (1, 1)
            assert (zero["move"][2], one["move"][2]) == expected
            overlaps = ((1, 2), (1, 1)) if a[0] == "X" else ((1, 1), (1, 1))
            assert (zero["overlap"], one["overlap"]) == overlaps
            stats["equal_packet_pairs"] += 1
            stats["equal_packet_first_writes_differ"] += int(zero["move"] != one["move"])
            stats["equal_packet_overlap_differs"] += int(zero["overlap"] != one["overlap"])
        if a[0] not in examples:
            examples[a[0]] = [dict(survivor=s, packet=c["packet"], anchor=c["anchor"],
                                    first_write=c["move"], overlap=c["overlap"])
                              for (s, _), c in cells.items()]
    return dict(counts=counts, examples=examples)


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2))
