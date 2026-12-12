"""Check native receipt, onward exchange and matched post-receipt replays."""
from collections import Counter
from itertools import permutations
import json
from pathlib import Path
import sys
from unittest.mock import patch

from width_selected_destination import layout, leaf, run
from recursive_exchange import physical_edits


def fixture(roles, anchor, order):
    forks = [(n, (leaf(n+"0"), leaf(n+"1"))) for n in "ABCD"]
    k = "K", tuple(forks)
    h = "H", tuple({"P": leaf("P"), "K": k, "T": leaf("T")}[i] for i in order)
    j = "J", (leaf("S"), h, leaf("U"))
    supports = {"J": range(6), "S": (anchor,), "U": (5,), "H": range(5),
                "P": (0,), "T": (4,), "K": range(4)}
    for n, role in zip("ABCD", roles):
        for suffix in ("", "0", "1"):
            supports[n+suffix] = (role,)
    return j, supports, k


def inspect(p, v, roles, anchor, order):
    tree, supports, inner = fixture(roles, anchor, order)
    shape, names = layout(inner)
    _, all_names = layout(tree)
    stack, exchanges, local_paths, read = [], [], [], []
    old_norm, old_replace = p.normalize, p.replace_role

    def norm(raw, t, k, q):
        if stack:
            ctx = sys._getframe(1).f_locals
            parent_names, parent_labels = stack[-1]
            physical = [parent_names[i] for i in ctx["vs"]]
            palette = [parent_labels[i] for i in ctx["labels"]]
        else:
            physical, palette = all_names, list(range(6))
        stack.append((physical, palette))
        try:
            path = old_norm(raw, t, k, q)
        finally:
            stack.pop()
        if physical[0] == "K":
            assert physical == names
            assert palette == [0, anchor] + [i for i in (1, 2, 3) if i != anchor]
            verified_end = v.model(t, q, k)[2]
            v.path_check(t, k, q, path, raw, verified_end)
            local_paths.append((list(q), palette, path))
        return path

    def replace(state, nodes, child, old, new, path):
        if stack[-1][0][0] != "K":
            return old_replace(state, nodes, child, old, new, path)
        frame = sys._getframe(1)
        assert frame.f_back.f_code.co_name == "cross"
        labels = stack[-1][1]
        begin = len(path) - 1
        result = old_replace(state, nodes, child, old, new, path)
        exchanges.append((names[child], labels[old], labels[new], begin, len(path)-1))
        return result

    with patch.object(p, "normalize", norm), patch.object(p, "replace_role", replace):
        _, whole = run(p, v, tree, supports, list(range(6)))
    q, palette, path = local_paths[0]
    assert len(local_paths) == 1
    first = exchanges[:2]
    payload = roles[0]
    assert first == [("A", payload, 0, 0, 6), ("B", 0, payload, 6, 12)]
    for step in path[:13]:
        read.append([step[palette.index(j)] for j in range(4)])
    # Earlier selectors visited by the enclosing calls are compact singleton leaves.
    local_edits = physical_edits(path, names, palette)
    whole_edits = physical_edits(whole, all_names, list(range(6)))
    assert whole_edits[:len(local_edits)] == local_edits
    selector_mask = 1 << all_names.index("S")
    exterior_blind_prefix = [[z & ~selector_mask for z in step] for step in whole[:13]]
    fixed_coordinates = read[-1][:]
    restarted_physical = old_norm(fixed_coordinates, shape, 4, q, order=palette)
    assert restarted_physical == [[step[palette.index(j)] for j in range(4)] for step in path[12:]]
    next_peer = None if payload == anchor else "ABCD"[roles.index(anchor)]
    if next_peer:
        assert exchanges[2:4] == [("B", payload, anchor, 12, 18), (next_peer, anchor, payload, 18, 24)]
        for n in (next_peer, next_peer+"0", next_peer+"1"):
            i = names.index(n)
            assert [j for j,z in zip(palette,path[24]) if z >> i & 1] == [payload]
    else:
        assert all(row[0] != "B" for row in exchanges[2:])
    restart = old_norm(path[12], shape, 4, q)
    assert restart == path[12:]
    v.path_check(shape, 4, q, restart, path[12], v.model(shape, q, 4)[2])
    return dict(payload=payload, anchor=anchor, peer=next_peer, roles=roles, order=order,
                prefix=read, whole_except_selector=exterior_blind_prefix, exchanges=exchanges, global_edits=len(whole)-1, local_edits=len(path)-1)


def main(demos):
    sys.path.insert(0, str(demos / "v16.53-four-child-boundary"))
    import producer as p
    import verifier as v
    rows = []
    for a,c,d in permutations((1,2,3)):
        roles = (a,0,c,d)
        for order in permutations("PKT"):
            group = [inspect(p,v,roles,t,"".join(order)) for t in (1,2,3)]
            assert all(r["prefix"] == group[0]["prefix"] for r in group)
            assert all(r["whole_except_selector"] == group[0]["whole_except_selector"] for r in group)
            for r in group:
                del r["whole_except_selector"]
            assert {r["peer"] for r in group} == {None,"C","D"}
            rows.extend(group)
    counts = Counter("keep" if r["peer"] is None else r["peer"] for r in rows)
    witness = [r for r in rows if r["roles"] == (1,0,2,3) and r["order"]=="PKT"]
    return dict(runs=len(rows),counts=counts,witness=witness,all_inputs=[
        {k:v for k,v in r.items() if k not in ("prefix","exchanges")} for r in rows])


if __name__ == "__main__":
    print(json.dumps(main(Path(sys.argv[1]).resolve()), indent=2))
