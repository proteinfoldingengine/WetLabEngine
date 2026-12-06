"""Separate the inner anchor read, sibling loss and first receiver write in one call."""
from collections import Counter
from itertools import permutations, product
import json

from descendant_delivery import EXACT
from receiver_next_action import leaf_overlap, state_at_sites
from single_call_anchor import moves, observed_call, verifier


def fixture(outer, inner, leaves, roles, selected, wide):
    children = {"R": outer, "P": inner, "A": leaves}
    names = []
    def make_tree(node):
        names.append(node)
        return tuple(make_tree(c) for c in children.get(node, ()))
    tree = make_tree("R")
    holds = dict(R=range(5), P=(0, 1, 2, 3), S=(selected,), C=(4,),
                 A=(0, 1, 2), B=(0, 1) if wide else (selected,), D=(3,), X=(2,), Y=(0, 2))
    start = [sum(1 << i for i, n in enumerate(names) if z in holds[n]) for z in roles]
    ranks = verifier.profile_check(tree, 5, start)
    _, _, end = verifier.model(tree, ranks, 5)
    path, observations = observed_call(tree, ranks, start)
    verifier.path_check(tree, 5, ranks, path, start, end)
    edits = [(names[site], roles[z], gain) for site, z, gain in moves(path)]
    outer_anchor = observations[0]
    p, b, a = (names.index(n) for n in ("P", "B", "A"))
    inner_anchor, b_call, a_call = (observations[i] for i in (p, b, a))
    for obs, expected_pair in ((outer_anchor, {"P", "S"}), (inner_anchor, {"A", "B"})):
        x, y, z = obs["choice"]
        assert {names[x], names[y]} == expected_pair and roles[z] == selected
    assert roles[inner_anchor["labels"][0]] == roles[a_call["labels"][0]] == selected
    delivery = a_call["offset"]
    assert all(site not in ("A", "X", "Y") for site, _, _ in edits[:delivery])
    first_edit = edits[delivery]
    expected = selected if leaves[0] == "X" else 1
    assert first_edit == (leaves[0], expected, True)
    active = {site: sorted(holds[site]) for site in ("A", "X", "Y")}
    assert state_at_sites(path[delivery], names, roles, active) == active
    overlap = leaf_overlap(path[delivery + 1], names)
    assert overlap == (2 if leaves[0] == "X" and selected == 0 else 1)
    cut = None
    if wide:
        # A leaf call returns immediately; P's subsequent trim is its first loss.
        cut = b_call["offset"]
        assert edits[cut] == ("B", 1 - selected, False)
        assert not any(site == "B" for site, _, _ in edits[:cut])
        assert inner_anchor["offset"] <= cut
        assert (cut < delivery) == (inner.index("B") < inner.index("A"))
        # The cut genuinely sends B's original to its parent under the P1 lift.
        _, parents, _ = verifier.topology(tree)
        ancestry = tuple(parents.get(i, -1) for i in range(len(names)))
        z = roles.index(1 - selected)
        fine = [i for i in range(len(names)) if path[cut][z] >> i & 1]
        coarse = [i for i in range(len(names)) if path[cut + 1][z] >> i & 1]
        image = EXACT.push_between(ancestry, fine, coarse, [int(i == b) for i in fine])
        assert tuple(image) == tuple(int(i == p) for i in coarse)
        assert state_at_sites(path[cut + 1], names, roles, ("B",))["B"] == [selected]
    else:
        assert len(b_call["labels"]) == 1 and roles[b_call["labels"][0]] == selected
        # There is no initial trim here. Later target transport can still edit B.
    return dict(move=first_edit, overlap=overlap, receiver=active, ranks=ranks, end=end,
                initial_p=state_at_sites(start, names, roles, ("P", "A", "X", "Y", "B", "D")),
                anchor_after_edits=inner_anchor["offset"], cut_edit=None if cut is None else cut+1,
                write_edit=delivery+1)


def run():
    counts = Counter()
    comparisons = {}
    examples = {}
    for outer, inner, leaves, roles in product(permutations("PSC"), permutations("ABD"),
                                              permutations("XY"), permutations(range(5))):
        panel = {(selected, wide): fixture(outer, inner, leaves, roles, selected, wide)
                 for selected, wide in product((0, 1), (True, False))}
        z, o = panel[0, True], panel[1, True]
        assert z["initial_p"] == o["initial_p"]
        assert all(row["ranks"] == z["ranks"] and row["end"] == z["end"]
                   and row["receiver"] == z["receiver"] for row in panel.values())
        x_first = leaves[0] == "X"
        assert (z["move"] != o["move"]) == (z["overlap"] != o["overlap"]) == x_first
        before = inner.index("B") < inner.index("A")
        order_key = "cut_before_write" if before else "write_before_cut"
        label = order_key + "_" + leaves[0] + "_first"
        counts[label] += 1
        counts["presentations"] += 1
        counts["verified_calls"] += len(panel)
        for s in (0, 1):
            normal, pretrimmed = panel[s, True], panel[s, False]
            assert normal["move"] == pretrimmed["move"] and normal["overlap"] == pretrimmed["overlap"]
            counts["pretrimmed_matches"] += 1
            # Exchange only the positions of A and B in the three-child order.
            key = (outer, inner.index("D"), leaves, roles, s)
            answer = (normal["move"], normal["overlap"])
            if key in comparisons:
                assert comparisons.pop(key) == answer
                counts["reordered_matches"] += 1
            else:
                comparisons[key] = answer
        if label not in examples:
            examples[label] = dict(outer=outer, inner=inner, leaves=leaves, roles=roles,
                                   arms=[{k: row[k] for k in ("move","overlap","anchor_after_edits",
                                                             "cut_edit","write_edit")} for row in (z,o)])
    assert not comparisons
    return dict(counts=dict(sorted(counts.items())), examples=examples)


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2))
