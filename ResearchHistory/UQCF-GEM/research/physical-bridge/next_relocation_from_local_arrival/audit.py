"""Compare local forecasts with complete stock-produced, stock-verified paths."""
import argparse
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
import json
from pathlib import Path
from random import Random
import sys

from arrival import first_arrival, forecast, incident_pairs

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "one_label_cycle_readout"))
from replay import m5, produce, record, verify_record
from model import Path as StockPath, plain
from universe import case as make_case, core, parts


def triples(rows):
    return frozenset(frozenset(row) for row in rows if len(row) == 3)


def serial(supports):
    return sorted(sorted(t) for t in supports)


def observe(path, observer):
    start = incident_pairs(path[0], observer)
    seen = set().union(*start, {observer})
    prediction = None
    for i, rows in enumerate(path):
        pairs = incident_pairs(rows, observer)
        seen.update(set().union(*pairs))
        if prediction is None:
            migrants = first_arrival(start, pairs)
            if migrants:
                prediction = (i, migrants)
    if prediction is None:
        raise AssertionError("no arrival")
    return start, prediction, seen


def verify_effect(path, handoff, end, prediction):
    losses, gains, remote = prediction
    before, after = triples(path[handoff]), triples(path[end])
    if losses != before - after or gains != after - before:
        return False
    remote_indices = [i for i, r in enumerate(path[0]) if frozenset(r) in remote]
    return (len(remote_indices) == len(remote)
            and all(all(frame[i] == path[0][i] for frame in path[:handoff + 1])
                    and path[end][i] != path[0][i] for i in remote_indices))


def check_run(document, to_common):
    moves = document["facts"]["balancing"]
    first, second = moves[:2]
    assert (first["source"], first["destination"], second["source"], second["destination"]) == (2, 0, 1, 2)
    # Translate to shared physical names before constructing any local inputs.
    path = [[[to_common[v] for v in r] for r in frame]
            for frame in document["path"][:second["end"] + 1]]
    at, end = first["end"], second["end"]
    observer = to_common[0]
    initial, (early, migrants), seen = observe(path[:at + 1], observer)
    assert 0 < early < at
    assert migrants == (to_common[first["label"]], to_common[second["label"]])
    known = forecast(observer, initial, migrants, to_common)
    assert known == forecast(observer, initial, migrants, seen)
    assert verify_effect(path, at, end, known)
    return early, at, end, migrants, known, incident_pairs(path[at], observer)


def encodings(b, c, held_out):
    if not held_out:
        return [(0, *u, *v) for u, v in product(permutations(b), permutations(c))]
    selected = []
    for seed in range(12):
        rng = Random(seed)
        u, v = list(b), list(c)
        rng.shuffle(u)
        rng.shuffle(v)
        selected.append((0, *u, *v))
    assert len(set(selected)) == 12
    return selected


def census(spec, physical_rows, held_out):
    _, b, c = spec["sizes"]
    slots = list(range(len(physical_rows)))
    shuffled = slots.copy()
    Random(181).shuffle(shuffled)
    orders = {"original": slots, "reversed": slots[::-1], "shuffle181": shuffled}
    family = encodings(range(1, b + 1), range(b + 1, b + c + 1), held_out)
    outputs = {}
    at_boundary = defaultdict(set)
    for name, indices in orders.items():
        counts, timings, pairs = Counter(), [], Counter()
        for to_common in family:
            to_stock = {v: i for i, v in enumerate(to_common)}
            rows = [sorted(to_stock[v] for v in physical_rows[i]) for i in indices]
            case = {"identity": ["M5", spec, rows, {}]}
            doc = produce(case)
            errors = verify_record(case, doc)
            counts[tuple(errors)] += 1
            early, at, end, migrants, effects, boundary = check_run(doc, to_common)
            timings.append((early, at - early, end - at))
            pairs[migrants] += 1
            at_boundary[migrants[0], boundary].add(migrants[1])
        outputs[name] = {
            "runs": len(family), "stock_verifier_verdicts":
                [{"errors": list(err), "runs": count} for err, count in sorted(counts.items())],
            "arrival_frame_range": [min(t[0] for t in timings), max(t[0] for t in timings)],
            "edits_before_handoff_range": [min(t[1] for t in timings), max(t[1] for t in timings)],
            "distinct_migrant_pairs": len(pairs),
            "lost_gained_untouched_counts": list(map(len, effects))}
        assert counts == {(): len(family)}, outputs[name]
    if not held_out:
        assert len(at_boundary) == c and all(len(values) == b for values in at_boundary.values())
    return {"row_orders": outputs, "seconds_per_fixed_first_migrant_and_snapshot":
            {str(x): sorted(ys) for (x, _), ys in sorted(at_boundary.items(), key=lambda v: v[0][0])}}


