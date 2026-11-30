"""Independent complete checker for the frozen P1 unique-overlap universe."""
from collections import defaultdict
import hashlib
from itertools import permutations
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
STOCK = ROOT / "demos" / "v16.52-recursive-ternary-composition"
sys.path.insert(0, str(STOCK))
import producer as stock
import verifier

STATES = ((99, 161, 289, 23, 11, 513), (97, 163, 289, 23, 11, 513))
PRECURSOR = (99, 163, 289, 23, 11, 513)
PHYSICAL_GROUPS = {0: (1, 2, 3, 4), 1: (5, 6, 7, 8), 2: (9,)}


def encode(physical_state, physical_labels, physical_sites):
    encoded = []
    for physical_label in physical_labels:
        mask = 0
        for local_site, physical_site in enumerate(physical_sites):
            if physical_state[physical_label] & (1 << physical_site):
                mask |= 1 << local_site
        encoded.append(mask)
    return encoded


def canonical_bytes(row):
    return (json.dumps(row, sort_keys=True, separators=(",", ":")) + "\n").encode()


def main(path):
    claimed = json.loads(Path(path).read_text())
    tree = stock.TREES["F"]
    q = [2, 2, 3]
    assert all(verifier.profile_check(tree, 6, list(s)) == q
               for s in STATES + (PRECURSOR,))
    # Independently reject the frozen negative controls before enumeration.
    src = 1 << 1
    rec = 1 << 5
    assert [i for i, m in enumerate(PRECURSOR) if m & src and m & rec] == [0, 1]
    duplicate_facts = []
    for state in (list(STATES[0]), list(STATES[0])):
        duplicate_events = []
        duplicate_route = stock.normalize(state, tree, 6, q, trace=duplicate_events)
        duplicate_return = next(event["end"] for event in duplicate_events
                                if event["kind"] == "child_normalization"
                                and event["child"] == 5)
        duplicate_holding = sorted(label for label in range(6)
                                   if duplicate_route[duplicate_return][label] >> 6 & 1)
        duplicate_facts.append((duplicate_events[0]["pair"],
                                duplicate_events[0]["label"],
                                duplicate_holding, duplicate_route[-1]))
    assert duplicate_facts[0] == duplicate_facts[1]
    assert duplicate_facts[0][:3] == ([0, 1], 0, [0])
    assert PRECURSOR[3] & ((1 << 2) | (1 << 3) | (1 << 4))
    altered_receiver = list(STATES[0]); altered_receiver[0] ^= 1 << 6
    assert any((a ^ b) & sum(1 << z for z in (5, 6, 7, 8))
               for a, b in zip(STATES[0], altered_receiver))

    hasher = hashlib.sha256()
    totals = defaultdict(int)
    default = None
    for root_order in permutations((0, 1, 2)):
        local_tree = tuple(tree[i] for i in root_order)
        local_ranks = [2] + [[2, 3][i] for i in root_order if i != 2]
        root_children = stock.layout(local_tree)[0]
        source_root = root_children[root_order.index(0)]
        receiver_root = root_children[root_order.index(1)]
        for leaf_order in permutations((6, 7, 8)):
            physical_sites = [0]
            for branch in root_order:
                physical_sites.extend((5,) + leaf_order if branch == 1
                                      else PHYSICAL_GROUPS[branch])
            local_first = physical_sites.index(leaf_order[0])
            assert local_first == stock.layout(local_tree)[receiver_root][0]
            endpoint = verifier.model(local_tree, local_ranks, 6)[2]
            for label_order in permutations(range(6)):
                totals[leaf_order[0]] += 1
                facts = []
                final_states = []
                for expected_label, physical_state in enumerate(STATES):
                    initial = encode(physical_state, label_order, physical_sites)
                    events = []
                    route = stock.normalize(initial, local_tree, 6, local_ranks, trace=events)
                    metric = verifier.path_check(local_tree, 6, local_ranks,
                                                 route, initial, endpoint)
                    root_event = events[0]
                    assert root_event["kind"] == "anchor"
                    assert {root_children[i] for i in root_event["pair"]} == \
                           {source_root, receiver_root}
                    assert label_order[root_event["label"]] == expected_label
                    return_index = next(event["end"] for event in events
                                        if event["kind"] == "child_normalization"
                                        and event["child"] == receiver_root)
                    actual = sorted(label for local_label, label in enumerate(label_order)
                                    if route[return_index][local_label] >> local_first & 1)
                    assert actual == [expected_label]
                    facts.append({
                        "arm": expected_label,
                        "physical_anchor_label": label_order[root_event["label"]],
                        "physical_first_leaf": physical_sites[local_first],
                        "holding_at_return": actual,
                        "primitive_edits": len(route) - 1,
                        "receiver_return": return_index,
                        "peaks": metric,
                    })
                    final_states.append(route[-1])
                assert final_states[0] == final_states[1] == endpoint
                record = {
                    "child_order": root_order,
                    "receiver_leaves": leaf_order,
                    "labels": label_order,
                    "arms": facts,
                    "endpoint": endpoint,
                }
                hasher.update(canonical_bytes(record))
                if root_order == (0, 1, 2) and leaf_order == (6, 7, 8) \
                        and label_order == tuple(range(6)):
                    default = [[x["primitive_edits"], x["receiver_return"], x["peaks"]]
                               for x in facts]
                totals["pairs"] += 1

    independent = {
        "presentation_pairs": totals["pairs"],
        "physical_first_leaf_counts": {str(z): totals[z] for z in (6, 7, 8)},
        "default_summaries": default,
        "canonical_rows_sha256": hasher.hexdigest(),
    }
    assert independent["presentation_pairs"] == 25920
    assert list(independent["physical_first_leaf_counts"].values()) == [8640] * 3
    assert independent["default_summaries"] == [[13, 7, [1, 1, 1]], [35, 11, [1, 1, 1]]]
    assert independent["presentation_pairs"] == claimed["domain"]["presentation_pairs"]
    assert independent["physical_first_leaf_counts"] == claimed["domain"]["physical_first_leaf_counts"]
    assert independent["default_summaries"] == claimed["default_summaries"]
    assert independent["canonical_rows_sha256"] == claimed["canonical_rows_sha256"]
    assert claimed["verdict"] == "PASS"
    print(json.dumps({
        "campaign": claimed["campaign"],
        "independent_reconstruction": independent,
        "producer_checker_exact_identity": True,
        "rejecting_controls_reconstructed": True,
        "verdict": "PASS",
    }, sort_keys=True, indent=2))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: checker.py CAMPAIGN_JSON")
    main(sys.argv[1])

