"""Audit the archived M8 producer, its live reserve binding, and its final path."""
from collections import Counter, defaultdict
from hashlib import sha1
import json
from pathlib import Path
import sys

SRC = Path(__file__).resolve().parents[4] / "demos/v16.54-parent-support-connectivity"
for filename, expected in {
    "mechanisms.py": "ab3541cba29d5e1ebd4fe6c56128daf020c1a81f",
    "universe.py": "517ab8e20bc364c106e9a9b3ffaac23dc3a3b258",
    "model.py": "a4a6407990c36084ab3b6e8e7da9022a4f9d63a8",
    "verifier.py": "e19999dfd46cd134d8191a59da7b8bf2cdb74b43",
}.items():
    data = (SRC / filename).read_bytes()
    assert sha1(f"blob {len(data)}\0".encode() + data).hexdigest() == expected
sys.path.insert(0, str(SRC))
import mechanisms
import universe
import verifier


def frozen(rows):
    return tuple(tuple(row) for row in rows)


def edge(a, b):
    (i, role), = [(i, x) for i, (old, new) in enumerate(zip(a, b))
                  for x in set(old) ^ set(new)]
    return i, role, "+" if role in b[i] else "-"


def verified(case):
    record = mechanisms.produce(case)
    assert not verifier.verify_record(case, record)
    assert record["facts"]["layers"] == [] and record["path"] == record["facts"]["mapped_path"]
    return record


def visits(case, record, census, associations):
    facts = record["facts"]
    compact = facts["compact_path"]
    physical = record["path"]
    used = set().union(*physical[0])
    reserve = tuple(facts["reserve"])
    owners = {(i, x): i for i, row in enumerate(physical[0]) for x in row}
    groups = defaultdict(set)
    for i, (rows, pairs) in enumerate(zip(compact, facts["assignments"])):
        # Each fresh logical name's numerical offset predicts its image in this domain.
        active = set().union(*rows) - used
        assert dict(pairs) == {x: reserve[(x - len(used)) % 2] for x in active}
        if i == len(compact) - 1:
            break
        next_edge = edge(physical[i], physical[i+1])
        site, image, sign = next_edge
        logical_site, logical, logical_sign = edge(rows, compact[i+1])
        assert (logical_site, logical_sign) == (site, sign)
        if sign == "-" and logical in active:
            key = (tuple(sorted(used)), reserve, frozen(rows), site, logical)
            associations[key].add(image)
            assert dict(pairs)[logical] == image
        if sign == "-" and image not in used and i:
            last_site, incoming, previous_sign = edge(physical[i-1], physical[i])
            if last_site == site and previous_sign == "+" and incoming not in used:
                assert incoming != image
                pair = tuple(sorted((incoming, image)))
                key = (frozen(rows), tuple(map(tuple, pairs)), frozen(physical[i]),
                       tuple(sorted(owners.items())), site, pair)
                groups[key].add(image)
                census["fresh_gain_then_other_fresh_loss"] += 1
                assert (site, image) not in owners
        if sign == "-" and owners.get((site, image)) == site:
            owners[(site, image)] = -1
    mixed = sum(len(outcomes) == 2 for outcomes in groups.values())
    census["opposite_loss_classes_within_case"] += mixed
    census["cases_with_opposite_loss_class"] += int(mixed > 0)


def hook_run(case, frame_index, mode):
    hits = []
    def trace(frame, event, ignored):
        if frame.f_code is not mechanisms.finite_support.__code__:
            return None
        if event != "line" or frame.f_lineno != 283 or hits:
            return trace
        loc = frame.f_locals
        if len(loc["mapped"]) != frame_index + 1:
            return trace
        live = loc["assignments"]
        first, second = sorted(live)
        rows = loc["vertex"]
        footprints = [{i for i, row in enumerate(rows) if x in row} for x in (first, second)]
        assert footprints[0] and footprints[0] == footprints[1]
        hits.append(dict(logical=[first, second], images=[live[first], live[second]]))
        if mode == "live":
            live[first], live[second] = live[second], live[first]
        elif mode == "diagnostic":
            loc["maps"][-1] = [[first, live[second]], [second, live[first]]]
        return trace

    previous = sys.gettrace()
    try:
        sys.settrace(trace)
        result = mechanisms.produce(case)
    finally:
        sys.settrace(previous)
    assert len(hits) == 1
    return result


def intervention(case):
    baseline = verified(case)
    idx = 5
    assert hook_run(case, idx, "passive") == baseline
    live = hook_run(case, idx, "live")
    diagnostic = hook_run(case, idx, "diagnostic")
    a, b, d = (r["facts"] for r in (baseline, live, diagnostic))
    assert a["compact_path"] == b["compact_path"] == d["compact_path"]
    assert diagnostic["path"] == baseline["path"]
    assert a["assignments"][:idx+1] == b["assignments"][:idx+1]
    assert baseline["path"][:idx+1] == live["path"][:idx+1]
    assert a["assignments"][idx] == [[4, 4], [5, 3]]
    assert live["path"] == b["mapped_path"] and b["layers"] == []
    assert live["path"][0] == live["path"][-1] == baseline["path"][0]
    p = case["identity"][1]
    errors, _ = verifier._primitive(verifier._states(live["path"]), p, p["q"]-1, p["q"])
    assert not errors
    physical_loss = edge(baseline["path"][idx], baseline["path"][idx+1])
    changed_loss = edge(live["path"][idx], live["path"][idx+1])
    assert physical_loss == (0, 4, "-") and changed_loss == (0, 3, "-")
    rejected = {tag: verifier.verify_record(case, rec) for tag, rec in
                [("live_binding_swap", live), ("diagnostic_swap", diagnostic)]}
    assert all("reserve assignment/release mismatch" in errors for errors in rejected.values())
    for j in (5, 15):
        assert a["compact_path"][j] == [[4, 5], [1], [2]]
        assert baseline["path"][j] == [[3, 4], [1], [2]]
        assert a["assignments"][j] == a["assignments"][5]
    return dict(identity=case["identity"], midpoints=[5, 15],
                bindings=a["assignments"][5], compact=a["compact_path"][5],
                mapped=baseline["path"][5], last_gains=[edge(baseline["path"][j-1],
                baseline["path"][j]) for j in (5, 15)],
                factual_losses=[edge(baseline["path"][j], baseline["path"][j+1])
                                for j in (5, 15)],
                fixed_logical_loss=edge(a["compact_path"][idx], a["compact_path"][idx+1]),
                altered_physical_loss=changed_loss, verifier_rejections=rejected,
                altered_path_primitive_rank_endpoint_checks_pass=True)


def run():
    cases = list(universe.m8(None))
    census = Counter()
    associations = defaultdict(set)
    for case in cases:
        record = verified(case)
        visits(case, record, census, associations)
        census["verified_calls"] += 1
        census["final_edits"] += len(record["path"])-1
    return dict(census=census, fresh_loss_observation_classes=len(associations),
                classes_with_competing_binding=sum(len(v) > 1 for v in associations.values()),
                control=intervention(cases[1]))


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
