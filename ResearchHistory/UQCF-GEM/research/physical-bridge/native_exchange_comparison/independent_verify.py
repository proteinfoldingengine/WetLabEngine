"""Independent, bounded set-based reconstruction of the paired exchange packet.

This module imports neither the source archive nor primary.py.  The packed paths
are reconstructed as transpositions of a permutation.  The six-vertex control is
reconstructed from the analytically derived role transfers, not a recorded path.
Only the v16.26 receipt specification and v16.53 role equations were read while
designing this checker.  This is a separate implementation, not an independent
human or external-model review.
"""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path


SOURCE_COMMIT = "0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8"
SCHEMA = "native-exchange-comparison/v1"
PACKED_PARENTS = [-1, 0, 0, 0, 0]
QUIET_PARENTS = [-1, 0, 0, 0, 1, 1]
QUIET_START = [5, 23, 43]
ACTIVE_START = [1, 23, 47]
ADOPTED = [1, 23, 43]


def require(condition, code):
    if not condition:
        raise ValueError(code)


def same(actual, expected, code):
    """Compare complete JSON values, including bool/int and extra-field changes."""
    require(
        json.dumps(actual, sort_keys=True, separators=(",", ":"))
        == json.dumps(expected, sort_keys=True, separators=(",", ":")),
        code,
    )


def fields(value, names, code):
    require(type(value) is dict and set(value) == set(names.split()), code)


def decode(state, parents):
    require(type(state) is list and state, "state.dimension")
    rows = []
    for mask in state:
        require(type(mask) is int and 0 < mask < 2 ** len(parents), "state.mask")
        row = {vertex for vertex in range(len(parents)) if mask & (2 ** vertex)}
        require(0 in row, "state.root")
        require(all(vertex == 0 or parents[vertex] in row for vertex in row), "state.ancestor")
        rows.append(row)
    require(set().union(*rows) == set(range(len(parents))), "state.union")
    return rows


def encode(rows):
    return [sum(2 ** vertex for vertex in row) for row in rows]


def min_covers(rows, parents, vertex):
    """Enumerate row subsets, independently of the source's combinations loop."""
    universe = set().union(*rows)
    children = {child for child in universe if child != 0 and parents[child] == vertex}
    if not children:
        return 0, [frozenset()]
    best = len(rows) + 1
    winners = []
    for bits in range(1, 2 ** len(rows)):
        chosen = frozenset(i for i in range(len(rows)) if bits & (2 ** i))
        if len(chosen) > best:
            continue
        if children <= set().union(*(rows[i] for i in chosen)):
            if len(chosen) < best:
                best, winners = len(chosen), []
            winners.append(chosen)
    require(best <= len(rows), "cover.exists")
    return best, winners


def diagnostics(rows, parents):
    return [min_covers(rows, parents, vertex)[0] for vertex in range(len(parents))]


def primitive(before, after, parents):
    a, b = decode(before, parents), decode(after, parents)
    require(len(a) == len(b), "primitive.dimension")
    edits = [(i, vertex) for i in range(len(a)) for vertex in a[i] ^ b[i]]
    require(len(edits) == 1, "primitive.single")
    index, vertex = edits[0]
    require(vertex != 0, "primitive.root")
    return {"index": index, "vertex": vertex, "operation": "add" if vertex in b[index] else "remove"}


