"""Trace M9's inherited clearance; decode physical tips by their entry holdings."""
from collections import Counter
from copy import deepcopy
from itertools import permutations, product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "clearance_return_memory"))
from matched_calls import m9, run
from inherited_binding import load_clearance
from mechanisms import native
from universe import guard_case
from verifier import verify_nested


def observed(case):
    stock_clear, _ = load_clearance()
    calls = []

    def profile(frame, event, arg):
        if event != "call" or frame.f_code is not stock_clear.__code__:
            return
        if frame.f_back.f_code is not native.__code__:
            return
        args = frame.f_locals
        caller = frame.f_back.f_locals
        calls.append(dict(edge=len(caller["parent_boundaries"])-1, child=args["child"],
                          x=args["x"], y=args["y"], active=sorted(caller["active"])))

    previous = sys.getprofile()
    try:
        sys.setprofile(profile)
        out, errors = run(case)
    finally:
        sys.setprofile(previous)
    normal, normal_errors = run(case)
    assert errors == normal_errors and out == normal
    if errors:
        return None, [], errors
    assert out["status"] != "REFUSED"
    recorded = out["facts"]["clearance"]
    assert [(c["child"], c["x"], c["y"]) for c in calls] == [
        (c["child"], c["x"], c["y"]) for c in recorded]
    nodes, fine, bounds = out["nodes"], out["nested_path"], out["facts"]["parent_boundaries"]
    for c in calls:
        i, v, x, y = c["edge"], c["child"], c["x"], c["y"]
        start, end = bounds[i:i+2]
        before = fine[start]
        tips = nodes[v]
        owners = [t for t in tips if x in before[t]]
        tip, = owners
        assert set(c["active"]) == {z for t in tips for z in before[t]}
        assert y == min(set(before[v])-set(c["active"]))
        assert end == start+3
        changes = [([u for u in range(len(nodes)) if a[u] != b[u]], set(a[t]) ^ set(b[t]))
                   for a, b, t in zip(fine[start:end], fine[start+1:end+1], (tip, tip, v))]
        assert changes == [([tip], {y}), ([tip], {x}), ([v], {x})]
        assert y in fine[start+1][tip] and x not in fine[start+2][tip] and x not in fine[end][v]
        c["tip"] = tip
    return out, calls, []


def entry(record):
    nodes = record["nodes"]
    rows = list(map(frozenset, record["nested_path"][0]))
    full = [v for v in nodes[0] if rows[v] == rows[0]]
    proper = [v for v in nodes[0] if v not in full]
    isolated, = [v for v in proper if all(rows[v].isdisjoint(rows[w]) for w in proper if w != v)]
    D, = {frozenset.union(*(rows[t] for t in nodes[v])) for v in full}
    B = rows[isolated]
    return isolated, B, rows[0] - (D | B)


def encode(case, mapping):
    trial = deepcopy(case)
    for rows in (trial["identity"][2], trial["identity"][3]["target"]):
        rows[:] = [sorted(mapping[x] for x in row) for row in rows]
    return trial


def prefix_symmetries(record,edge,parent,roles):
    """Lift role permutations to physical tips and test every frame up to this edge."""
    nodes, frames = record["nodes"], record["nested_path"]
    stop = record["facts"]["parent_boundaries"][edge]
    tip_for = {z:t for t in nodes[parent] for z in frames[stop][t]}
    symmetries = []
    for image in permutations(roles):
        rename = dict(zip(roles,image))
        site = list(range(len(nodes)))
        for x,y in rename.items():
            site[tip_for[x]] = tip_for[y]
        assert all({site[t] for t in children} == set(nodes[site[v]])
                   for v,children in enumerate(nodes))
        assert all({rename.get(z,z) for z in frame[v]} == set(frame[site[v]])
                   for frame in frames[:stop+1] for v in range(len(nodes)))
        symmetries.append(rename)
    return symmetries