def controls(doc):
    _, spec, rows, _ = doc["identity"]
    names = tuple(range(spec["k"]))
    early, at, end, migrants, effects, _ = check_run(doc, names)
    path = doc["path"]
    loss, gain, remote = effects
    wrong = forecast(0, incident_pairs(rows, 0), (migrants[0], 2), names)
    assert not verify_effect(path, at, end, wrong)
    assert not verify_effect(path, at, end, (loss - {min(loss, key=lambda s: sorted(s))}, gain, remote))
    solo_case = next(c for c in m5({}) if c["identity"] ==
                     ["M5", dict(spec, kind="relocate"), rows, [2, 0]])
    solo = produce(solo_case)
    assert verify_record(solo_case, solo) == [] and solo["path"] == path[:at + 1]
    assert observe(solo["path"], 0)[1] == (early, migrants)
    # Flip just the first two deliveries. Use stock primitives, then pad the same surplus slots.
    first, second = doc["facts"]["balancing"][:2]
    material = list(first["new_star"])
    material[0], material[1] = material[1], material[0]
    altered = StockPath(rows)
    for pos, slot in enumerate(first["slots"]):
        altered.replace(slot, material[pos] if pos < len(material) else names)
    alt_path = [plain(f) for f in altered.vertices]
    assert Counter(map(tuple, alt_path[-1])) == Counter(map(tuple, path[at]))
    assert all(sum(len(set(a) ^ set(b)) for a, b in zip(f, g)) == 1
               for f, g in zip(alt_path, alt_path[1:]))
    assert all(min(map(len, f)) >= 3 for f in alt_path)
    # Directly enumerate hitting sets on this small control rather than trusting a stock receipt.
    def cover_size(frame):
        for k in range(len(names) + 1):
            if any(all(set(s).intersection(row) for row in frame) for s in combinations(names, k)):
                return k
        raise ValueError("empty row")
    covers = [cover_size(f) for f in alt_path]
    assert max(covers) <= spec["q"]
    alt_migrants = observe(alt_path, 0)[1][1]
    assert alt_migrants == (migrants[0], 2) and second["label"] == 1
    return {
        "archived_run": {"record": 2063662, "arrival_frame": early, "handoff_frame": at,
                         "second_completion": end, "migrants": list(migrants),
                         "lost": serial(loss), "gained": serial(gain),
                         "previously_untouched_losses": serial(remote)},
        "standalone": {"identical_global_prefix_frames": len(solo["path"]),
                       "same_local_prediction": list(migrants), "second_relocation_executed": False},
        "counterfactual_swapped_deliveries": {"local_prediction": list(alt_migrants),
                    "unchanged_stock_second_migrant_from_groups": second["label"],
                    "same_handoff_row_multiset": True, "min_floor": min(len(r) for f in alt_path for r in f),
                    "cover_range": [min(covers), max(covers)]},
        "corrupt_forecasts_rejected": ["wrong_migrant", "one_lost_triple_omitted"]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("suite", choices=("original", "primary", "heldout"))
    suite = parser.parse_args().suite
    original = record()
    if suite == "original":
        result = controls(original)
    elif suite == "primary":
        _, spec, rows, _ = original["identity"]
        result = census(spec, rows, False)
    else:
        sizes = [1, 5, 4]
        rows = core(parts(sizes), 3, True)
        case = make_case("M5", "balance", 10, [3] * len(rows), 7, rows, {},
                         form="cyclic", h=3, sizes=sizes, extras="P", d=0)
        result = census(case["identity"][1], rows, True)
    print(json.dumps(result, indent=2, sort_keys=True))
