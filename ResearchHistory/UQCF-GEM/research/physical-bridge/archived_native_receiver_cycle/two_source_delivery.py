"""Verify two direct first deliveries into one receiver in the unmodified v16.53 law."""
from collections import Counter
from hashlib import sha1
from itertools import permutations, product
import json
from pathlib import Path
import sys
from unittest.mock import patch

from width_selected_destination import layout, leaf, run
from recursive_exchange import physical_edits

BOUNDARY = (0, 1, 4, 5)
CHOICES = {"S": (2, 6), "L": (3, 7)}
SOURCES = tuple(CHOICES)
PIN = {"producer.py": "0501a1b32c0a660646ff95ecbb8a37a8f2e04b80",
       "verifier.py": "54e23706c170d0bb82c1b78161290145b6b99af7",
       "feasibility.py": "9e995e21c9a477034a2fd4be615e28a2551b0bf9",
       "coverage.py": "e90576a0285357f62ca2f9d9cac872b2a226e823"}


def cell(order, wide_leaves=(0, 1, 2, 3), compact_sources=()):
    forks, holds = {}, {"K": tuple(range(8))}
    if compact_sources:
        holds["K"] = tuple(range(6))
    narrow = dict(zip(SOURCES, ((j,) for j in compact_sources))) if compact_sources else CHOICES
    for n in "WSL":
        leaves = wide_leaves if n == "W" else range(4)
        forks[n] = n, tuple(leaf(n + str(i)) for i in leaves)
        holds[n] = BOUNDARY if n == "W" else narrow[n]
        for i in range(4):
            holds[n + str(i)] = (BOUNDARY[i],) if n == "W" else narrow[n]
    return ("K", tuple(forks[n] for n in order)), holds


def held(nodes, labels, raw, name):
    index = nodes.index(name)
    return sorted(x for x, mask in zip(labels, raw) if mask & (1 << index))


def observe_cell(p, v, tree, holds, palette):
    _, nodes = layout(tree)
    original = p.replace_role
    calls = []
    def observed(state, children, child, old, new, path):
        caller = sys._getframe(1)
        # Root coordinates identify the central call, excluding all leaf-level sorts.
        if len(children) != len(nodes):
            return original(state, children, child, old, new, path)
        parent = caller.f_back
        is_cross = parent.f_code.co_name == "cross"
        begin = len(path) - 1
        result = original(state, children, child, old, new, path)
        calls.append((nodes[child], palette[old], palette[new], begin, len(path)-1, is_cross))
        return result
    with patch.object(p, "replace_role", observed):
        _, path = run(p, v, tree, holds, palette)
    # Pair the original worker's two replacements. A standalone replacement cannot
    # qualify as a sender-to-peer exchange.
    swaps = []
    index = 0
    while index < len(calls):
        a = calls[index]
        if not a[5]:
            index += 1
            continue
        b = calls[index+1]
        assert b[5] and a[0] != b[0] and a[1:3] == (b[2], b[1]) and a[4] == b[3]
        swaps.append((a, b))
        index += 2
    return nodes, path, calls, swaps


