"""Trace a fixed M1 packet and score its single execution on candidate parent maps."""
import hashlib
import itertools
import json
from pathlib import Path
import sys


def row_masks(vertex):
    return [sum(1 << x for x in row) for row in vertex]


def contained(rows, left):
    parents = [0, 0, *(1 if v in left else 2 for v in range(3, 8))]
    return (all(rows) and rows[0] == 15 and
            all((rows[v] & ~rows[p]) == 0 for v, p in enumerate(parents, 1)))


def run_case(produce, model, start, impose_loss):
    rows = [[x for x in range(4) if mask & (1 << x)] for mask in start]
    case = {"identity": ["M1", {"kind": "packet", "q": 4}, rows, [0, 1]]}
    control = produce(case)
    calls = []
    attempts = []
    packet_depth = 0
    cut_index = None

    def observe(frame, event, arg):
        nonlocal packet_depth, cut_index
        code = frame.f_code
        if event == "call":
            if code is model.Path.packet.__code__:
                packet_depth += 1
            if packet_depth:
                calls.append(code.co_qualname)
                if code is model.Path.toggle.__code__:
                    attempts.append([frame.f_locals[key] for key in ("i", "x", "add")])
        if event == "return" and packet_depth:
            if code is model.Path.toggle.__code__ and impose_loss:
                args = frame.f_locals
                route = args["self"]
                if (cut_index is None and (args["i"], args["x"], args["add"]) == (1, 0, True)
                        and 0 not in route.vertices[-2][1] and 0 in route.last[1]):
                    # Deliberate intervention. Python suspends profiling in this callback.
                    route.toggle(1, 0, False)
                    cut_index = len(route.vertices) - 1
            if code is model.Path.packet.__code__:
                packet_depth -= 1

    sys.setprofile(observe)
    try:
        recorded = produce(case)
    finally:
        sys.setprofile(None)
    if not impose_loss and recorded != control:
        raise AssertionError("The read-only observer changed the record")
    if (cut_index is not None) != impose_loss or packet_depth:
        raise AssertionError("Cut or packet boundary mismatch")
    return {"vertices": [row_masks(v) for v in recorded["path"]], "cut": cut_index,
            "python_calls_in_packet": calls, "packet_attempts": attempts}


def classify(vertices, cut, child):
    gain, = [i for i in range(cut + 1, len(vertices))
             if not vertices[i - 1][child] & 1 and vertices[i][child] & 1]
    classes = {}
    for left in itertools.combinations(range(3, 8), 2):
        legal = [contained(v, left) for v in vertices]
        classes["".join(map(str, left))] = {
            "entry_ok": legal[0], "through_cut_ok": all(legal[:cut + 1]),
            "through_before_child_ok": all(legal[:gain]),
            "child_step_ok": legal[gain], "through_end_ok": all(legal),
            "parent_before_child_has_0": bool(vertices[gain - 1][1 if child in left else 2] & 1)}
    return {"child_gain_vertex": gain, "sites_under_parent_1": classes}


def main(directory):
    sys.path.insert(0, str(directory.resolve()))
    import mechanisms
    import model

    results = {}
    for child, preparation in itertools.product((3, 4), ("original", "paired")):
        start = [15, 10, 7, 8, 8, 2, 1, 4]
        start[child] = 10
        if preparation == "paired":
            start[2], start[5] = 15, 8
        ordinary = run_case(mechanisms.produce, model, start, False)
        loss = run_case(mechanisms.produce, model, start, True)
        scoring = classify(loss["vertices"], loss["cut"], child)
        results[f"{preparation}_child_{child}"] = {"ordinary": ordinary, "loss": loss, **scoring}
    hashes = {name: hashlib.sha256((directory / name).read_bytes()).hexdigest()
              for name in ("model.py", "mechanisms.py")}
    print(json.dumps({"archive_hashes": hashes, "cases": results}, sort_keys=True, indent=2))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
