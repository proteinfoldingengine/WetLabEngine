"""Test first local completion detections and the registered shared-history control."""
from collections import Counter
from functools import lru_cache
from itertools import permutations, product
from math import comb
from random import Random
import json

from link import decode, incident, independent_link
from replay import BASE, PALETTE, choices, display, m5, one_value, produce, record, verify_record


def core_size(groups):
    sizes = tuple(map(len, groups))
    return sum(comb(s, 3) + comb(s, 2) * sizes[(i + 1) % 3]
               for i, s in enumerate(sizes))


@lru_cache(maxsize=65536)
def boundary_kind(anchor, pairs, full_rows, slots):
    candidates = decode(PALETTE, anchor, pairs)
    if len(candidates) != 1:
        return None
    groups = one_value(candidates)
    if full_rows + core_size(groups) != slots:
        return None
    widths = sorted(map(len, groups))
    if widths == [2, 2, 4]:
        return "handoff"
    if widths == [2, 3, 3]:
        return "balanced"
    return None


def observations(rows, anchor):
    local = [row for row in rows if anchor in row]
    return incident(local, anchor), sum(len(row) == len(PALETTE) for row in local)


def calibrate(rows):
    pairs, full = observations(rows, 0)
    return core_size(one_value(decode(PALETTE, 0, pairs))) + full


def controls(doc):
    _, spec, rows, _ = doc["identity"]
    case = next(c for c in m5({}) if c["identity"][1]["kind"] == "relocate"
                and c["identity"][2] == rows and c["identity"][3] == [2, 0]
                and all(c["identity"][1].get(key) == spec[key]
                        for key in ("sizes", "form", "h", "d", "extras")))
    solo = produce(case)
    assert verify_record(case, solo) == []
    end = doc["facts"]["balancing"][0]["end"]
    assert len(doc["path"]) > end + 1 and solo["path"] == doc["path"][:end + 1]

    competitor = (BASE[0], BASE[1] | {8}, BASE[2])
    assert independent_link(BASE, 0) == independent_link(competitor, 0)
    arcs = lambda g: sorted((g.index(a), g.index(b)) for a, b in choices(g))
    assert arcs(BASE) == [(2, 0)] and arcs(competitor) == [(1, 2), (2, 0)]
    # Globally exchange the names of the second migrant and a final group-mate.
    rename = {1: 6, 6: 1}
    transform = lambda rs: [sorted(rename.get(v, v) for v in row) for row in rs]
    middle, last = (m["end"] for m in doc["facts"]["balancing"])
    assert incident(doc["path"][middle], 0) != incident(transform(doc["path"][middle]), 0)
    assert incident(doc["path"][last], 0) == incident(transform(doc["path"][last]), 0)
    return {"standalone_path_frames": len(solo["path"]), "balance_path_frames": len(doc["path"]),
            "identical_global_prefix_including_frame": end,
            "standalone_has_successor": False, "balance_has_successor": True,
            "unknown_palette": {"same_pairs": sorted(independent_link(BASE, 0)),
                                "original_enabled_arcs": arcs(BASE),
                                "alternative_groups": display(competitor),
                                "alternative_enabled_arcs": arcs(competitor)},
            "changed_prior": {"second_migrants": [1, 6], "identical_end_of_moves_link": True,
                              "identical_middle_link": False}}


def check_presentation(path, moves, slots):
    expected = {name: move["end"] for name, move in zip(("handoff", "balanced"), moves)}
    first = [{} for _ in PALETTE]
    for frame, rows in enumerate(path):
        for anchor in sorted(PALETTE):
            pairs, full = observations(rows, anchor)
            tag = boundary_kind(anchor, pairs, full, slots)
            if tag is not None:
                first[anchor].setdefault(tag, frame)
        if all(len(hits) == 2 for hits in first):
            break
    assert all(hits == expected for hits in first), (first, expected)
    return expected


def original_intervals(doc, slots):
    result = {}
    for anchor in sorted(PALETTE):
        spans = {"handoff": [], "balanced": []}
        for frame, rows in enumerate(doc["path"]):
            pairs, full = observations(rows, anchor)
            tag = boundary_kind(anchor, pairs, full, slots)
            if tag:
                runs = spans[tag]
                if runs and runs[-1][1] == frame - 1:
                    runs[-1][1] = frame
                else:
                    runs.append([frame, frame])
        result[anchor] = spans
    return result


def presentations(doc):
    _, spec, physical_rows, command = doc["identity"]
    slots = calibrate(physical_rows)
    assert slots == 26
    shuffled = list(range(slots))
    Random(181).shuffle(shuffled)
    orders = {"original": list(range(slots)), "reversed": list(reversed(range(slots))),
              "shuffle_181": shuffled}
    summaries = {}
    for name, order in orders.items():
        times = Counter()
        for b, c in product(permutations(range(1, 5)), permutations(range(5, 8))):
            original_labels = (0, *b, *c)
            encoding = {v: i for i, v in enumerate(original_labels)}
            rows = [sorted(encoding[v] for v in physical_rows[i]) for i in order]
            case = {"identity": ["M5", spec, rows, command]}
            generated = produce(case)
            assert verify_record(case, generated) == []
            assert calibrate(rows) == slots
            marks = check_presentation(generated["path"], generated["facts"]["balancing"], slots)
            times[marks["handoff"], marks["balanced"]] += 1
        summaries[name] = {"verified_runs": sum(times.values()), "boundary_frame_pairs": [
            {"handoff": a, "balanced": b, "runs": count} for (a, b), count in sorted(times.items())]}
    return summaries


if __name__ == "__main__":
    original = record()
    print(json.dumps({"controls": controls(original), "local_slot_calibration": calibrate(original["path"][0]),
                      "original_local_true_intervals": original_intervals(original, 26),
                      "presentations": presentations(original)}, indent=2, sort_keys=True))