def inspect(p, v, order, palette, x, z, wide_leaves=(0, 1, 2, 3), control=False, absent=(), saturated=False):
    tree, holds = cell(order, wide_leaves, (x,z) if saturated else ())
    for source, label in zip(SOURCES, (x,z)):
        if source in absent:
            for n in (source, *(source+str(i) for i in range(4))):
                holds[n] = tuple(j for j in holds[n] if j != label)
    nodes, path, calls, swaps = observe_cell(p,v,tree,holds,palette)
    edits = physical_edits(path,nodes,palette)
    routes, arrivals, prunes = {}, {}, {}
    for source, label in zip(SOURCES, (x, z)):
        if control and source == "L":
            continue
        if source in absent:
            write = next((c for c in calls if c[2] == label), None)
            assert write and write[0] == "W" and not write[5]
            assert all(not mask & (1 << nodes.index(n)) for j,mask in zip(palette,path[0])
                       if j == label for n in ("S","L","W"))
            arrivals[source] = dict(peer="W", standalone_first_write=write[3]+1)
            continue
        early = [(i+1,j,add) for i,(n,j,add) in enumerate(edits[:calls[0][3]]) if n == source]
        if saturated:
            assert not early
        else:
            discarded = next(j for j in CHOICES[source] if j != label)
            assert len(early) == 1 and early[0][1:] == (discarded,False)
            prunes[source] = dict(edit=early[0][0], discarded=discarded)
        route = []
        for a, b in swaps:
            if label in a[1:3]:
                giver, taker = (a, b) if a[1] == label else (b, a)
                route.append(giver[0] + taker[0])
                if len(route) == 1:
                    assert giver[0] == source
                    gain = next(i for i in range(taker[3], taker[4]) if edits[i] == (taker[0], label, True))
                    loss = next(i for i in range(giver[3], giver[4]) if edits[i] == (giver[0], label, False))
                    earlier_peers = [n for n, j, add in edits[:gain] if n in "WSL" and n != source and j == label and add]
                    assert not earlier_peers
                    arrivals[source] = dict(source_loss=loss+1, peer_gain=gain+1, peer=taker[0])
        assert route
        # Removing a role at the other source can change a later pivot.
        if not absent:
            assert route[0] == source + ("L" if control else "W")
        routes[source] = route
    record = {n: held(nodes, palette, path[-1], n) for n in ("W","W0","W1","W2","W3")}
    if not control:
        selected = {x,z}
        assert set(record["W"]) & {2,3,6,7} == selected
        assert all(len(record["W"+str(i)]) == 1 for i in range(4))
        assert set(vv[0] for n,vv in record.items() if n != "W") == set(record["W"])
        assert all(label not in held(nodes,palette,path[-1],branch) for label in selected for branch in SOURCES)
    else:
        assert x in record["W"]
    return nodes, path, dict(order=order, palette=list(palette), routes=routes, arrivals=arrivals, source_compression=prunes, receiver=record)


def enclose(p,v,order,leaf_order,wrapper_orders,global_palette,x,z,saturated=False):
    prefix = (0,1,2,3) if saturated else (0,1,x,z,4,5)
    cell_size = 6 if saturated else 8
    palette = prefix + tuple(j for j in global_palette if j < cell_size and j not in prefix)
    names, local, info = inspect(p,v,order,palette,x,z,leaf_order,saturated=saturated)
    tree, holds = cell(order,leaf_order,(x,z) if saturated else ())
    for depth, (marker, siblings) in enumerate(zip(prefix,wrapper_orders)):
        extra = cell_size+depth
        root, mark, spare = "P"+str(depth), "M"+str(depth), "U"+str(depth)
        children = (leaf(mark),tree,leaf(spare))
        tree = root,tuple(children[j] for j in siblings)
        holds.update({root:tuple(range(extra+1)), mark:(marker,), spare:(extra,)})
    outer_names, path = run(p,v,tree,holds,global_palette)
    offset = outer_names.index("K")
    assert outer_names[offset:offset+len(names)] == names
    region = (1 << len(names))-1
    projection = [[(state[global_palette.index(j)] >> offset) & region for j in palette] for state in path]
    start_frames = [i for i in range(len(path)-len(local)+1) if projection[i:i+len(local)] == local]
    assert len(start_frames)==1
    start = start_frames[0]
    finish = start+len(local)-1
    record = {n:held(outer_names,global_palette,path[finish],n) for n in info["receiver"]}
    assert record == info["receiver"]
    info.update(local_start=start,local_end=finish,global_end=len(path)-1,global_palette=global_palette,
                leaf_order=leaf_order,wrapper_orders=wrapper_orders,
                final_receiver={n:held(outer_names,global_palette,path[-1],n) for n in record})
    return info, outer_names, path


