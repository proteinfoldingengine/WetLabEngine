"""Prospective complete producer for the P1 unique-overlap campaign."""
from collections import Counter
import hashlib
from itertools import permutations
import json
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
STOCK = ROOT / "demos" / "v16.52-recursive-ternary-composition"
sys.path.insert(0, str(STOCK))
import producer as p
import verifier as v

PRODUCER_BLOB = "90108c926299ca7cb66dca6acc4530bafcdb4a7e"
VERIFIER_BLOB = "93fb1a7f40e304fc8fd05767a086b912cf4288a6"
A = [99, 161, 289, 23, 11, 513]
B = [97, 163, 289, 23, 11, 513]
C = [99, 163, 289, 23, 11, 513]
GROUPS = ((1, 2, 3, 4), (5, 6, 7, 8), (9,))
Q = [2, 2, 3]
K = 6


def git_blob(path):
    data = path.read_bytes()
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


def frame(state, labels, sites):
    return [sum(((state[z] >> x) & 1) << i for i, x in enumerate(sites))
            for z in labels]


def row_bytes(row):
    return (json.dumps(row, sort_keys=True, separators=(",", ":")) + "\n").encode()


def deletion_contract():
    source_descendants = sum(1 << z for z in (2, 3, 4))
    receiver_mask = sum(1 << z for z in (5, 6, 7, 8))
    for target, deleted in ((A, 1), (B, 0)):
        assert [i for i, (x, z) in enumerate(zip(C, target)) if x != z] == [deleted]
        assert C[deleted] ^ target[deleted] == 1 << 1
        assert C[deleted] & source_descendants == 0
        assert all((x & receiver_mask) == (z & receiver_mask) for x, z in zip(C, target))
    return {
        "both_support_leaf_deletions": True,
        "receiver_unchanged": True,
        "source_descendant_mask": source_descendants,
        "receiver_mask": receiver_mask,
    }


def rejecting_controls():
    source_root = 1 << 1
    receiver_root = 1 << 5
    overlap_c = [z for z, mask in enumerate(C)
                 if mask & source_root and mask & receiver_root]
    assert overlap_c == [0, 1]
    # Execute the default presentation twice from the duplicated arm and
    # require identical anchor, receiver-return record, and endpoint.
    tree = p.TREES["F"]
    duplicated = []
    for state in (A, A):
        trace = []
        path = p.normalize(state, tree, K, Q, trace=trace)
        anchor = trace[0]
        boundary = next(x["end"] for x in trace
                        if x["kind"] == "child_normalization" and x["child"] == 5)
        holding = sorted(z for z in range(K) if path[boundary][z] >> 6 & 1)
        duplicated.append((anchor["pair"], anchor["label"], holding, path[-1]))
    assert duplicated[0] == duplicated[1]
    assert duplicated[0][:3] == ([0, 1], 0, [0])
    assert (C[3] & sum(1 << z for z in (2, 3, 4))) == ((1 << 2) | (1 << 4))
    receiver_substitution = A[:]
    receiver_substitution[0] ^= 1 << 6
    assert any(((x ^ y) & sum(1 << z for z in (5, 6, 7, 8)))
               for x, y in zip(A, receiver_substitution))
    return {
        "missing_deletion_unique_overlap": "REJECTED_TWO_LABEL_OVERLAP",
        "duplicated_arm_contrast": "REJECTED_BY_IDENTICAL_STOCK_RECORD_AND_ENDPOINT",
        "wrong_expected_label": "REJECTED_BY_EXACT_HOLDING_ASSERTION",
        "receiver_substitution": "REJECTED_CHANGED_RECEIVER_RESTRICTION",
        "delete_label_3_at_source_root": "REJECTED_NONLEAF_SUPPORT",
    }


def main():
    assert git_blob(STOCK / "producer.py") == PRODUCER_BLOB
    assert git_blob(STOCK / "verifier.py") == VERIFIER_BLOB
    tree = p.TREES["F"]
    for state in (A, B, C):
        assert v.profile_check(tree, K, state) == Q
    deletion = deletion_contract()
    controls = rejecting_controls()
    digest = hashlib.sha256()
    counts = Counter()
    defaults = None
    for child_order in permutations(range(3)):
        shape = tuple(tree[i] for i in child_order)
        ranks = [2] + [[2, 3][i] for i in child_order if i < 2]
        children = p.layout(shape)[0]
        source = children[child_order.index(0)]
        receiver = children[child_order.index(1)]
        for receiver_leaves in permutations((6, 7, 8)):
            sites = [0] + [x for i in child_order for x in
                           ((5,) + receiver_leaves if i == 1 else GROUPS[i])]
            first = sites.index(receiver_leaves[0])
            assert first == p.layout(shape)[receiver][0]
            expected = v.model(shape, ranks, K)[2]
            for labels in permutations(range(K)):
                counts[f"physical_first_{sites[first]}"] += 1
                arms = []
                endpoints = []
                for arm, physical in enumerate((A, B)):
                    start = frame(physical, labels, sites)
                    trace = []
                    assert v.profile_check(shape, K, start) == ranks
                    path = p.normalize(start, shape, K, ranks, trace=trace)
                    peaks = v.path_check(shape, K, ranks, path, start, expected)
                    anchor = trace[0]
                    assert anchor["kind"] == "anchor"
                    assert {children[i] for i in anchor["pair"]} == {source, receiver}
                    assert labels[anchor["label"]] == arm
                    boundary = next(x["end"] for x in trace
                                    if x["kind"] == "child_normalization"
                                    and x["child"] == receiver)
                    holding = sorted(z for i, z in enumerate(labels)
                                     if path[boundary][i] >> first & 1)
                    assert holding == [arm]
                    assert holding != [1 - arm]
                    endpoints.append(path[-1])
                    arms.append({
                        "arm": arm,
                        "physical_anchor_label": labels[anchor["label"]],
                        "physical_first_leaf": sites[first],
                        "holding_at_return": holding,
                        "primitive_edits": len(path) - 1,
                        "receiver_return": boundary,
                        "peaks": peaks,
                    })
                assert endpoints[0] == endpoints[1] == expected
                row = {
                    "child_order": child_order,
                    "receiver_leaves": receiver_leaves,
                    "labels": labels,
                    "arms": arms,
                    "endpoint": expected,
                }
                digest.update(row_bytes(row))
                if child_order == (0, 1, 2) and receiver_leaves == (6, 7, 8) \
                        and labels == tuple(range(K)):
                    defaults = [[x["primitive_edits"], x["receiver_return"], x["peaks"]]
                                for x in arms]
                counts["presentation_pairs"] += 1
    assert counts["presentation_pairs"] == 25920
    assert [counts[f"physical_first_{z}"] for z in (6, 7, 8)] == [8640] * 3
    assert defaults == [[13, 7, [1, 1, 1]], [35, 11, [1, 1, 1]]]
    report = {
        "campaign": "p1_unique_overlap_no_root_priority_v1",
        "workflow_sha": os.environ.get("GITHUB_SHA"),
        "stock_blobs": {"producer": PRODUCER_BLOB, "verifier": VERIFIER_BLOB},
        "deletion_contract": deletion,
        "domain": {
            "presentation_pairs": counts["presentation_pairs"],
            "physical_first_leaf_counts": {str(z): counts[f"physical_first_{z}"]
                                           for z in (6, 7, 8)},
        },
        "default_summaries": defaults,
        "canonical_rows_sha256": digest.hexdigest(),
        "rejecting_controls": controls,
        "verdict": "PASS",
        "scope": "bounded necessary mathematics; native physical bridge not derived",
    }
    print(json.dumps(report, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()

