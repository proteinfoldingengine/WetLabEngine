"""Check parent-selected guarded releases on a ten-node retained tree."""
import argparse
from collections import Counter
from itertools import permutations
import json
from pathlib import Path
import sys

from rank_dispatch import edit, load


CHILDREN = {0: (1, 2, 9), 2: (3, 6, 7, 8), 3: (4, 5)}
PARENTS = [-1, 0, 0, 2, 3, 3, 2, 2, 2, 0]
INNER = sum(1 << n for n in range(2, 9))


def presentation(outer, inner, leaves):
    children = {0: outer, 2: inner, 3: leaves}
    nodes = []
    def visit(node):
        nodes.append(node)
        return tuple(visit(child) for child in children.get(node, ()))
    tree = visit(0)
    return tree, nodes


def inspect(p, v, tree, nodes, palette, selector):
    supports = [range(4), selector, (0, 1, 2), (2,), (2,), (2,), (2,), (0,), (1,), (3,)]
    start = [sum(1 << i for i, n in enumerate(nodes) if label in supports[n]) for label in palette]
    q = v.profile_check(tree, 4, start)
    assert q == [2, 3, 1]
    trace = []
    path = p.normalize(start, tree, 4, q, trace=trace)
    v.path_check(tree, 4, q, path, start, v.model(tree, q, 4)[2])
    def physical(raw):
        state = [0] * 4
        for col, mask in enumerate(raw):
            state[palette[col]] = sum(1 << n for i, n in enumerate(nodes) if mask & (1 << i))
        return state
    states = list(map(physical, path))
    anchor = next(r for r in trace if r["kind"] == "anchor")
    chosen = palette[anchor["label"]]
    assert chosen == next(label for label in palette if label in selector)
    assert {nodes[p.layout(tree)[0][i]] for i in anchor["pair"]} == {1, 2}
    inner_order = [nodes[j] for j in p.layout(tree)[nodes.index(2)]]
    target = next(n for n in inner_order if chosen not in supports[n])
    source = inner_order[2]
    end = next(row["end"] for row in trace if row["kind"] == "child_normalization" and nodes[row["child"]] == 2)
    edits = [edit(a, b) for a,b in zip(states, states[1:])]
    f = next(i for i in range(end - 1) if edits[i:i+2] == [(source,chosen,False), (target,chosen,True)])
    assert [n for n in inner_order if not states[f][chosen] & (1 << n)] == [target]
    assert states[end][chosen] & (1 << target)
    if target == 3:
        assert states[end][chosen] & 56 == 56
        assert all(not states[end][j] & 56 for j in range(4) if j != chosen)
        assert all(any(e == (leaf,chosen,True) for e in edits[f+2:end]) for leaf in (4,5))
    return dict(chosen=chosen, source=source, target=target, before=f, child_end=end,
                path=states, edits=edits)



