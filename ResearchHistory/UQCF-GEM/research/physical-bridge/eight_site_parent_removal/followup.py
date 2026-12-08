"""Test stored paths, live packet execution, and one explicitly imposed intervention."""
import json
import sys
from hashlib import sha256
from collections import Counter
from itertools import permutations

import trace as prior
import verifier

model = prior.model
VERIFIER_DIGEST = "19f3cb383e3976a72285ad30a0cd5a52a74b4b7f2e9a86653a2f8ecfbaaac150"
assert sha256((prior.ARCHIVE / "verifier.py").read_bytes()).hexdigest() == VERIFIER_DIGEST


def orders():
    for suffix in permutations(range(1, 8)):
        order = (0,) + suffix
        if all(order.index(prior.PARENTS[s]) < order.index(s) for s in suffix):
            yield order


def run_layers(rows, target, profile=False):
    calls = Counter()
    packet_pairs = []
    def observe(frame, event, _):
        if event != "call":
            return
        code = frame.f_code
        if code == model.Path.packet.__code__:
            packet_pairs.append([frame.f_back.f_code.co_name, frame.f_locals["x"], frame.f_locals["y"]])
        elif code in {prior.engine.atomic.__code__, *(h.__code__ for h in
                      (prior.hulls["view_hull"], prior.hulls["support_hull"]))}:
            calls[code.co_name] += 1
        elif code == model.Path.toggle.__code__ and not frame.f_locals["add"]:
            calls["deletion_requested_by_" + frame.f_back.f_code.co_name] += 1
    case = verifier.item("M1", "layers", 4, [1]*len(rows), target, rows, {"peak": 4})
    old = sys.getprofile()
    try:
        if profile:
            sys.setprofile(observe)
        record = prior.mechanisms.produce(case)
    finally:
        if profile:
            sys.setprofile(old)
    if profile:
        assert record == prior.mechanisms.produce(case)
        if target < 4:
            assert packet_pairs[0] == ["packet_family", 0, 1]
        assert all(k == "deletion_requested_by_join" for k in calls)
    assert verifier.verify_record(case, record) == []
    return record, {"packet_calls": packet_pairs, "removal_calls": dict(calls)}


def palette(masks):
    return [[k for k in range(4) if mask & (1 << k)] for mask in masks]


def rooted(v, p):
    return v[0] == 15 and all(v) and all(not (v[i] & ~v[p[i]]) for i in range(1, 8))


def present(start, child, order, summary, intervention, profiles, by_order):
    p = tuple(-1 if s == 0 else order.index(prior.PARENTS[s]) for s in order)
    site, kid = order.index(1), order.index(child)
    initial = tuple(start[s] for s in order)
    frames = prior.packet(initial)
    windows = {}
    for idx, v in enumerate(frames):
        corrected = prior.hull(v, p)
        if corrected == v:
            continue
        assert prior.diff(v, corrected) == [[site, 0, "drop"]]
        windows[v] = corrected
        # The original loop takes a snapshot of marker memberships at entry.
        # Both controls resume after the exact same last processed row.
        last_write = prior.diff(frames[idx-1], v)[0][0]
        for prune, saved in [(False, v), (True, corrected)]:
            route = model.Path(palette(saved))
            for i in range(last_write + 1, len(initial)):
                if initial[i] & 2:
                    route.toggle(i, 0, True)
            resumed = [prior.masks(r) for r in route.vertices]
            if prune:
                expected = list(frames[-1])
                expected[site] &= ~1
                assert resumed[-1] == tuple(expected)
                assert not rooted(resumed[-1], p)
                assert all(rooted(r, p) == (not (r[kid] & 1)) for r in resumed)
                try:
                    prior.engine.view(p, prior.views(resumed[-1])[0])
                except ValueError as exc:
                    assert str(exc) == "ancestor"
                else:
                    raise AssertionError("orphan accepted")
                intervention["inserted_prune_windows_with_orphan"] += 1
            else:
                assert resumed == frames[idx:] and all(rooted(r,p) for r in resumed)
                intervention["unmodified_suffix_windows_rooted"] += 1
    assert windows and prior.hull(frames[-1], p) == frames[-1]
    intervention["fixed_pair_presentations"] += 1
    initial_cover = model.cover(palette(initial))
    parent_index = next(j for j in range(1,len(frames)) if
                        prior.diff(frames[j-1],frames[j]) == [[site,0,"add"]])
    assert model.cover(palette(frames[parent_index-1])) == model.cover(palette(frames[parent_index]))
    assert initial_cover == (0,1,2,3)
    for target, counts in summary.items():
        record, profile = run_layers(palette(initial), target, tuple(range(8)) == order)
        if tuple(range(8)) == order:
            profiles[f"child{child}_q{target}"] = profile
        raw = [prior.masks(v) for v in record["facts"]["original_path"]]
        final = [prior.masks(v) for v in record["path"]]
        counts["runs"] += 1
        if target < 4:
            # The reversed first packet must terminate at the common starting
            # state immediately before the reverse leg's first change.
            hinge = raw.index(initial)
            assert raw[hinge-len(frames)+1:hinge+1] == list(reversed(frames))
            counts["raw_histories_with_reversed_forward_window"] += 1
        else:
            assert raw == final == [initial]
        for name, path in [("raw",raw), ("returned",final)]:
            exact = legal = child_supported = drops = 0
            for a,b in zip(path,path[1:]):
                if not (a[site] & 1 and not b[site] & 1):
                    continue
                assert prior.diff(a,b) == [[site,0,"drop"]]
                drops += 1
                exact += (windows.get(a) == b)
                legal += (rooted(a,p) and rooted(b,p) and prior.hull(a,p) == b)
                child_supported += bool(a[kid] & 1)
            counts[name+"_parent_deletions"] += drops
            counts[name+"_parent_deletions_with_child_still_holding"] += child_supported
            counts[name+"_histories_exact_forward_window_deletion"] += bool(exact)
            counts[name+"_rooted_hull_matched_deletions"] += legal
            counts[name+"_histories_rooted_hull_matched_deletion"] += bool(legal)
            counts[name+"_histories_all_frames_rooted"] += all(rooted(v,p) for v in path)
            if name == "returned" and target == 3:
                by_order[(order.index(5) < site, bool(exact))] += 1


