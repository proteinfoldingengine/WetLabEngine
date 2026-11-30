"""Run stock M5 cases; score the receiver monitor separately from the producer."""
import argparse
from collections import Counter, defaultdict
import hashlib
from itertools import combinations, product
import json
from pathlib import Path
from random import Random
import sys

from receiver import Monitor, forward, generate_core, get_unique, incident, onward, strict_arcs

HERE = Path(__file__).resolve().parent
STOCK = HERE.parents[2] / "demos" / "v16.54-parent-support-connectivity"
sys.path.insert(0, str(STOCK))
from mechanisms import produce, relocate
from model import Path as StockPath, plain
from universe import case as make_case, core, m5, parts
from verifier import verify_record


def shifted(seq, n):
    return seq[n:] + seq[:n]


def serial(groups):
    return [sorted(g) for g in groups]


def fingerprint(supports):
    return hashlib.sha256(json.dumps(sorted(sorted(g) for g in supports),
                                     separators=(",", ":")).encode()).hexdigest()


def support(rows):
    return frozenset(frozenset(r) for r in rows if len(r) == 3)


def predicate_core(groups):
    owner = {v: i for i, g in enumerate(groups) for v in g}
    out = set()
    for triple in combinations(owner, 3):
        counts = [sum(owner[v] == i for v in triple) for i in range(3)]
        if 3 in counts or any(counts[i] == 2 and counts[(i + 1) % 3] == 1 for i in range(3)):
            out.add(frozenset(triple))
    return frozenset(out)


def check_archive(case):
    raw = (HERE.parent / "archived_generated_balance" / "original-143.json").read_bytes()
    assert hashlib.sha256(raw).hexdigest() == "13a954e573fbd21fac158163827069d766cf3a014a78a2b20c99debb324587fd"
    doc = json.loads(raw)
    assert case["identity"] == doc["identity"] and produce(case) == doc
    assert not verify_record(case, doc)


def first_signal(local_history, anchor):
    observer = Monitor(anchor, local_history[0])
    for i, local in enumerate(local_history):
        chosen = observer.accept(local)
        if chosen is not None:
            return observer.capacities, i, chosen
    return observer.capacities, None, None


def score(case, names, B, C, k, tally, timing, capacities, ranges):
    doc = produce(case)
    errors = verify_record(case, doc)
    assert not errors, errors
    steps = doc["facts"]["balancing"]
    m, n = steps[:2]
    assert set((names[m["label"]],)) <= C and names[n["label"]] in B
    x, y = names[m["label"]], names[n["label"]]
    third = steps[2] if len(steps) > 2 else None
    assert bool(third) == (k != 8)
    t = names[third["label"]] if third else None
    # Keep observer names independent of stock ordering; store only until the stock run returns.
    frames = [tuple(frozenset(names[v] for v in row) for row in frame) for frame in doc["path"]]
    mid, post = m["end"], n["end"]
    pre_core, post_core = support(frames[mid]), support(frames[post])
    assert pre_core == predicate_core(({0, x}, B, C - {x}))
    assert post_core == predicate_core(({0, x}, B - {y}, C - {x} | {y}))
    stock_leg = None
    if third:
        assert third["start"] == post and (third["source"], third["destination"]) == (m["source"], m["destination"])
        stock_leg = support(frames[third["end"]])
    resident_choice = None
    for z in sorted(C - {x}):
        local = [incident(frame, z) for frame in frames]
        before, after = get_unique(local[mid], z), get_unique(local[post], z)
        assert before == (C - {x}, frozenset({0, x}), frozenset(B))
        assert after == (C - {x} | {y}, frozenset({0, x}), B - {y})
        decision = onward(before, after)
        assert not onward(after, after) and bool(decision) == bool(third)
        if third:
            assert decision == (after[0], after[1], y)
            actual_core = predicate_core(forward(after, t))
            assert actual_core == stock_leg
            prediction = generate_core(forward(after, y))
            assert (prediction == stock_leg) == (t == y)
            at_target = frozenset(after[1] | {t})
            assert at_target not in post_core and at_target in stock_leg
            wrong = next(v for v in sorted(after[0]) if v != t)
            assert frozenset(after[1] | {wrong}) not in stock_leg
            tally["completed_destination_checks"] += 1
            resident_choice = min(after[0], key=names.index)
            assert resident_choice == t
            # Original slot table is a separate execution input. Rebuild only the worker's groups.
            if z == min(C - {x}):
                mapping = {v: i for i, v in enumerate(names)}
                local_groups = [{mapping[v] for v in group} for group in after]
                route = StockPath(doc["path"][post])
                relocate(route, local_groups, 0, 1, 3, True, k)
                assert [plain(f) for f in route.vertices] == doc["path"][post:third["end"] + 1]
                tally["exact_helper_leg_replays"] += 1
        cap, index, message = first_signal(local, z)
        capacities[tuple(cap)] += 1
        if index is None:
            timing["no_signal"] += 1
        else:
            timing[index - post] += 1
            if index == post:
                assert message == decision
        tally["resident_reads"] += 1
    tally["verified_runs"] += 1
    tally["stock_forwarded_arrival" if t == y else "stock_sent_resident" if t is not None else "no_third_relocation"] += 1
    ranges.append((mid, post, third["end"] - post if third else 0))
    physical = {"first": x, "incoming": y, "third": t, "before_arrival": fingerprint(pre_core),
                "after_arrival": fingerprint(post_core), "after_third": fingerprint(stock_leg) if stock_leg else None,
                "frames": [mid, post] + ([third["end"]] if third else []),
                "directed_width_gaps": [len(C) - 1 - 2, len(C) - 2]}
    return physical