def local_choices(record, edge, k, focal):
    # Independent local alternatives, not complete calls to guards().
    nodes, frames = record["nodes"], record["nested_path"]
    start = record["facts"]["parent_boundaries"][edge]
    rows = list(map(set, frames[start]))
    parent, = [v for v in nodes[0] if len(rows[v]) == len(nodes[v])+1 and rows[v] != rows[0]]
    assert parent == focal
    active = set.union(*(rows[t] for t in nodes[parent]))
    external = set().union(*(rows[v] for v in nodes[0] if v != parent and rows[v] != rows[0]))
    spare, = rows[parent]-active
    acquired, = active & external
    clear, _ = load_clearance()
    surviving = tuple(sorted(active-external))
    stabilizers = prefix_symmetries(record,edge,parent,surviving)
    prior_edge = edge-1
    original_B = tuple(sorted(frames[0][parent]))
    initial_symmetries = prefix_symmetries(record,prior_edge,parent,original_B)
    initial_active = {z for t in nodes[parent] for z in frames[
        record["facts"]["parent_boundaries"][prior_edge]][t]}
    assert initial_active == set(original_B)
    assert not any(all(g[x]==x for g in initial_symmetries) for x in initial_active)
    results = []
    for x in sorted(rows[parent]):
        masks = [sum(1 << v for v, row in enumerate(rows) if z in row) for z in range(k)]
        word = [masks[:]]
        if x in active:
            clear(masks, nodes, parent, x, spare, word)
        masks[x] &= ~(1 << parent)
        word.append(masks[:])
        expanded = [[[z for z, mask in enumerate(state) if mask & (1 << v)]
                     for v in range(len(nodes))] for state in word]
        assert frames[start] == expanded[0]
        errors = verify_nested(frames[:start]+expanded, nodes, record["targets"], k)
        stock = frames[start:record["facts"]["parent_boundaries"][edge+1]+1] == expanded
        results.append(dict(drop=x, role=("unused" if x == spare else
                            "received" if x == acquired else "surviving_isolated"),
                            stock=stock, errors=errors, fixed_by_survivor_permutations=all(
                                g.get(x,x)==x for g in stabilizers),
                            parent_after=expanded[-1][parent],
                            tip_writes=int(x in active)))
    assert all(not r["errors"] for r in results)
    assert sum(r["stock"] for r in results)==1
    forced = [r["drop"] for r in results if r["tip_writes"] and r["fixed_by_survivor_permutations"]]
    assert set(forced)==({acquired} if len(surviving)>1 else {acquired,*surviving})
    return dict(symmetries_before_first_loss=len(initial_symmetries),
                survivor_permutations=len(stabilizers),cuts=results,
                invariant_occupied_losses=forced)


def opening(case):
    ref, errors = run(case)
    assert not errors
    nodes = ref["nodes"]
    initial = ref["nested_path"][0]
    v, B, C = entry(ref)
    h, k = len(B), len(initial[0])
    rows, cases = Counter(), []
    by_order = {}
    for bs, cs in product(permutations(sorted(B)), permutations(sorted(C))):
        enc = {z:z for z in range(k)}
        enc.update(zip(sorted(B), bs))
        enc.update(zip(sorted(C), cs))
        inv = {b:a for a,b in enc.items()}
        trial = encode(case, enc)
        record, calls, errors = observed(trial)
        assert not errors and nodes == record["nodes"]
        start = record["nested_path"][0]
        sites = {i:i for i in range(len(nodes))}
        for parent in nodes[0]:
            for tip in nodes[parent]:
                sites[tip], = [t for t in nodes[parent] if [inv[z] for z in start[t]] == initial[tip]]
        def decode(frame):
            return [sorted(inv[z] for z in frame[sites[t]]) for t in range(len(nodes))]
        assert decode(start) == initial
        assert [sorted(inv[z] for z in row) for row in record["path"][-1]] == case["identity"][3]["target"]
        first, second = calls[:2]
        assert (first["child"], second["child"], first["edge"], second["edge"]) == (v,v,2,3)
        b, c = inv[first["x"]], inv[first["y"]]
        next_b, next_c = inv[second["x"]], inv[second["y"]]
        active = {inv[z] for z in second["active"]}
        expected = (B-{b}) | {c}
        assert b in B and next_b in B-{b} and {c,next_c} == C and active == expected
        assert sorted(expected) in case["identity"][3]["target"]
        tips = [next(t for t in nodes[v] if sites[t]==call["tip"]) for call in (first,second)]
        assert [initial[t] for t in tips] == [[b],[next_b]]
        bounds = record["facts"]["parent_boundaries"]
        before, after = [decode(record["nested_path"][bounds[i]]) for i in (3,4)]
        assert set(before[v])-active == {next_c}
        by_order[bs,cs] = (before,after,tips,b,next_b,c,next_c)
        rows[tuple(sorted(active))] += 1
        cases.append(dict(B_codes=bs,C_codes=cs,first_write=[tips[0],b,c],active_read=sorted(active),
                          parent_before=before[v],second_write=[tips[1],next_b,next_c]))
    paired = 0
    for bs in permutations(sorted(B)):
        a, d = [by_order[bs,cs] for cs in permutations(sorted(C))]
        assert a[2:5] == d[2:5] and a[5:] == tuple(reversed(d[5:]))
        assert [i for i,(s,t) in enumerate(zip(a[0],d[0])) if s!=t] == [a[2][0]]
        assert all(a[1][p] == d[1][p] and a[0][p] == d[0][p] for p in nodes[0])
        paired += 1
    assert len(rows) == 2*h
    return dict(width=h, presentations=len(cases), matched_comparisons=paired, distinct_active_rows=len(rows),
                row_multiplicities=sorted(rows.values()), calls=cases,
                legal_choice_control=local_choices(ref,3,k,v))