def complete_receipt(parents, before, index, leaf):
    rows = decode(before, parents)
    require(type(index) is int and 0 <= index < len(rows), "receipt.index")
    require(type(leaf) is int and leaf != 0 and leaf in rows[index], "receipt.leaf")
    require(not any(parents[child] == leaf for child in rows[index]), "receipt.nonleaf")
    following = [set(row) for row in rows]
    following[index].remove(leaf)
    after = encode(following)
    decode(after, parents)
    parent = parents[leaf]
    tau_before, old_covers = min_covers(rows, parents, parent)
    tau_after, _ = min_covers(following, parents, parent)
    children = {child for child in set().union(*rows) if child != 0 and parents[child] == parent}
    invalidated = [not children <= set().union(*(following[i] for i in choice)) for choice in old_covers]
    trigger = bool(old_covers) and all(invalidated)
    h_before = max([1] + diagnostics(rows, parents))
    h_after = max([1] + diagnostics(following, parents))
    return {
        "version": "16.26", "genesis": "v16.26-common-genesis",
        "parents": list(parents), "before": [sorted(row) for row in rows],
        "after": [sorted(row) for row in following], "index": index,
        "leaf": leaf, "parent": parent, "tau_before": tau_before,
        "tau_after": tau_after, "h_before": h_before, "h_after": h_after,
        "delta_h": h_after - h_before, "trigger": trigger,
    }


def write(rows, index, vertex, add, path):
    require((vertex not in rows[index]) if add else (vertex in rows[index]), "reconstruction.nontrivial")
    if add:
        rows[index].add(vertex)
    else:
        rows[index].remove(vertex)
    path.append(encode(rows))


def packed_path(start, version):
    """Sort the row permutation by the least not-yet-fixed leaf.

    The two equations differ solely in the serialization of each transposition.
    Each tuple below is (row, leaf, is_addition); no source function is called.
    """
    rows = decode(start, PACKED_PARENTS)
    require(len(rows) == 4 and all(len(row) == 2 for row in rows), "packed.start")
    require(sorted(next(iter(row - {0})) for row in rows) == [1, 2, 3, 4], "packed.permutation")
    path = [encode(rows)]
    for desired_leaf in range(1, 5):
        target_row = desired_leaf - 1
        if desired_leaf in rows[target_row]:
            continue
        donor_row = next(i for i, row in enumerate(rows) if desired_leaf in row)
        displaced_leaf = next(iter(rows[target_row] - {0}))
        if version == "v1643":
            exchange = [
                (donor_row, displaced_leaf, True), (target_row, desired_leaf, True),
                (donor_row, desired_leaf, False), (target_row, displaced_leaf, False),
            ]
        else:
            require(version == "v1653", "packed.version")
            exchange = [
                (target_row, desired_leaf, True), (donor_row, desired_leaf, False),
                (donor_row, displaced_leaf, True), (target_row, displaced_leaf, False),
            ]
        for index, leaf, add in exchange:
            write(rows, index, leaf, add, path)
    same(path[-1], [3, 5, 9, 17], "packed.endpoint")
    return path


def strict_records(path, version):
    records = []
    for step in range(1, len(path)):
        move = primitive(path[step - 1], path[step], PACKED_PARENTS)
        if move["operation"] != "remove":
            continue
        receipt = complete_receipt(PACKED_PARENTS, path[step - 1], move["index"], move["vertex"])
        if receipt["delta_h"] != 1:
            continue
        require(step % 4 == 0, "packed.closing_loss")
        require(receipt["trigger"] and receipt["tau_before"] == 3 and receipt["tau_after"] == 4, "packed.strict_diagnostics")
        restart = packed_path(path[step], version)
        same(restart, path[step:], "packed.suffix_reconstruction")
        records.append({
            "step": step, "receipt": receipt,
            "next_write": primitive(path[step], path[step + 1], PACKED_PARENTS) if step + 1 < len(path) else None,
            "restart_path": restart,
        })
    return records


def quiet_path():
    """Analytic specialization of the root-three, q=(2,2) role equations.

    The first overlapping root-child pair has anchor row1.  Child2 therefore
    retains row1 and deletes its redundant row0 occurrence.  The target root
    palettes are [0,1], [0], [1].  Child1's two roles move 1->0 then 2->1;
    child2 moves 1->0; child3 moves 2->1.  A subtree moves by adding from root
    to leaf, then deleting from leaf to root.  No path literal is used.
    """
    rows = decode(QUIET_START, QUIET_PARENTS)
    path = [encode(rows)]
    write(rows, 0, 2, False, path)
    for source, receiver, subtree in [(1, 0, [1, 4]), (2, 1, [1, 5]), (1, 0, [2]), (2, 1, [3])]:
        for vertex in subtree:
            write(rows, receiver, vertex, True, path)
        for vertex in reversed(subtree):
            write(rows, source, vertex, False, path)
    return path