def main(demos):
    demo = demos/"v16.53-four-child-boundary"
    for file, expected in PIN.items():
        data = (demo/file).read_bytes()
        assert sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest() == expected
    sys.path.insert(0,str(demo))
    import producer as p
    import verifier as v
    counts, chronological, detours = Counter(),Counter(),Counter()
    route_table = {}
    for x,z in product(*CHOICES.values()):
        for order in permutations("WSL"):
            for boundary in permutations(BOUNDARY):
                for middle in permutations((x,z)):
                    for spare in permutations({2,3,6,7} - {x,z}):
                        palette = boundary[:2]+middle+boundary[2:]+spare
                        _,_,info = inspect(p,v,order,palette,x,z)
                        counts[x,z] += 1
                        for source, arrival in info["arrivals"].items():
                            chronological["release_first" if arrival["source_loss"]<arrival["peer_gain"] else "gain_first"] += 1
                            detours[len(info["routes"][source])>1] += 1
                        if palette == (0,1,2,3,4,5,6,7):
                            route_table["".join(order)] = info
    assert list(counts.values()) == [576]*4 and len(route_table) == 6
    orders = list(permutations(range(3)))
    leaves = list(permutations(range(4)))
    nested, examples = [], []
    # Cover the 24 wide-leaf traversals and six central traversals, with all four
    # interventions at exactly the same global conventions within each group.
    for n,leaf_order in enumerate(leaves):
        order = tuple(permutations("WSL"))[n % 6]
        wrappers = tuple(orders[(n+d) % 6] for d in range(6))
        labels = list(range(14))
        if n % 2:
            labels.reverse()
        rotation = n % len(labels)
        labels = labels[rotation:]+labels[:rotation]
        finals, joins, priors = [], [], []
        for x,z in product(*CHOICES.values()):
            info, names, path = enclose(p,v,order,leaf_order,wrappers,labels,x,z)
            finals.append(path[-1])
            priors.append(path[0])
            joins.append(tuple(info["receiver"]["W"]))
            nested.append(info)
            if n == 0:
                examples.append(dict(x=x,z=z,nodes=names,palette=labels,path=path))
        assert len(set(joins)) == 4 and finals.count(finals[0]) == 4
        for i,(x,z) in enumerate(product(*CHOICES.values())):
            delta = {name for pos,name in enumerate(names) if any((a^b) >> pos & 1 for a,b in zip(priors[0],priors[i]))}
            assert delta == ({"M2"} if x != 2 else set()) | ({"M3"} if z != 3 else set())
    ablations = []
    for order in permutations("WSL"):
        for x,z in product(*CHOICES.values()):
            selected = (x,z)
            unused = tuple(sorted({2,3,6,7}-set(selected)))
            palette = (0,1,*selected,4,5,*unused)
            nodes,path,_ = inspect(p,v,order,palette,x,z)
            def receiver_changes(trajectory):
                return [e for e in physical_edits(trajectory,nodes,palette) if e[0].startswith("W")]
            active = receiver_changes(path)
            for missing in (("S",),("L",),("S","L")):
                _,altered,info = inspect(p,v,order,palette,x,z,absent=missing)
                assert path[-1] == altered[-1]
                changed = receiver_changes(altered)
                difference = next((k+1 for k,(a,b) in enumerate(zip(active,changed)) if a!=b), None)
                if difference is None and len(active) != len(changed):
                    difference = min(len(active),len(changed))+1
                ablations.append(dict(order=order,x=x,z=z,absent=missing,
                                      identical_local_history=changed==active,first_difference=difference,
                                      active_edits=len(active),ablated_edits=len(changed),first_writes=info["arrivals"]))
    saturated_counts = Counter()
    compact_examples = []
    for x,z in ((2,3),(3,2)):
        for order in permutations("WSL"):
            for boundary in permutations(BOUNDARY):
                for middle in permutations((2,3)):
                    palette = boundary[:2]+middle+boundary[2:]
                    _,_,info = inspect(p,v,order,palette,x,z,saturated=True)
                    saturated_counts[str(x)+","+str(z)] += 1
            wrappers = tuple(orders[(i+list(permutations("WSL")).index(order)) % 6] for i in range(4))
            global_palette = tuple(range(10)) if x == 2 else tuple(reversed(range(10)))
            info,_,_ = enclose(p,v,order,(3,2,0,1),wrappers,global_palette,x,z,saturated=True)
            compact_examples.append(info)
    assert list(saturated_counts.values()) == [288,288]
    _,_,control = inspect(p,v,tuple("SLW"),(7,1,2,3,4,5,0,6),2,3,control=True)
    return dict(stock_git_blobs=PIN,saturated_runs=saturated_counts,saturated_enclosing=compact_examples,local_runs={f"{x},{z}":n for (x,z),n in counts.items()},
                first_exchange_edit_order=chronological,after_first_again_crosses={str(k):n for k,n in detours.items()},
                reference_routes=route_table,negative_control=control,source_ablations=ablations,full_runs=nested,reference_full_paths=examples)


if __name__ == "__main__":
    print(json.dumps(main(Path(sys.argv[1]).resolve()),sort_keys=True,separators=(",",":")))