def nested_run(p, v, atom, av):
    # Physical nodes 2..11 are an exact copy of the ten-node preparation.
    pocket, _ = presentation(*CHILDREN.values())
    tree = ((), pocket, ())
    parents = [-1, 0, 0, 2, 2, 4, 5, 5, 4, 4, 4, 2, 0]
    runs = []
    for chosen in (0, 1):
        supports = [range(5), (chosen,), range(4), (0,1), (0,1,2),
                    (2,), (2,), (2,), (2,), (0,), (1,), (3,), (4,)]
        start = [sum(1 << n for n, row in enumerate(supports) if j in row) for j in range(5)]
        q = v.profile_check(tree, 5, start)
        assert q == [2,2,3,1]
        path = p.normalize(start, tree, 5, q)
        v.path_check(tree, 5, q, path, start, v.model(tree,q,5)[2])
        edits = [edit(a,b) for a,b in zip(path,path[1:])]
        assert edits[0] == (3,1-chosen,False)
        assert edits[6:10] == [(9,chosen,False),(5,chosen,True),(6,chosen,True),(7,chosen,True)]
        receipts = []
        for frame in (0,6):
            site, label, _ = edits[frame]
            views = [[n for n in range(13) if mask & (1 << n)] for mask in path[frame]]
            receipt = atom.atomic(parents, views, label, site)
            av.verify_atomic(receipt)
            assert [sum(1 << n for n in view) for view in receipt["after"]] == path[frame+1]
            receipts.append(receipt)
        # Two diagnostic interventions in separate fresh runs, inside the stock lift.
        failures = {}
        for intervention, expected in (("restore_release", "root step not primitive"),
                                       ("withhold_acquisition", "clearance root boundary")):
            hits = []
            def watch(frame, event, arg):
                if event != "call" or frame.f_globals is not p.__dict__:
                    return
                parent = frame.f_back
                if intervention == "restore_release" and frame.f_code.co_name == "roots" and parent.f_code.co_name == "lift_root_path":
                    f = parent.f_locals
                    if f["tree"] == pocket[1] and len(f["path"]) == 7 and not hits:
                        # Inner coordinates: palette index 0 is the bound label.
                        assert not f["current"][0] & (1 << 5) and not f["current"][0] & 2
                        f["current"][0] |= 1 << 5
                        hits.append(True)
                if intervention == "withhold_acquisition" and frame.f_code.co_name == "clear_role":
                    f = frame.f_locals
                    if f["child"] == 1 and f["y"] == 0 and not hits:
                        assert f["state"][0] & 2
                        f["state"][0] &= ~2
                        hits.append(True)
            old = sys.getprofile()
            try:
                sys.setprofile(watch)
                p.normalize(start, tree, 5, q)
            except p.ConstructionFailure as exc:
                assert str(exc) == expected and hits == [True]
                failures[intervention] = str(exc)
            finally:
                sys.setprofile(old)
            assert intervention in failures
        runs.append(dict(selector=chosen, path=path, receipts=receipts, controls=failures))
    left,right = [r["path"] for r in runs]
    assert all((a^b) & ~2 == 0 for a,b in zip(left[0],right[0]))
    seven_node_mask = sum(1 << n for n in range(4,11))
    assert all((a^b) & seven_node_mask == 0 for a,b in zip(left[6],right[6]))
    assert left[-1] == right[-1]
    return runs


def main(demos):
    sys.path.insert(0, str(demos / "v16.53-four-child-boundary"))
    import producer as p
    import verifier as v
    atom = load("parent_source", demos / "v16.26-consistency-increment-law/engine.py")
    av = load("parent_source_check", demos / "v16.26-consistency-increment-law/verify.py")
    tree, nodes = presentation(*CHILDREN.values())
    focal = []
    for selector in [(0,), (1,), (0,1)]:
        row = inspect(p, v, tree, nodes, range(4), selector)
        f, x, path = row["before"], row["chosen"], row["path"]
        views = [[n for n in range(10) if mask & (1 << n)] for mask in path[f]]
        receipt = atom.atomic(PARENTS, views, x, row["source"])
        av.verify_atomic(receipt)
        assert [sum(1 << n for n in view) for view in receipt["after"]] == path[f+1]
        assert row["edits"][f:f+4] == [(7,x,False), (3,x,True), (4,x,True), (5,x,True)]
        focal.append(dict(selector=selector, receipt=receipt, **row))
    a,b = focal[:2]
    assert [z & INNER for z in a["path"][a["before"]]] == [z & INNER for z in b["path"][b["before"]]]
    assert a["path"][-1] == b["path"][-1]
    common = focal[2]["path"][0]
    single_cut = {}
    for label in (0,1):
        shared_views = [[n for n in range(10) if mask & (1 << n)] for mask in common]
        cut = atom.atomic(PARENTS, shared_views, label, 1)
        av.verify_atomic(cut)
        assert [sum(1 << n for n in view) for view in cut["after"]] == focal[1-label]["path"][0]
        single_cut[label] = cut
    counts = Counter()
    routes = Counter()
    for outer in permutations(CHILDREN[0]):
        for inner in permutations(CHILDREN[2]):
            for leaves in permutations(CHILDREN[3]):
                tree, nodes = presentation(outer, inner, leaves)
                for palette in permutations(range(4)):
                    for x in (0,1):
                        row = inspect(p, v, tree, nodes, palette, (x,))
                        assert row["chosen"] == x
                        counts["verified_runs"] += 1
                        routes[x,row["source"],row["target"]] += 1
                        if row["target"] == 3:
                            counts["selected_binary_receiver"] += 1
                        if inner == CHILDREN[2]:
                            assert (row["source"],row["target"]) == (7,3)
                            counts["original_inner_traversal"] += 1
    return dict(nested=nested_run(p, v, atom, av), counts=counts, routes=[dict(label=x,source=s,receiver=t,runs=n)
                for (x,s,t), n in sorted(routes.items())], focal=focal, selector_controls=single_cut)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("demos", type=Path)
    print(json.dumps(main(parser.parse_args().demos.resolve()), indent=2, sort_keys=True))
