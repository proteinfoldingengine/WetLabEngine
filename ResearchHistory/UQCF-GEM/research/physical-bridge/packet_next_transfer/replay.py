"""Observe the next primitive gains inside an unmodified single M1 packet."""
import argparse
from collections import Counter
import hashlib
from itertools import combinations, permutations, product
import json
from pathlib import Path
import sys

LABELS = (0, 1, 2, 3)
MARKS = ("none", "A", "B", "AB")
ASSIGNMENTS = tuple(combinations(range(3, 8), 2))


def ensure(condition, reason):
    if not condition:
        raise ValueError(reason)


def checksum(value):
    data = json.dumps(value, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(data).hexdigest()


def preparation(child, a, marks, labels):
    b = 7 if a == 5 else 5
    masks = [15, 10, 15, 8, 8, 8, 1, 8]
    masks[child] = 10
    masks[a] = 8 | (2 if "A" in marks else 0)
    masks[b] = 4 | (2 if "B" in marks else 0)
    return [[labels[k] for k in LABELS if mask & (1 << k)] for mask in masks]


def inspect_pass(produce, model, case, impose_loss, labels):
    outgoing = case["identity"][3][0]
    packet_entries = 0
    cut_index = None
    attempts = []
    packet_frame = None
    unobserved = produce(case) if not impose_loss else None

    def watch(frame, event, unused):
        nonlocal packet_entries, packet_frame, cut_index
        if frame.f_code is model.Path.packet.__code__:
            if event == "call":
                packet_entries += 1
                packet_frame = frame
            elif event == "return":
                packet_frame = None
        if frame.f_code is not model.Path.toggle.__code__ or frame.f_back is not packet_frame:
            return
        args = frame.f_locals
        if event == "call":
            attempts.append((args["i"], args["x"], args["add"]))
        if (event == "return" and impose_loss and cut_index is None
                and (args["i"], args["x"], args["add"]) == (1, outgoing, True)):
            route = args["self"]
            ensure(outgoing not in route.vertices[-2][1] and outgoing in route.last[1], "loss boundary")
            route.toggle(1, outgoing, False)
            cut_index = len(route.vertices) - 1

    sys.setprofile(watch)
    try:
        record = produce(case)
    finally:
        sys.setprofile(None)
    ensure(packet_entries == 1 and packet_frame is None, "single packet did not return once")
    ensure(impose_loss == (cut_index is not None), "unexpected loss count")
    if unobserved is not None:
        ensure(record == unobserved, "observer changed the ordinary certificate")
    inverse = {x: k for k, x in enumerate(labels)}
    vertices = [[sum(1 << inverse[x] for x in row) for row in vertex] for vertex in record["path"]]
    return vertices, cut_index, [[i, inverse[x], add] for i, x, add in attempts]


def compatible(vertex, left):
    if not all(vertex) or vertex[0] != 15:
        return False
    parents = [0, 0, *(1 if i in left else 2 for i in range(3, 8))]
    return all(vertex[c] & ~vertex[p] == 0 for c, p in enumerate(parents, 1))


def delta(before, after):
    edits = [[i, x, bool(new & (1 << x))] for i, (old, new) in enumerate(zip(before, after))
             for x in LABELS if (old ^ new) & (1 << x)]
    ensure(len(edits) == 1, "vertex difference is not primitive")
    return edits[0]


def score(vertices, cut, child, a, marks):
    b = 7 if a == 5 else 5
    lefts = list(ASSIGNMENTS)
    histories = []
    for vertex in vertices:
        lefts = [pair for pair in lefts if compatible(vertex, pair)]
        histories.append(lefts)
    moves = [delta(s, t) for s, t in zip(vertices, vertices[1:])]
    boundary, = [i for i, edit in enumerate(moves, start=1) if edit == [child, 0, True]]
    if cut is not None:
        ensure(cut < boundary and moves[cut - 1] == [1, 0, False], "loss is outside the intended window")
    at_child = histories[boundary]
    suffix = moves[boundary:]
    eligible = sorted(site for name, site in (("A", a), ("B", b)) if name in marks)
    scan = [[site, 0, True] for site in eligible]
    allowed = eligible if cut is None else ([b] if "B" in marks else [])
    predicted = [[site, 0, True] for site in allowed]
    parents_present = [bool(vertices[boundary][p] & 1) for p in (1, 2)]
    if cut is None:
        prepared = len(at_child) == 3 and parents_present == [True, True]
    else:
        prepared = (len(at_child) == 1 and a in at_child[0] and b not in at_child[0]
                    and parents_present == [False, True])
    last_snapshot = [pair for pair in ASSIGNMENTS if compatible(vertices[-1], pair)]
    return {
        "maps_for_final_snapshot_alone": last_snapshot, "child_vertex": boundary, "moves_after_child": suffix, "maps_through_vertices": histories,
        "preparation_matches": prepared, "scan_matches": scan == suffix,
        "parent_delivery_matches": predicted == suffix,
        "first_parent_prediction_matches": predicted[:1] == suffix[:1],
        "gain_at_unsupported_A": cut is not None and [a, 0, True] in suffix,
    }


def main(archive, prior):
    sys.path.insert(0, str(archive.resolve()))
    import mechanisms
    import model

    prior_cases = json.loads(prior.read_bytes())["cases"]
    counters = Counter()
    digest_by_permutation = {}
    canonical = {}
    exceptions = []
    for labels in permutations(LABELS):
        group = {}
        for child, a, marks in product((3, 4), (5, 7), MARKS):
            rows = preparation(child, a, marks, labels)
            case = {"identity": ["M1", {"kind": "packet", "q": 4}, rows, list(labels[:2])]}
            pair = {}
            for arm in ("ordinary", "loss"):
                vertices, cut, attempts = inspect_pass(mechanisms.produce, model, case, arm == "loss", labels)
                results = score(vertices, cut, child, a, marks)
                key = f"child{child}_A{a}_{marks}_{arm}"
                group[key] = dict(vertices=vertices, cut=cut, attempts=attempts, **results)
                pair[arm] = results["moves_after_child"]
                counters[arm + "_runs"] += 1
                counters["prepared"] += results["preparation_matches"]
                counters["scan_matches"] += results["scan_matches"]
                if arm == "loss":
                    for field in ("parent_delivery_matches", "first_parent_prediction_matches", "gain_at_unsupported_A"):
                        counters[marks + "_" + field] += results[field]
                    counters[marks + "_zero_maps_at_end"] += not results["maps_through_vertices"][-1]
                    counters[marks + "_zero_final_snapshot_maps"] += not results["maps_for_final_snapshot_alone"]
                if a == 5 and marks == "none":
                    old = prior_cases[f"paired_child_{child}"][arm]
                    counters["exact_prior_paths_matched"] += (old["vertices"] == vertices and
                            old["cut"] == cut and old["packet_attempts"] == attempts)
                if labels == LABELS:
                    canonical[key] = group[key]
            counters["suffix_pairs"] += 1
            counters["identical_suffix_pairs"] += pair["ordinary"] == pair["loss"]
        digest_by_permutation["".join(map(str, labels))] = checksum(group)
        if group != canonical:
            exceptions.append({"labels": labels, "differing_cases": {k: v for k,v in group.items() if v != canonical[k]}})
    print(json.dumps({"counts": dict(counters), "canonical_cases": canonical,
                      "normalized_digest_by_relabeling": digest_by_permutation,
                      "relabeling_exceptions": exceptions}, sort_keys=True, indent=1))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("prior", type=Path)
    args = parser.parse_args()
    main(args.archive, args.prior)
