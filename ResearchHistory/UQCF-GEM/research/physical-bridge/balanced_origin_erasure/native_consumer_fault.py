"""Causal non-consumption and local sensitivity controls on original v16.54 M5.

The original Path and relocate methods are unchanged. The wrapper injects
diagnostic counterfactuals BETWEEN original row-replacement calls only.
Neither intervention is a native operation or an admissible full stock run.
"""
from pathlib import Path
import hashlib
import json
import sys

STOCK = Path(__file__).resolve().parents[3] / "demos/v16.54-parent-support-connectivity"
EXPECTED = {
    "model.py": "a4a6407990c36084ab3b6e8e7da9022a4f9d63a8",
    "mechanisms.py": "ab3541cba29d5e1ebd4fe6c56128daf020c1a81f",
}

def gitblob(path):
    data = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

def edits(path):
    answer = []
    for before, after in zip(path, path[1:]):
        diffs = []
        for i, (a, b) in enumerate(zip(before, after)):
            for x in a ^ b:
                diffs.append((i, x, x in b))
        assert len(diffs) == 1, diffs
        answer.extend(diffs)
    return answer

def case_and_source():
    import mechanisms
    groups = mechanisms.group_parts([3, 5])
    rows = mechanisms.group_core(groups, 3, False)
    p = {"kind": "relocate", "k": 8, "a": [3] * len(rows), "q": 4,
         "form": "module", "sizes": [3, 5], "h": 3}
    case = {"identity": ["M5", p, [sorted(row) for row in rows], [1, 0]]}
    return groups, rows, case

def run(mode):
    import mechanisms, model, verifier
    groups, original, case = case_and_source()
    route = model.Path(original)
    stock = route.replace
    calls = 0
    worker_moves, injected_moves = [], []
    snap = None
    selected = sorted(next(i for i, row in enumerate(original) if row == edge)
                      for edge in original if 3 in edge)
    assert len(selected) == 6
    pending = selected[1]
    extra = next(x for x in range(4, 8) if x not in original[pending])
    assert extra not in {0, 1, 2, 3}

    def hook(i, target):
        nonlocal calls, snap
        t0 = len(route.vertices) - 1
        stock(i, target)
        t1 = len(route.vertices) - 1
        worker_moves.extend(edits(route.vertices[t0:t1 + 1]))
        if calls == 0:
            snap = (len(route.vertices) - 1, tuple(route.last))
            if mode == "reverse":
                k0 = len(route.vertices) - 1
                stock(i, original[i])
                injected_moves.extend(edits(route.vertices[k0:]))
                assert tuple(route.last) == tuple(model.state(original))
            if mode == "pending":
                k0 = len(route.vertices) - 1
                route.toggle(pending, extra, True)
                injected_moves.extend(edits(route.vertices[k0:]))
        calls += 1

    route.replace = hook
    move = mechanisms.relocate(route, groups, 1, 0, 3, False, 8)
    assert calls == 6
    record = mechanisms.result(case, route.vertices,
                               {"relocation": dict(move, start=0, end=len(route.vertices) - 1)})
    verdict = verifier.verify_record(case, record)
    return dict(mode=mode, trace=route.vertices,
                original=tuple(model.state(original)),
                worker=worker_moves, injected=injected_moves,
                first_complete=snap[0], at_first=snap[1],
                completed=tuple(route.last), valid=not verdict, errors=verdict,
                extra=extra, pending=pending, move=move)

def main():
    for name, expected in EXPECTED.items():
        got = gitblob(STOCK / name)
        assert got == expected, (name, got, expected)
    sys.path.insert(0, str(STOCK))
    factual, reverse, pending = (run(m) for m in ("factual", "reverse", "pending"))
    assert len(factual["worker"]) == 27 and factual["first_complete"] == 4
    assert len(reverse["injected"]) == 4
    assert reverse["worker"] == factual["worker"]
    assert len(pending["injected"]) == 1
    assert len(pending["worker"]) == len(factual["worker"]) + 1
    assert pending["worker"] != factual["worker"]
    print("DIAGNOSTIC_BEFORE_ASSERT", json.dumps({
        "factual_valid": factual["valid"], "factual_errors": factual["errors"],
        "reverse_endpoint_equal": factual["completed"] == reverse["completed"],
        "reverse_errors": reverse["errors"], "pending_errors": pending["errors"],
        "factual_final": [sorted(x) for x in factual["completed"]],
        "reverse_final": [sorted(x) for x in reverse["completed"]]
    }, sort_keys=True), flush=True)
    assert factual["valid"] and factual["completed"] != reverse["completed"]
    assert not reverse["valid"]
    assert pending["completed"] == factual["completed"]
    assert reverse["at_first"] == factual["at_first"] == pending["at_first"]
    print(json.dumps({
        "status": "PASS", "stock_blobs": EXPECTED,
        "factual": {"worker_edits": len(factual["worker"]),
                    "verifier_errors": factual["errors"]},
        "source_witness_erased_fault": {
            "injected_edits": len(reverse["injected"]),
            "table_after_reversal_is_initial": True,
            "worker_suffix_equal": reverse["worker"] == factual["worker"],
            "mutated_endpoint_equal": reverse["completed"] == factual["completed"],
            "verifier_errors": reverse["errors"]},
        "pending_row_sensitivity": {
            "injected_edits": len(pending["injected"]),
            "pending_row": pending["pending"], "extra_label": pending["extra"],
            "worker_suffix_equal": pending["worker"] == factual["worker"],
            "worker_edit_delta": len(pending["worker"]) - len(factual["worker"]),
            "endpoint_equal": pending["completed"] == factual["completed"],
            "verifier_errors": pending["errors"]}
    }, indent=2, sort_keys=True))

if __name__ == "__main__":
    main()
