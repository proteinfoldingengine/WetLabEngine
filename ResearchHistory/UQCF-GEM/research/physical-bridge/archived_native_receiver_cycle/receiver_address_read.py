"""Observe the native enclosing rewrite and replay it with the traversal held fixed."""
import json
from pathlib import Path
import sys
from unittest.mock import patch

from recursive_exchange import ORDERS, fixture, layout, physical_edits, run


def build(depth, payload, switches):
    tree, holdings, cells = fixture(depth, payload, ORDERS[0], False)
    def reorder(node):
        name, children = node
        if name in cells and name in switches:
            a, b, c, f = children
            children = c, b, a, f
        return name, tuple(reorder(child) for child in children)
    return reorder(tree), holdings, cells


def measure(p, v, depth, payload, switches):
    tree, holdings, cells = build(depth, payload, switches)
    shape, names = layout(tree)
    original = p.replace_role
    captured = []
    def observe(current, nodes, child, old, new, path):
        chosen = len(nodes) == len(names) and child == names.index("M") and (old, new) == (payload, 0)
        if chosen:
            prior = current.copy()
            offset = len(path)
        result = original(current, nodes, child, old, new, path)
        if chosen:
            captured.append([prior] + path[offset:])
        return result
    with patch.object(p, "replace_role", observe):
        _, path = run(p, v, tree, holdings, list(range(7)))
    segment, = captured
    onset, = [i for i, state in enumerate(path) if state == segment[0] and path[i:i+len(segment)] == segment]
    reference_names = layout(fixture(depth, payload, ORDERS[0], False)[0])[1]
    perm = [names.index(name) for name in reference_names]
    def align(state):
        return [sum((mask >> pos & 1) << i for i, pos in enumerate(perm)) for mask in state]
    aligned = [align(state) for state in segment]
    tracked = []
    for cell in cells:
        for fork in "AC":
            for bit in "01":
                tracked.append(cell + fork + bit)
    expected = {n for n in tracked if n[-2] == ("C" if n[:-2] in switches else "A")}
    def held(state, name):
        pos = reference_names.index(name)
        return [j for j, mask in enumerate(state) if mask >> pos & 1]
    assert {n for n in tracked if held(aligned[0], n) == [payload]} == expected
    actual = physical_edits(segment, names, list(range(7)))
    for n in tracked:
        observed = [(j, gain) for address, j, gain in actual if address == n]
        assert observed == ([(0, True), (payload, False)] if n in expected else [])
    return shape, reference_names, aligned, expected, onset, v.profile_check(shape, 7, path[0])


def replay(p, v, shape, names, state, old, target):
    """Use the same ordered tree, subtree address and replacement in both inputs."""
    path = [state.copy()]
    p.replace_role(state.copy(), p.layout(shape), names.index("M"), old, 0, path)
    for step in path:
        ranks = v.profile_check(shape, 7, step)
        assert sum(abs(a-b) for a, b in zip(ranks, target)) <= 1
    physical_edits(path, names, list(range(7)))
    return path


def main(demos):
    sys.path.insert(0, str(demos / "v16.53-four-child-boundary"))
    import producer as p
    import verifier as v
    result = []
    for depth in (1, 2, 5):
        cells = sorted(fixture(depth, 4, ORDERS[0], False)[2])
        masks = range(1 << len(cells)) if depth < 5 else (0, 0x55555555, 0xaaaaaaaa, 0xffffffff)
        base = {}
        for mask in masks:
            switches = {c for i, c in enumerate(cells) if mask >> i & 1}
            pair = [measure(p, v, depth, x, switches) for x in (4, 5)]
            for (shape, names, segment, expected, onset, target), x in zip(pair, (4, 5)):
                same = replay(p, v, shape, names, segment[0], x, target)
                assert same[-1] == segment[-1]
                # Alignment removes encoding differences. Sibling order can still alter primitive edit order.
                assert sorted(physical_edits(same, names, list(range(7)))) == sorted(
                    physical_edits(segment, names, list(range(7))))
                other = replay(p, v, shape, names, segment[0], 9-x, target)
                assert len(other) == 1
                if mask == 0:
                    base[x] = segment[0]
                changed = {name for i, name in enumerate(names)
                           if any((a ^ b) >> i & 1 for a, b in zip(base[x], segment[0]))}
                allowed = {cell + fork + bit for cell in switches for fork in "AC" for bit in ("", "0", "1")}
                assert changed == allowed
                result.append(dict(depth=depth, mask=hex(mask), selector=x, before_frame=onset,
                                   targeted_leaves=len(expected), matched_edits=len(same)-1,
                                   opposite_edits=0, changed_input_sites=len(changed)))
    return result


if __name__ == "__main__":
    print(json.dumps(main(Path(sys.argv[1]).resolve()), indent=2))