def run(k):
    sizes = {8: (1, 4, 3), 9: (1, 4, 4), 10: (1, 5, 4)}[k]
    a, b, c = sizes
    A, B, C = tuple(range(a)), tuple(range(a, a + b)), tuple(range(a + b, k))
    rows = core(parts(sizes), 3, True)
    def build(widths, initial):
        return make_case("M5", "balance", k, [3] * len(rows), k - 3, initial, {},
                         form="cyclic", h=3, sizes=list(widths), extras="P", d=0)
    baseline = build(sizes, rows)
    if k != 10:
        registered = next(x for x in m5({}) if x["identity"] == baseline["identity"])
        assert registered == baseline
    if k == 8:
        check_archive(baseline)
    orders = {"original": list(range(len(rows))), "reversed": list(reversed(range(len(rows))))}
    if k != 10:
        order = orders["original"].copy()
        Random(181).shuffle(order)
        orders["shuffle181"] = order
    offsets = list(product(range(b), range(c))) if k != 10 else [(i, i) for i in range(4)]
    tally, timing, capacities, ranges = Counter(), Counter(), Counter(), []
    examples = []
    for name, order in orders.items():
        for ob, oc in offsets:
            compare = []
            for rot in range(3):
                physical_groups = shifted([A, shifted(B, ob), shifted(C, oc)], rot)
                names = sum(physical_groups, ())
                encode = {v: i for i, v in enumerate(names)}
                inp = [sorted(encode[v] for v in rows[i]) for i in order]
                case = build(list(map(len, physical_groups)), inp)
                shot = score(case, names, frozenset(B), frozenset(C), k, tally, timing, capacities, ranges)
                compare.append(shot)
                if name == "original" and ob == 0 and oc == 0:
                    examples.append(dict(rotation=rot, **shot))
            assert len({(r["before_arrival"], r["after_arrival"], r["first"], r["incoming"]) for r in compare}) == 1
            if k != 8:
                assert [r["third"] == r["incoming"] for r in compare] == [True, True, False]
                assert compare[0]["after_third"] == compare[1]["after_third"] != compare[2]["after_third"]
            tally["matched_rotation_triples"] += 1
    return {"initial_sizes": sizes, "registered_baseline": k < 10, "totals": dict(tally),
            "derived_capacity_sets": {str(k): v for k, v in sorted(capacities.items())},
            "first_online_signal_minus_second_completion":
                {str(k): v for k, v in sorted(timing.items(), key=lambda entry: str(entry[0]))},
            "third_primitive_leg_length_range": [min(x[2] for x in ranges), max(x[2] for x in ranges)],
            "original_order_matched_witnesses": examples}


if __name__ == "__main__":
    args = argparse.ArgumentParser()
    args.add_argument("k", type=int, choices=(8, 9, 10))
    print(json.dumps(run(args.parse_args().k), sort_keys=True, indent=2))
