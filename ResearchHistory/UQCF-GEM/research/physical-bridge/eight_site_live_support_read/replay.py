"""Test the archived M1 entry points on the eight-site pending delivery."""
import hashlib
import json
import sys
from collections import Counter
from itertools import permutations
from pathlib import Path

ARCHIVE = Path(sys.argv[1]).resolve()
for name, expected in {
    "model.py": "3c01f1f348d1d9bc4a4b4ad6b501d41db24b02e54cfe8cd394eeac80152bbee7",
    "mechanisms.py": "6a54d4fbb6d26b7f07e08e62e42afabaeb45b12995a5686ec25d13942f85dbdb",
}.items():
    assert hashlib.sha256((ARCHIVE / name).read_bytes()).hexdigest() == expected
sys.path.insert(0, str(ARCHIVE))
import model
import mechanisms

TREE = (-1, 0, 0, 1, 1, 2, 2, 2)
MASKS = (15, 10, 7, 8, 10, 2, 1, 4)
FIRST = (0, 1)


def masks(rows):
    return tuple(sum(1 << x for x in row) for row in rows)


def expected_suffix(entry, checkpoint, pairs, visited):
    """Use the caller's supplied pass and row order. No parent relation enters this prediction."""
    state = list(checkpoint)
    events = []
    for leg, (target, marker) in enumerate(pairs, 1):
        for site, original in enumerate(entry):
            if leg == 1 and site <= visited:
                continue
            if original & (1 << marker):
                new = not bool(state[site] & (1 << target))
                events.append((leg, site, target, new))
                state[site] |= 1 << target
    return events, tuple(state)


def observe(case, pairs, parent, child, cut=None, mode="sham"):
    """Only the diagnostic edits explicitly listed at the cut change the instrumented path."""
    events, eligible, injections, snapshots = [], [], [], []
    before_count = None
    route = None
    passes = 0
    checkpoint = first_after = None
    support_at_gain = support_at_attempt = None
    entry = masks(case["identity"][2])

    def monitor(frame, event, unused):
        nonlocal route, passes, before_count, checkpoint, first_after, support_at_gain, support_at_attempt
        if frame.f_code is model.Path.packet.__code__ and event == "call":
            f = frame.f_locals
            passes += 1
            assert (f["x"], f["y"]) == pairs[passes - 1]
            assert route is None or route is f["self"]
            route = f["self"]
            snapshots.append(f["original"])
            assert masks(f["original"]) == entry and snapshots[0] is f["original"]
        if frame.f_code is not model.Path.toggle.__code__:
            return
        f = frame.f_locals
        assert frame.f_back.f_code is model.Path.packet.__code__ and f["self"] is route and f["add"]
        site, label = f["i"], f["x"]
        if event == "call":
            before_count = len(route.vertices)
            if passes == 1 and site == child and label == 0:
                support_at_attempt = 0 in route.last[parent]
                if 0 not in route.last[child]:
                    support_at_gain = support_at_attempt
        if event != "return":
            return
        new = len(route.vertices) == before_count + 1
        assert new or len(route.vertices) == before_count
        events.append((passes, site, label, new))
        if passes == 1 and new and 0 in route.last[parent] and 0 not in route.last[child]:
            eligible.append(site)
            if site == cut:
                assert checkpoint is None
                if mode in ("prune", "preload"):
                    route.toggle(parent, 0, False)
                    injections.append((parent, 0, False))
                if mode == "preload":
                    route.toggle(child, 0, True)
                    injections.append((child, 0, True))
                first_after = len(events)
                checkpoint = masks(route.last)

    old = sys.getprofile()
    try:
        sys.setprofile(monitor)
        returned = mechanisms.produce(case)
    finally:
        sys.setprofile(old)
    assert passes == len(pairs) and returned["path"] == [model.plain(v) for v in route.vertices]
    result = {"windows":eligible, "events":events, "endpoint":masks(route.last),
              "support_at_attempt":support_at_attempt,"support_at_gain":support_at_gain}
    if cut is None:
        assert returned == mechanisms.produce(case)
        return result
    assert checkpoint is not None
    suffix = events[first_after:]
    predicted, endpoint = expected_suffix(entry, checkpoint, pairs, cut)
    assert predicted == suffix and endpoint == result["endpoint"]
    result.update(checkpoint=checkpoint, suffix=suffix, imposed=injections)
    return result


