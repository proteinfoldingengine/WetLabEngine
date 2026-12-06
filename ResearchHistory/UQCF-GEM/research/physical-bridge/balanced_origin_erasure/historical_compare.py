"""Exact stock-source cross-check; run from the connected repository checkout.

This deliberately imports the PINNED original v16.54 worker (rather than an
author-supplied substitute). It refuses to run if the source blobs drift.
"""
from pathlib import Path
import hashlib
import json
import sys
from transient_verify import emit_frames


ROOT = Path(__file__).resolve().parents[3]
STOCK = ROOT / "demos" / "v16.54-parent-support-connectivity"
EXPECTED_BLOBS = {
    "model.py": "a4a6407990c36084ab3b6e8e7da9022a4f9d63a8",
    "mechanisms.py": "ab3541cba29d5e1ebd4fe6c56128daf020c1a81f",
}


def blob(path):
    data = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def main():
    for name, expected in EXPECTED_BLOBS.items():
        actual = blob(STOCK / name)
        assert actual == expected, (name, actual, expected)
    sys.path.insert(0, str(STOCK))
    import model
    import mechanisms

    groups = mechanisms.group_parts([3, 5])
    originals = mechanisms.group_core(groups, 3, False)
    route = model.Path(originals)
    mechanisms.normalize_extras(route, groups, 3, False, 8)
    assert len(route.vertices) == 1  # no extras before the first relocation
    move = mechanisms.relocate(route, groups, 1, 0, 3, False, 8)
    assert move["source"] == 1 and move["destination"] == 0 and move["label"] == 3
    assert len(move["slots"]) == 6 and len(move["new_star"]) == 3
    assert len(route.vertices) == 28

    expected_mover, expected_trace, completed, _, _ = emit_frames(4, 3)
    assert expected_mover == 3
    actual_masks = [
        tuple(sum(1 << v for v in row) for row in frame)
        for frame in route.vertices
    ]
    assert actual_masks == expected_trace
    assert list(completed.values()) == [0, 4, 8, 12, 17, 22, 27]

    # The full unmodified balance call must emit the same real 27-step prefix.
    full, events = mechanisms.balance_route(originals, {
        "sizes": [3, 5], "form": "module", "h": 3, "k": 8
    })
    assert len(events) == 1 and events[0]["end"] == 27
    full_masks = [
        tuple(sum(1 << v for v in row) for row in frame)
        for frame in full[:28]
    ]
    assert full_masks == expected_trace
    print(json.dumps({
        "status": "PASS",
        "original_worker_blobs": EXPECTED_BLOBS,
        "source_label": move["label"],
        "actual_primitive_edits": len(actual_masks)-1,
        "full_stock_call_prefix_equal": True,
        "all_primitive_frames_equal": True,
        "completed_row_frames": list(completed.values()),
        "original_record": [events[0]["source"], events[0]["destination"], events[0]["label"]]
    }, sort_keys=True))


if __name__ == "__main__":
    main()
