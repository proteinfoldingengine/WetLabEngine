"""Test native acquisition, clearance and final ownership in one recursive call."""
from collections import Counter
from itertools import permutations, product
import json

from descendant_delivery import EXACT
from single_call_anchor import moves, observed_call, verifier


def receiver_shapes():
    return {
        "fork": {"A": ("X", "Y")},
        "balanced": {"A": ("L", "M"), "L": ("X", "Y"), "M": ("U", "V")},
        "comb": {"A": ("L", "W"), "L": ("M", "V"), "M": ("N", "U"), "N": ("X", "Y")},
    }


def check(outer, parent_children, branches, roles, arm):
    names = []
    children = {**branches, "P": parent_children, "R": outer}
    def build(n):
        names.append(n)
        return tuple(build(c) for c in children.get(n, ()))
    tree = build("R")
    a, b, c = 0, 1, 2
    active = arm != "silent"
    leading = a if arm == "release" else b
    holdings = {n: (b,) for n in names}
    holdings.update(R=(a, b, c), S=(leading,), P=(a, b) if active else (b,), C=(c,))
    start = [sum(1 << i for i, n in enumerate(names) if z in holdings[n]) for z in roles]
    nodes, parent, _ = verifier.topology(tree)
    ancestry = tuple(parent.get(i, -1) for i in nodes)
    local = [i for i, n in enumerate(names) if n not in ("P", "S", "C", "R", "D")]
    at, p = names.index("A"), names.index("P")
    origins = sum(1 << i for i in local)
    ranks = verifier.profile_check(tree, 3, start)
    _, _, target = verifier.model(tree, ranks, 3)
    path, calls = observed_call(tree, ranks, start)
    verifier.path_check(tree, 3, ranks, path, start, target)
    edits = moves(path)
    pair = calls[0]["choice"]
    assert {names[i] for i in pair[:2]} == {"P", "S"} and roles[pair[2]] == leading
    assert roles[calls[p]["labels"][0]] == roles[calls[at]["labels"][0]] == leading
    begin, stop = calls[at]["offset"], calls[at]["end"]
    earlier = [(i, roles[z], gain) for i, z, gain in edits[:begin] if i in local]
    assert earlier == ([(at, a, True)] if active else [])
    a_idx, b_idx = roles.index(a), roles.index(b)
    loss_role = b if arm == "release" else a
    internal = edits[begin:stop]
    if active:
        assert internal[0] == (nodes[at][0], a_idx, True)
        assert edits[stop] == (at, roles.index(loss_role), False)
        increases = [i for i, z, gain in internal if gain and z == a_idx]
        decreases = [i for i, z, gain in internal if not gain and roles[z] == loss_role]
        assert sorted(increases) == sorted(decreases) == sorted(set(local) - {at})
        assert len(internal) == 2 * (len(local) - 1)
    else:
        assert not internal

    # Track every birth across the *whole* outer call. Distinct powers of
    # two encode disjoint tags; the real linear P1 map adds their weights.
    owners = [[1 << i if row >> i & 1 else 0 for i in nodes] for row in start]
    first_loss = None
    emitted = None
    for step, (i, z, gain) in enumerate(edits):
        if step == begin:
            assert owners[b_idx][at] == 1 << at and owners[a_idx][at] == 0
        if gain:
            assert owners[z][i] == 0
            continue
        packet = owners[z][i]
        if active and begin <= step < stop:
            subtree = [j for j in local if is_below(j, i, parent)]
            assert packet == (sum(1 << j for j in subtree) if arm == "release" else 0)
            if first_loss is None:
                first_loss = (names[i], roles[z], packet.bit_count())
        if active and step == stop:
            assert packet == (origins if arm == "release" else 0)
            emitted = packet.bit_count()
        fine = [j for j in nodes if path[step][z] >> j & 1]
        coarse = [j for j in nodes if path[step + 1][z] >> j & 1]
        pushed = EXACT.push_between(ancestry, fine, coarse, [owners[z][j] for j in fine])
        assert not (owners[z][parent[i]] & packet)
        owners[z][parent[i]] |= packet
        owners[z][i] = 0
        assert tuple(owners[z][j] for j in coarse) == tuple(pushed)
    target_role, = [roles[z] for z, mask in enumerate(target) if mask >> p & 1]
    at_root = (owners[b_idx][0] & origins).bit_count()
    if arm == "release" or target_role != b:
        assert at_root == len(local)
    else:
        assert all(owners[b_idx][i] & (1 << i) for i in local)
        assert not at_root
    return dict(initial=start, ranks=ranks, endpoint=target, target_role=target_role,
                first_write=None if not internal else (names[internal[0][0]], roles[internal[0][1]]),
                first_loss=first_loss, branch_outgoing=emitted, local_size=len(local),
                terminal_owners=tuple(mask & origins for mask in owners[b_idx]),
                terminal_count_at_root=at_root, receiver_edits=len(internal))


def is_below(v, ancestor, parent):
    while v != ancestor and v in parent:
        v = parent[v]
    return v == ancestor


def run():
    summary = {}
    for shape, branches in receiver_shapes().items():
        counts = Counter()
        witness = {}
        for outer, p_order, flags, roles in product(permutations("PSC"), permutations("AD"),
                product((False, True), repeat=len(branches)), permutations(range(3))):
            ordered = {n: cs[::-1] if flip else cs for (n, cs), flip in zip(branches.items(), flags)}
            release, retain, quiet = [check(outer, p_order, ordered, roles, arm)
                                      for arm in ("release", "retain", "silent")]
            assert release["endpoint"] == retain["endpoint"] == quiet["endpoint"]
            assert release["ranks"] == retain["ranks"] == quiet["ranks"]
            # Only S changes between active arms; it replaces one singleton.
            sites_changed = 0
            for left, right in zip(release["initial"], retain["initial"]):
                sites_changed |= left ^ right
            assert sites_changed.bit_count() == 1
            assert release["first_write"] == retain["first_write"] and quiet["first_write"] is None
            assert release["first_loss"][2] == 1 and retain["first_loss"][2] == 0
            assert release["branch_outgoing"] == release["local_size"] and retain["branch_outgoing"] == 0
            different = release["terminal_owners"] != retain["terminal_owners"]
            assert different == (release["target_role"] == 1)
            counts["presentations"] += 1
            counts["verified_calls"] += 3
            counts["positive_vs_empty_branch_clearance"] += 1
            counts["different_terminal_b_owners"] += int(different)
            counts["same_terminal_b_owners"] += int(not different)
            key = "different_owners" if different else "same_owners"
            if key not in witness:
                fields = ("first_write", "first_loss", "branch_outgoing", "terminal_count_at_root",
                          "receiver_edits", "target_role")
                witness[key] = dict(outer=outer, parent_order=p_order, roles=roles, branches=ordered,
                                    arms={tag:{f: row[f] for f in fields} for tag, row in
                                          zip(("release", "retain", "silent"), (release,retain,quiet))})
        summary[shape] = dict(counts=counts, sites=release["local_size"], witnesses=witness)
    return summary


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2))
