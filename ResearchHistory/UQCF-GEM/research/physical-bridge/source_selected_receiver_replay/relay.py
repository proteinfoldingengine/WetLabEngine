"""Follow the first and later real replace_role calls in matched receiver branches."""
from collections import Counter
from functools import lru_cache
import json
import sys

from replay import archive, edits, producer, screen


def trace_calls(case, child):
    spec = case["spec"]
    tree = producer.TREES[spec["tree"]]
    nodes = producer.layout(tree)
    region = producer.vertices(nodes, child)
    calls = []
    open_calls = {}

    def observe(frame, event, value):
        if frame.f_code is not producer.replace_role.__code__:
            return
        d = frame.f_locals
        if d["nodes"] != nodes or d["child"] != child:
            return
        if event == "call":
            parent = frame.f_back
            assert parent.f_code is producer.transport_child.__code__
            original = parent.f_locals
            x, y = d["x"], d["y"]
            used = [v for v in region if d["current"][x] >> v & 1]
            assert not any(d["current"][y] >> v & 1 for v in region)
            info = dict(donor=x, destination_label=y, recipients=used,
                        desired=list(original["desired"]), palette=list(original["P"]),
                        live_roles=list(original["roles"]))
            open_calls[id(frame)] = (len(d["path"]), d["current"][:], info)
        if event == "return":
            first, start, info = open_calls.pop(id(frame))
            used = info["recipients"]
            expected = ([[v, info["destination_label"], "+"] for v in used]
                        + [[v, info["donor"], "-"] for v in reversed(used)])
            assert edits([start] + d["path"][first:], region) == expected
            calls.append(info)

    previous = sys.getprofile()
    try:
        sys.setprofile(observe)
        actual = producer.normalize(case["start"], tree, spec["k"], spec["q"])
    finally:
        sys.setprofile(previous)
    assert not open_calls and actual == case["path"]
    return calls


def main():
    cases = archive()
    @lru_cache(None)
    def read(index, child):
        return trace_calls(cases[index], child)
    counts = Counter()
    def compare(left, right, child):
        a, b = read(left, child), read(right, child)
        counts["pairs_and_branches"] += 1
        counts["with_calls_on_both_sides"] += bool(a and b)
        for ordinal, (p, q) in enumerate(zip(a, b)):
            counts["paired_call_ordinals"] += 1
            same = (p["donor"], p["destination_label"]) == (q["donor"], q["destination_label"])
            counts["same_donor_and_label"] += same
            counts["first_same_donor_and_label"] += same and ordinal == 0
            different = p["recipients"] != q["recipients"]
            counts["same_inputs_different_recipients"] += same and different
            counts["first_same_inputs_different_recipients"] += same and different and ordinal == 0
    screen(cases, compare)
    assert counts["pairs_and_branches"] == 109 and counts["same_inputs_different_recipients"] == 0
    focal = {i:read(i, 5) for i in (314, 315, 316, 317)}
    first_low, first_high = focal[316][0], focal[317][0]
    assert first_low["destination_label"] == first_high["destination_label"] == 3
    assert (first_low["donor"], first_high["donor"]) == (0, 2)
    assert first_low["recipients"] == [5, 7] and first_high["recipients"] == [5, 8]
    print(json.dumps(dict(counts=counts, focal=focal), sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