def rotation(case, shift, reflect):
    _, p, roots, _ = case["identity"]
    trial = guard_case(p["h"],4,len(roots),shift,reflect,"M9")
    out, calls, errors = observed(trial)
    if errors:
        return dict(shift=shift,reflect=reflect,errors=errors)
    v, B, C = entry(out)
    fine, bounds, nodes = out["nested_path"], out["facts"]["parent_boundaries"], out["nodes"]
    tips = nodes[v]
    focal = [c for c in calls if c["child"] == v]
    by_edge = {c["edge"]:c for c in focal}
    peak, seen = 0, set()
    for boundary in bounds:
        holdings = [fine[boundary][t] for t in tips]
        roles = [z for row in holdings for z in row]
        assert all(len(row)==1 for row in holdings) and len(set(roles))==len(tips)
        live = {(t,z) for t, row in zip(tips,holdings) for z in row if z in C}
        seen.update(live)
        peak = max(peak,len(live))
    # Require the original opening pattern at the focal parent, regardless of its global offset.
    first = focal[:2]
    opening_pattern = (len(first)==2 and {c["y"] for c in first}==C and
                       len({c["x"] for c in first} & B)==2)
    uses = []
    if opening_pattern:
        for born in first:
            e, tip, c = born["edge"], born["tip"], born["y"]
            assert fine[0][tip]==[born["x"]]
            future_loss = next((i for i in range(e+1,len(bounds)-1)
                              if c in fine[bounds[i]][v] and c not in fine[bounds[i+1]][v]),None)
            stop = future_loss if future_loss is not None else len(bounds)-1
            assert all(c in f[tip] for f in fine[bounds[e+1]:bounds[stop]+1])
            if future_loss is not None:
                used = by_edge[future_loss]
                assert (used["tip"],used["x"]) == (tip,c) and used["y"] != c
            else:
                assert c in fine[-1][tip]
            absent = c not in out["path"][-1][nodes[0].index(v)]
            assert not absent or future_loss is not None
            uses.append(dict(birth=e,tip=tip,label=c,first_parent_loss=future_loss,
                             absent_at_target=absent,successor=by_edge[future_loss]["y"] if future_loss is not None else None))
    return dict(shift=shift,reflect=reflect,verified=True,opening=opening_pattern,uses=uses,
                peak_active_cells=peak,distinct_cells_seen=len(seen))


def main():
    output = []
    for case in m9(None):
        if case["identity"][1]["q"]!=4:
            continue
        h = case["identity"][1]["h"]
        size = len(case["identity"][2])
        rotations = [rotation(case,s,r) for r in (0,1) for s in range(size)]
        output.append(dict(h=h,opening=opening(case),rotations=rotations))
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
