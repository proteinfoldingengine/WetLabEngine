"""Replay initialized original units at every full-copy midpoint of the v16.52 campaign.

Run with the path to the archived v16.52 demo as the only argument.
The sibling observer pins the producer, independent verifier, and campaign certificate.
"""
from collections import Counter
import gzip
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "locked_clearance"))
from provenance import certificate, original, producer, verifier


def initial_owners(rows, size):
    # A site bit names an original's birthplace within its own role.
    return [[mask & (1 << site) for site in range(size)] for mask in rows]


def transfer(owners, event, parents):
    role, site = event["label"], event["site"]
    if event["sign"] == "+":
        assert owners[role][site] == 0
        return
    parent = parents[site]
    payload = owners[role][site]
    assert owners[role][parent] & payload == 0
    owners[role][site] = 0
    owners[role][parent] |= payload


def timing(first_anchor, index):
    if first_anchor is None:
        return "no_anchor_in_call"
    return "before_first_anchor" if index < first_anchor else "after_first_anchor"


def midpoint_counts():
    cases = json.loads(gzip.decompress(certificate.read_bytes()))["cases"]
    assert len(cases) == 7236
    counts = {name: Counter() for name in
              ("before_first_anchor", "after_first_anchor", "no_anchor_in_call")}
    mixed_counts = Counter()
    examples = {}
    seen_edits = 0
    for case_id, case in enumerate(cases):
        spec = case["spec"]
        tree = verifier.SHAPES[spec["tree"]]
        path = case["path"]
        assert case["failure"] is None
        nodes = producer.layout(tree)
        _, parents, _ = verifier.topology(tree)
        _, start, end = verifier.model(tree, spec["q"], spec["k"],
                                      spec["permutation"], spec["mode"])
        verifier.path_check(tree, spec["k"], spec["q"], path, start, end)
        events, anchors = original(case, tree)
        first_anchor = anchors[0][0] if anchors else None
        seen_edits += len(events)
        owners = initial_owners(start, len(nodes))
        # Compare within a case only. Distinct supplied runs are never pooled as twins.
        directions = {}
        mixed = set()
        for index, event in enumerate(events):
            if event["primitive"] == "replace_role" and event["sign"] == "-":
                previous = events[index - 1]
                if previous["sign"] == "+" and previous["invocation"] == event["invocation"]:
                    old, new = event["source"], event["destination"]
                    root, used = event["operand_root"], event["used"]
                    region = producer.vertices(nodes, root)
                    scope = sum(1 << site for site in region)
                    mask = sum(1 << site for site in used)
                    assert path[index][old] & scope == path[index][new] & scope == mask
                    assert event["site"] == used[-1] and root == used[0]
                    assert not any(owners[new][site] for site in region)
                    positive = any(owners[old][site] for site in region)
                    root_mass = owners[old][root]
                    assert positive == bool(root_mass) == bool(root_mass & (1 << root))
                    phase = timing(first_anchor, index)
                    stats = counts[phase]
                    stats["midpoints"] += 1
                    at_cut = bool(owners[old][event["site"]])
                    assert positive or not at_cut
                    kind = "empty_entire_scope"
                    if positive:
                        kind = "positive_first_loss" if at_cut else "positive_only_elsewhere"
                    stats[kind] += 1
                    begin, finish = index - len(used), index + len(used)
                    assert begin >= 0 and finish < len(path)
                    assert timing(first_anchor, begin) == timing(first_anchor, finish - 1)
                    assert path[begin][new] & scope == path[finish][old] & scope == 0
                    if not positive:
                        # No transfer can occur in either direction on this support.
                        # All four legs use only these two locally empty rows.
                        reverse = []
                        producer.replace_role(path[finish][:], nodes, root, new, old, reverse)
                        assert reverse == path[begin:finish][::-1]
                        stats["verified_empty_inverse"] += 1
                    witness = dict(case=case_id, midpoint=index, first_anchor=first_anchor,
                                   scope_root=root, next_site=event["site"], removed=old,
                                   gained=new, root_mass=root_mass.bit_count(),
                                   first_loss_mass=owners[old][event["site"]].bit_count())
                    examples.setdefault(phase + "_" + kind, witness)
                    key = (tuple(path[index]), tuple(tuple(row) for row in owners),
                           root, tuple(sorted((old, new))))
                    earlier = directions.setdefault(key, {})
                    for (prior_phase, prior_role), prior in earlier.items():
                        if prior_role == old:
                            continue
                        phase_pair = prior_phase + "__" + phase
                        if (key, phase_pair) not in mixed:
                            mixed.add((key, phase_pair))
                            mixed_counts[phase_pair] += 1
                            examples.setdefault("opposite_" + phase_pair, [prior, witness])
                    earlier.setdefault((phase, old), witness)
            transfer(owners, event, parents)
        for birth_mask, row in zip(start, owners):
            assert sum(row) == birth_mask
            assert sum(m.bit_count() for m in row) == birth_mask.bit_count()
    assert sum(s["midpoints"] for s in counts.values()) == 48969
    assert seen_edits == 263927
    phase_pairs = [
        ("before_first_anchor", "before_first_anchor"),
        ("before_first_anchor", "after_first_anchor"),
        ("after_first_anchor", "after_first_anchor"),
        ("no_anchor_in_call", "no_anchor_in_call")]
    return dict(verified_paths=len(cases), physical_edits=seen_edits, counts=counts,
                opposite_direction_classes={a + "__" + b: mixed_counts[a + "__" + b]
                                            for a, b in phase_pairs}, examples=examples)


if __name__ == "__main__":
    print(json.dumps(midpoint_counts(), indent=2, sort_keys=True))