def collect():
    totals = Counter()
    single = Counter()
    by_pair = {}
    examples = {}
    for tail in permutations(range(1, 8)):
        order = (0,) + tail
        if any(order.index(TREE[s]) >= order.index(s) for s in tail):
            continue
        parent = order.index(1)
        for marked in (4, 3):
            totals["presentations"] += 1
            rows = list(MASKS)
            if marked == 3:
                rows[3],rows[4] = rows[4],rows[3]
            entry = [[x for x in range(4) if rows[s] & (1 << x)] for s in order]
            child = order.index(marked)
            for second in [None, *permutations(range(4), 2)]:
                pairs = (FIRST,) if second is None else (FIRST, second)
                kind = "packet" if second is None else "double_packet"
                case = {"identity":["M1", {"kind":kind,"q":None}, entry, FIRST if second is None else pairs]}
                base = observe(case,pairs,parent,child)
                if second is None:
                    windows = base["windows"]
                    totals["first_pass_windows"] += len(windows)
                assert windows == base["windows"]
                counter = single if second is None else by_pair.setdefault(str(second),Counter())
                for cut in windows:
                    counter["windows"] += 1
                    sham = observe(case,pairs,parent,child,cut)
                    loss = observe(case,pairs,parent,child,cut,"prune")
                    assert sham["events"] == base["events"] and sham["endpoint"] == base["endpoint"]
                    assert [e[:3] for e in sham["events"]] == [e[:3] for e in loss["events"]]
                    counter["same_attempt_schedule"] += 1
                    counter["matched_suffix_predictions"] += 2
                    assert sham["support_at_gain"] is True
                    assert loss["support_at_attempt"] is not None
                    suffix = loss["suffix"]
                    gains = [i for i,e in enumerate(suffix) if e[1:] == (child,0,True)]
                    repairs = [i for i,e in enumerate(suffix) if e[1:] == (parent,0,True)]
                    assert len(gains) == 1 and len(repairs) <= 1
                    counter["child_gains_without_parent"] += loss["support_at_gain"] is False
                    counter["restored_before_child_gain"] += bool(repairs and repairs[0] < gains[0])
                    counter["restored_after_child_gain"] += bool(repairs and repairs[0] > gains[0])
                    counter["never_restored"] += not repairs
                    counter["same_endpoint_as_sham"] += loss["endpoint"] == sham["endpoint"]
                    counter["one_extra_restoration_then_same_edits"] += bool(
                        repairs and suffix[:repairs[0]] + [(suffix[repairs[0]][0],parent,0,False)] +
                        suffix[repairs[0]+1:] == sham["suffix"])
                    if second is None:
                        preload = observe(case,pairs,parent,child,cut,"preload")
                        counter["matched_suffix_predictions"] += 1
                        same = [e[:3] for e in preload["events"]] == [e[:3] for e in sham["events"]]
                        assert same and preload["support_at_attempt"] is False
                        counter["preloaded_child_attempted_noop"] += (1,child,0,False) in preload["suffix"]
                        assert preload["support_at_gain"] is None
                    if order == tuple(range(8)) and marked == 4 and cut == parent and second in (None,(0,1),(0,2)):
                        name = kind if second is None else str(second)
                        examples[name] = {"physical_order":order,"physical_parent":1,"physical_child":marked,
                            "input_masks":rows, "cut_after_site":cut,"label_pairs":pairs,
                            "observer_edits":loss["imposed"],"live_masks_after_cut":loss["checkpoint"],
                            "sham_suffix":sham["suffix"],"pruned_suffix":suffix,"pruned_endpoint":loss["endpoint"]}
                        if second is None:
                            examples[name]["preload_suffix"] = preload["suffix"]
    return {"scope":dict(totals),"single":dict(single),"double_by_second_pair":by_pair,
            "examples":examples,"event_columns":["pass_one_based","site_in_presentation","label","new_write"]}


if __name__ == "__main__":
    print(json.dumps(collect(),sort_keys=True,indent=2))
