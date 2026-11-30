"""Recover a completed transfer from supports incident to one receiving-block label."""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
from random import Random
import sys

from audit import StockPath, core, encodings, make_case, m5, parts, plain, produce, record, verify_record


def local_edges(rows, observer):
    return {frozenset(v for v in row if v != observer)
            for row in rows if observer in row and len(row) == 3}


def donor_component(edges):
    vertices = set().union(*edges)
    adjacency = {v: set() for v in vertices}
    for edge in edges:
        u, v = edge
        adjacency[u].add(v)
        adjacency[v].add(u)
    candidates = set()
    for v in vertices:
        block = frozenset(adjacency[v] | {v})
        if len(block) >= 2 and all(adjacency[u] == block - {u} for u in block):
            candidates.add(block)
    if len(candidates) != 1:
        raise ValueError("receiver has no unique nontrivial complete component")
    return candidates.pop()


def read_change(before, after):
    donors = donor_component(before)
    missing = {e for e in before - after if e <= donors}
    if not missing:
        return donors, None
    centers = set.intersection(*(set(e) for e in missing))
    if len(centers) != 1:
        raise ValueError("lost pairs do not determine one center")
    y, = centers
    if missing != {frozenset((y, u)) for u in donors - {y}}:
        raise ValueError("lost pairs are an incomplete star")
    return donors, y


def collect(held_out):
    baseline = record()
    if held_out:
        sizes = [1, 5, 4]
        physical_rows = core(parts(sizes), 3, True)
        spec = make_case("M5", "balance", sum(sizes), [3] * len(physical_rows), 7,
                         physical_rows, {}, form="cyclic", h=3, sizes=sizes, extras="P", d=0)["identity"][1]
    else:
        _, spec, physical_rows, _ = baseline["identity"]
    _, b, c = spec["sizes"]
    B, C = set(range(1, b + 1)), set(range(b + 1, b + c + 1))
    orders = list(range(len(physical_rows)))
    shuffled = orders.copy()
    Random(181).shuffle(shuffled)
    tally = Counter()
    for order in (orders, list(reversed(orders)), shuffled):
        for names in encodings(sorted(B), sorted(C), held_out):
            idx = {v: i for i, v in enumerate(names)}
            rows = [sorted(idx[v] for v in physical_rows[i]) for i in order]
            case = {"identity": ["M5", spec, rows, {}]}
            doc = produce(case)
            assert verify_record(case, doc) == []
            first, second = doc["facts"]["balancing"][:2]
            for z in C - {names[first["label"]]}:
                def projected(stage):
                    return local_edges([[names[j] for j in row] for row in doc["path"][stage]], z)
                before, after = projected(first["end"]), projected(second["end"])
                assert read_change(before, after) == (B, names[second["label"]])
                tally["completed_receiver_readouts"] += 1
            tally["stock_verified_presentations"] += 1
    return dict(tally)


def minimum_probes(n):
    # Brute force by observed distinct bit strings, independent of the graph criterion.
    B = tuple(range(n))
    pairs = list(combinations(B, 2))
    detector = decoder = None
    for k in range(len(pairs) + 1):
        for chosen in combinations(pairs, k):
            codes = {tuple(v in edge for edge in chosen) for v in B}
            if any((False,) * k == code for code in codes):
                continue
            if detector is None:
                detector = k
            if len(codes) == n and decoder is None:
                decoder = k
        # Enumerate every edge subset, including oversized probes.
    assert detector == (n + 1) // 2 and decoder == n - n // 3
    return {"tested_edge_subsets": 1 << len(pairs), "detect": detector, "identify_including_stop": decoder}


def controls():
    doc = record()
    _, spec, rows, _ = doc["identity"]
    m, n = doc["facts"]["balancing"][:2]
    solo_case = next(case for case in m5({}) if case["identity"] ==
                     ["M5", dict(spec, kind="relocate"), rows, [2, 0]])
    solo = produce(solo_case)
    assert verify_record(solo_case, solo) == []
    assert solo["path"] == doc["path"][:m["end"] + 1]
    B = frozenset(range(1, 5))
    # Directly rebuild each independently scored alternative schedule from original targets.
    schedules = json.loads((Path(__file__).parent / "orders.json").read_text())["witnesses"]
    stop_reads = 0
    alt_reads = 0
    for z in (6, 7):
        before = local_edges(doc["path"][m["end"]], z)
        after = local_edges(doc["path"][n["end"]], z)
        assert read_change(before, local_edges(solo["path"][-1], z)) == (B, None)
        stop_reads += 1
        for witness in schedules:
            alt = StockPath(rows)
            targets = dict(zip(m["slots"], m["new_star"] + [list(range(8))] *
                               (len(m["slots"]) - len(m["new_star"]))))
            for s in witness["storage_slots_in_order"]:
                alt.replace(s, targets[s])
            assert plain(alt.last) == doc["path"][m["end"]]
            assert read_change(local_edges(plain(alt.last), z), after) == (B, 1)
            alt_reads += 1
        assert read_change(before, after) != (B, 2)
        try:
            read_change(before, after | {frozenset({1, 2})})
        except ValueError as error:
            assert str(error) == "lost pairs are an incomplete star"
        else:
            raise AssertionError("incomplete star accepted")
    # Two disjoint probes detect every four-donor transfer but identify neither endpoint of a pair.
    probes = ((1, 2), (3, 4))
    code = lambda v: tuple(v in e for e in probes)
    assert code(1) == code(2) and code(3) == code(4) and code(1) != code(None)
    return {"standalone_receiver_readouts": stop_reads, "alternative_order_receiver_readouts": alt_reads,
            "rejecting_controls": ["wrong_migrant", "incomplete_star", "two_probe_identification_collision"],
            "minimum_probes": {n: minimum_probes(n) for n in range(3, 7)}}


if __name__ == "__main__":
    suite, = sys.argv[1:]
    if suite == "controls":
        result = controls()
    elif suite in {"primary", "heldout"}:
        result = collect(suite == "heldout")
    else:
        raise ValueError(suite)
    print(json.dumps(result, indent=2, sort_keys=True))