def transport(state, permutation):
    output = [None] * len(state)
    for old, new in enumerate(permutation):
        output[new] = state[old]
    return output


def expected_quiet(permutation):
    path = [transport(state, permutation) for state in quiet_path()]
    source, active_source, receiver = permutation[0], permutation[2], permutation[1]
    first_change = next((step for step in range(2, len(path)) if path[step][receiver] != path[1][receiver]), None)
    return {
        "permutation": list(permutation), "parents": QUIET_PARENTS,
        "start": transport(QUIET_START, permutation), "path": path,
        "source": source, "active_source": active_source, "receiver": receiver,
        "loss_step": 1, "receiver_first_change": first_change,
        "quiet_receiver_unchanged": first_change is None,
        "receipt": complete_receipt(QUIET_PARENTS, transport(QUIET_START, permutation), source, 2),
        "active_receipt": complete_receipt(QUIET_PARENTS, transport(ACTIVE_START, permutation), active_source, 2),
    }


def verify(packet):
    fields(packet, "schema source_commit scope packed_cases quiet_cases", "packet.fields")
    same(packet["schema"], SCHEMA, "packet.schema")
    same(packet["source_commit"], SOURCE_COMMIT, "packet.source_commit")
    same(packet["scope"], {
        "packed_leaves": 4, "packed_views": 4,
        "public_producer_executed": False, "physical_identification": False,
    }, "packet.scope")
    require(type(packet["packed_cases"]) is list, "packed.collection")
    universe = {tuple(1 + 2 ** leaf for leaf in perm) for perm in itertools.permutations(range(1, 5))}
    starts = []
    for case in packet["packed_cases"]:
        fields(case, "start target v1643 v1653", "packed.case_fields")
        require(type(case["start"]) is list and all(type(x) is int for x in case["start"]), "packed.start_type")
        starts.append(tuple(case["start"]))
    require(len(starts) == len(set(starts)), "packed.duplicate_start")
    require(set(starts) == universe, "packed.complete_universe")
    require(starts == sorted(starts), "packed.lexicographic_order")
    counts = {
        "packed_cases": len(universe), "paths_per_version": len(universe),
        "states_per_version": 0, "primitive_moves_per_version": 0,
        "shared_strict_receipts": 0, "continuing_receipts": 0,
        "terminal_receipts": 0, "different_next_writes": 0,
        "identical_full_prior_paths": 0, "matching_exchange_boundaries": 0,
        "matching_exchange_edit_sets": 0, "suffix_reconstructions": 0,
        "quiet_presentations": 0, "quiet_receiver_failures": 0,
        "active_quiet_complete_receipts": 0,
    }
    for case in packet["packed_cases"]:
        same(case["target"], [3, 5, 9, 17], "packed.target")
        paths, receipts = {}, {}
        for version in ("v1643", "v1653"):
            fields(case[version], "path receipts", version + ".fields")
            paths[version] = packed_path(case["start"], version)
            same(case[version]["path"], paths[version], version + ".full_path")
            for state in paths[version]:
                h = max([1] + diagnostics(decode(state, PACKED_PARENTS), PACKED_PARENTS))
                require(h in (3, 4), version + ".unit_cover_barrier")
            receipts[version] = strict_records(paths[version], version)
            same(case[version]["receipts"], receipts[version], version + ".complete_receipts_and_restarts")
        a, b = paths["v1643"], paths["v1653"]
        require(len(a) == len(b), "paired.path_length")
        counts["states_per_version"] += len(a)
        counts["primitive_moves_per_version"] += len(a) - 1
        same(a[::4], b[::4], "paired.exchange_boundaries")
        for begin in range(0, len(a) - 1, 4):
            def edit_set(path):
                return sorted(tuple(primitive(path[i], path[i + 1], PACKED_PARENTS)[key] for key in ("index", "vertex", "operation")) for i in range(begin, begin + 4))
            same(edit_set(a), edit_set(b), "paired.exchange_edit_set")
            counts["matching_exchange_boundaries"] += 1
            counts["matching_exchange_edit_sets"] += 1
        require(len(receipts["v1643"]) == len(receipts["v1653"]), "paired.receipt_count")
        for left, right in zip(receipts["v1643"], receipts["v1653"]):
            same(left["step"], right["step"], "paired.receipt_step")
            same(left["receipt"], right["receipt"], "paired.complete_receipt")
            step = left["step"]
            counts["shared_strict_receipts"] += 1
            counts["suffix_reconstructions"] += 2
            counts["identical_full_prior_paths"] += a[:step + 1] == b[:step + 1]
            if left["next_write"] is None:
                require(right["next_write"] is None, "paired.terminal")
                counts["terminal_receipts"] += 1
            else:
                require(right["next_write"] is not None, "paired.continuing")
                require(left["next_write"] != right["next_write"], "paired.different_next_write")
                counts["continuing_receipts"] += 1
                counts["different_next_writes"] += 1
    require(type(packet["quiet_cases"]) is list, "quiet.collection")
    permutations = []
    for case in packet["quiet_cases"]:
        require(type(case) is dict and type(case.get("permutation")) is list and all(type(x) is int for x in case["permutation"]), "quiet.permutation_type")
        permutations.append(tuple(case["permutation"]))
    require(len(permutations) == len(set(permutations)), "quiet.duplicate_presentation")
    require(set(permutations) == set(itertools.permutations(range(3))), "quiet.complete_universe")
    require(permutations == sorted(permutations), "quiet.lexicographic_order")
    for case in packet["quiet_cases"]:
        expected = expected_quiet(case["permutation"])
        same(case, expected, "quiet.exact_control")
        for state in expected["path"]:
            profile = diagnostics(decode(state, QUIET_PARENTS), QUIET_PARENTS)
            require(profile[0] == profile[1] == 2, "quiet.constant_profile")
        for before, after in zip(expected["path"], expected["path"][1:]):
            primitive(before, after, QUIET_PARENTS)
        require(expected["receipt"]["trigger"] is False, "quiet.trigger_false")
        require(expected["active_receipt"]["trigger"] is True, "quiet.active_trigger_true")
        same(expected["receipt"]["after"], expected["active_receipt"]["after"], "quiet.same_adopted_state")
        require(expected["receiver_first_change"] == 4 and not expected["quiet_receiver_unchanged"], "quiet.receiver_changes")
        counts["quiet_presentations"] += 1
        counts["quiet_receiver_failures"] += 1
        counts["active_quiet_complete_receipts"] += 2
    return {
        "schema": "native-exchange-verification/v1", "status": "PASS",
        "source_commit": SOURCE_COMMIT, "counts": counts,
        "native_bridge_status": "NOT_DERIVED",
        "complete_native_example_qualified": False,
        "scope": "24 packed API starts and the six transported fixed quiet controls; no full producer campaign or physical identification",
        "independence": "Separate set-based implementation; no original-module or primary import. Receipt specification and v16.53 role equations inspected before implementation.",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--results", type=Path, required=True)
    args = parser.parse_args()
    packet = json.loads((args.results / "PACKET.json").read_text())
    report = verify(packet)
    (args.results / "VERIFICATION.json").write_text(json.dumps(report, sort_keys=True, indent=2) + "\n")
    print(json.dumps(report, sort_keys=True))


if __name__ == "__main__":
    main()
