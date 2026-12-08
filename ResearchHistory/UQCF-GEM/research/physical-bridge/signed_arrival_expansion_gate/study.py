"""Replay the registered controls against two hash-verified archive sources."""
import argparse
import ast
import hashlib
import itertools
import json
import sys
from collections import Counter
from pathlib import Path

PINS = {
    "study.py": "ededfe394f4a25e16e33525d35404adcc40c8e2f8c0c6ec00413d42ae4823a88",
    "unbounded.py": "25914db0c9fbdc23021ffa4b14800965988bcacc6b25cc70976becc6a34ca4ac",
}
FRAME = (8, 7, 3, 1, 4, 5, 14, 15, 23, 23, 11)
TARGETS = {(6, 1, True), (10, 4, True)}


def archive(directory):
    defs = {}
    for name, digest in PINS.items():
        source = (directory / name).read_bytes()
        if hashlib.sha256(source).hexdigest() != digest:
            raise ValueError(f"archive hash mismatch for {name}")
        defs[name] = {f.name: f for f in ast.parse(source).body if isinstance(f, ast.FunctionDef)}
    namespace = {}
    functions = [defs["study.py"]["advance"], defs["unbounded.py"]["menus"]]
    exec(compile(ast.Module(body=functions, type_ignores=[]), "pinned", "exec"), namespace)
    loop, = [n for n in ast.walk(defs["unbounded.py"]["main"]) if isinstance(n, ast.While)]
    worker = compile(ast.Module(body=[loop], type_ignores=[]), "pinned", "exec")
    return namespace["advance"], namespace["menus"], worker


def bits(mask):
    return frozenset(1 << i for i in range(mask.bit_length()) if mask & (1 << i))


def pack(masks, full):
    return {i: bits(mask) for i, mask in enumerate((*masks, full))}


def masks_of(rows):
    return [sum(rows[i]) for i in sorted(rows)]


def run_worker(initial, worker, menus, advance):
    writes, states = [], [masks_of(initial)]
    def observe(frame, event, value):
        if frame.f_code is advance.__code__ and event == "return":
            writes.append(frame.f_locals["e"])
            states.append(masks_of(value))
    # The original while loop only uses depth for optional diagnostic logging at depth 2.
    env = dict(depth=3, rows=initial, menus=menus, advance=advance, trace=[])
    old = sys.getprofile()
    try:
        sys.setprofile(observe)
        exec(worker, env)
    finally:
        sys.setprofile(old)
    return {"writes": writes, "states": states, "losses_at_stop": env["trace"][-1]["universal_losses"]}


def released_by(rows, event, root):
    actor, bit, gain = event
    expected = set()
    for receiver, holding in rows.items():
        if receiver in (actor, root):
            continue
        if gain:
            if bit in holding:
                continue
            blockers = {j for j, other in rows.items()
                        if j != receiver and holding <= other and bit not in other}
        else:
            if bit not in holding or len(holding) < 2:
                continue
            blockers = {j for j, other in rows.items()
                        if j not in (receiver, root) and other <= holding and bit in other}
        if blockers == {actor}:
            expected.add((receiver, bit, gain))
    return expected


def exhaust(menus, advance, full):
    counts = Counter()
    examples = {}
    for masks in itertools.product(range(1, full), repeat=4):
        rows = pack(masks, full)
        root = len(masks)
        counts["tables"] += 1
        before = menus(rows)[1]
        for e in sorted(before):
            after = advance(rows, e)
            if after[e[0]] == rows[root]:
                counts["excluded_second_full_root"] += 1
                continue
            counts["edits"] += 1
            actual = {f for f in menus(after)[1] - before if f[0] != e[0]}
            expected = released_by(rows, e, root)
            counts["false_positives"] += len(expected - actual)
            counts["false_negatives"] += len(actual - expected)
            counts["opposite_sign"] += sum(f[2] != e[2] for f in actual)
            counts["different_label"] += sum(f[1] != e[1] for f in actual)
            if actual != expected:
                raise AssertionError((masks, e, actual, expected))
            key = "released_gains" if e[2] else "released_losses"
            counts[key] += len(actual)
            if actual and key not in examples:
                examples[key] = {"rows": masks, "edit": e, "released": sorted(actual)}
    if full == 15:
        assert counts["released_gains"] > 0 and counts["released_losses"] > 0
    return {"counts": dict(counts), "examples": examples}


def site7(menus, advance, worker):
    frame = pack(FRAME, 31)
    assert TARGETS <= menus(frame)[1]
    rows_at_end = masks_of(frame)
    details = []
    counts = Counter()
    for site, mask in enumerate(FRAME):
        for bit in sorted(bits(31)):
            old = mask ^ bit
            if old in (0, 31):
                continue
            prior = pack(FRAME[:site] + (old,) + FRAME[site+1:], 31)
            arrival = (site, bit, bool(mask & bit))
            before = menus(prior)[1]
            if arrival not in before:
                continue
            assert advance(prior, arrival) == frame
            new = TARGETS - before
            remote = {e for e in new if e[0] != site}
            assert remote == (TARGETS & released_by(prior, arrival, len(FRAME)))
            group = "target_edited" if site in {6, 10} else "neither_target_edited"
            counts[(group, len(new))] += 1
            trial = run_worker(prior, worker, menus, advance)
            writes = trial["writes"]
            pos = next((i for i,state in enumerate(trial["states"]) if state == rows_at_end), None)
            details.append({"arrival": arrival, "new_target_permissions": sorted(new),
                            "remote_new_permissions": sorted(remote), "worker_writes": writes,
                            "arrival_is_first_write": bool(writes and arrival == writes[0]),
                            "edits_until_visiting_frame": pos})
    start = run_worker(frame, worker, menus, advance)
    hit = sum(bool(TARGETS.intersection(d["worker_writes"])) for d in details)
    assert len(details) == 18 and hit == 0 and counts["neither_target_edited", 2] == 0
    return {"groups": {k: [counts[k,i] for i in range(3)]
                       for k in ("target_edited", "neither_target_edited")},
            "number_new_columns": [0, 1, 2], "predecessors": details,
            "arrivals_executed_first": sum(d["arrival_is_first_write"] for d in details),
            "predecessor_runs_visiting_frame": sum(d["edits_until_visiting_frame"] is not None for d in details),
            "predecessor_runs_writing_target_gain": hit, "worker_from_frame": start}


def main(directory):
    advance, menus, worker = archive(directory)
    active = run_worker(pack((3,7,2,4,2), 15), worker, menus, advance)
    idle = run_worker(pack((3,7,2,4,3), 15), worker, menus, advance)
    assert active["writes"] == [(0,1,False), (1,1,False)] and idle["writes"] == []
    gain_rows = pack((1,3,5), 15)
    gain = (2,2,True)
    before = menus(gain_rows)[1]
    assert gain in before
    after = menus(advance(gain_rows, gain))[1]
    remote = sorted(e for e in after - before if e[0] != gain[0])
    assert (0,2,True) in remote
    return {"active": active, "idle": idle, "supplied_gain_releases": remote,
            "exhaustive": {k: exhaust(menus, advance, (1 << k) - 1) for k in (3, 4)},
            "site7": site7(menus, advance, worker)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive_dir", type=Path)
    print(json.dumps(main(parser.parse_args().archive_dir), indent=2, sort_keys=True))