def matched_control(order):
    """Follow the exact deletion into the stock caller in two adjacent numberings."""
    normalized = tuple(prior.BASE[s] for s in order)
    site = order.index(1)
    p = tuple(-1 if s == 0 else order.index(prior.PARENTS[s]) for s in order)
    windows = {v:prior.hull(v,p) for v in prior.packet(normalized) if prior.hull(v,p) != v}
    hits = []
    def physical(v):
        return [v[order.index(s)] for s in range(8)]
    def observe(frame,event,_):
        if event != "call" or frame.f_code != model.Path.toggle.__code__:
            return
        loc = frame.f_locals
        if loc["i"] != site or loc["x"] != 0 or loc["add"]:
            return
        before = prior.masks(loc["self"].last)
        if before not in windows:
            return
        names = []
        f = frame
        while f and f.f_code.co_name != "produce":
            names.append(f.f_code.co_name)
            f = f.f_back
        hits.append({"before": physical(before), "after": physical(windows[before]),
                     "call_stack": names})
    old = sys.getprofile()
    try:
        sys.setprofile(observe)
        record,_ = run_layers(palette(normalized),3)
    finally:
        sys.setprofile(old)
    assert all(hit["call_stack"] == ["toggle","join","clip","packet_family"] for hit in hits)
    final = [prior.masks(v) for v in record["path"]]
    edges = [i for i,(a,b) in enumerate(zip(final,final[1:])) if windows.get(a) == b]
    assert len(hits) == len(edges)
    return {"numbering":order, "returned_exact_edge_indices":edges, "actual_calls":hits,
            "returned_path_in_original_sites": [physical(v) for v in final]}


def main():
    summary = {t: Counter() for t in range(1,5)}
    profiles, intervention, by_order = {}, Counter(), Counter()
    for child in (4,3):
        start = list(prior.BASE)
        if child == 3:
            start[3],start[4] = start[4],start[3]
        for order in orders():
            present(start, child, order, summary, intervention, profiles, by_order)
    assert all(row["runs"] == 840 for row in summary.values())
    pair = [matched_control(o) for o in [(0,2,5,1,3,4,6,7),(0,2,1,5,3,4,6,7)]]
    assert [len(arm["actual_calls"]) for arm in pair] == [1,0]
    assert [pair[0]["returned_path_in_original_sites"][i] for i in (0,-1)] == [
            pair[1]["returned_path_in_original_sites"][i] for i in (0,-1)]
    print(json.dumps({"archived_sha256": {**prior.HASHES,"verifier.py":VERIFIER_DIGEST},
                      "by_target":summary, "adjacent_numbering_control":pair,
                      "q3_order_counts":[{"offsite_precedes_parent":offsite,
                      "returned_exact_deletion":exact,"runs":count}
                      for (offsite,exact),count in sorted(by_order.items())],
                      "intervention":intervention, "canonical_profiles":profiles},
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
