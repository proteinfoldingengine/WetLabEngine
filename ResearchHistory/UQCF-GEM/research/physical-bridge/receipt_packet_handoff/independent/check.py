#!/usr/bin/env python3
"""Reconstruct the complete frozen universe without importing primary/source.

The sole non-stdlib dependency is this reviewer's independent_model.py.
PRIMARY.json is treated as an untrusted scientific certificate. Metadata about
source identities is checked against this reviewer's pinned original manifest.
"""

import argparse
import copy
import hashlib
import json
from pathlib import Path

from independent_model import (
    ARMS, CHILDREN, LEAF, PARENTS, atomic_from, case, certificate,
    factor_receipt, project, receipt, roots, strict_equal, universe_keys,
)

HERE = Path(__file__).resolve().parent
SCOPE = "254bc28d54d5913bb3c35545c6708d0ea477841a"
SOURCE = "0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8"
REPLAY_FILES = {
    "source/v16.26/engine.py", "source/v16.26/verify.py",
    "source/v16.54/model.py", "source/v16.54/mechanisms.py",
    "source/v16.54/verifier.py",
}


def serial(value):
    return json.dumps(value, indent=2, sort_keys=True) + "\n"


def reject_duplicate_keys(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError("duplicate JSON dictionary key: " + key)
        out[key] = value
    return out


def load_json(path):
    return json.loads(path.read_text(), object_pairs_hook=reject_duplicate_keys)


def expected_record(permutation, arm):
    r = receipt(permutation, arm)
    states = roots(permutation)
    before, after = project(r["before"]), project(r["after"])
    q = r["tau_before"]
    minimal = certificate(permutation, arm)
    path = minimal["path"]
    previous_indices = [i for i, vertex in enumerate(path) if vertex == before]
    current_indices = [i for i, vertex in enumerate(path) if vertex == after]
    if arm == "quiet":
        direction = "stationary"
        direct_clip = {"outcome": "returned", "path": [before, after], "layers": []}
    else:
        direction = "reverse" if permutation[1] < permutation[2] else "forward"
        direct_clip = {"outcome": "raised", "exception": "AssertionError", "message": ""}
    controls = {
        "direct_clip": direct_clip,
        "default_shadow": states["E"] if permutation[1] < permutation[2] else states["A"],
        "ordered_shadow": states["E"],
        "reverse_shadow": states["A"],
        "swapped_cap": {
            "case": case(permutation, arm, True, 3-q),
            "output": certificate(permutation, arm, True, 3-q),
            "route_verifier_errors": [],
            "cap_matches_receipt": False,
            "status": "unauthenticated-cap audit counterfactual",
        },
    }
    if arm == "active":
        oriented = [states["A"], states["B"], states["E"]]
        compensated = atomic_from(permutation, [1, 31, 47], 2, LEAF)
        controls["supplied_endpoint_clip"] = {
            "supplied_endpoint": states["E"],
            "result": {
                "outcome": "returned", "path": oriented,
                "layers": [{"peak": 2, "before": 3, "after": 3}],
            },
        }
        controls["compensated_loss"] = {
            "harness_oriented_path": oriented,
            "receipt": compensated,
            "original_verifier": [0, False],
            "matches_reconstructed_endpoint": True,
            "same_edit_identifiers": True,
            "same_typed_receipt": False,
            "status": "audit orientation and full-state reconstruction; no native adopter",
        }
    return {
        "key": {"arm": arm, "permutation": permutation},
        "receipt": r,
        "factor_receipt": factor_receipt(r),
        "receipt_verification": {"atomic": [0, arm == "active"], "factor": True},
        "projection": {"parent": 0, "children": CHILDREN, "before": before, "after": after},
        "case_minimal": case(permutation, arm),
        "output_minimal": minimal,
        "minimal_route_verifier_errors": ["malformed or invalid certificate: KeyError: 'a'"],
        "case_validation": case(permutation, arm, True),
        "output_validation": certificate(permutation, arm, True),
        "route_verifier_errors": [],
        "same_scientific_output": True,
        "input_case_unchanged": True,
        "audit_analysis": {
            "before_indices": previous_indices,
            "after_indices": current_indices,
            "direction": direction,
            "native_orientation_performed": False,
            "native_full_state_adoption_performed": False,
        },
        "controls": controls,
    }


def expected_document(source_scope):
    all_sources = load_json(HERE / "EXPECTED_SOURCES.json")
    assert len(all_sources) == 20
    assert len({r["file"] for r in all_sources}) == 20
    sources = all_sources if source_scope == "full" else [row for row in all_sources if row["file"] in REPLAY_FILES]
    keys = universe_keys()
    return {
        "schema": "receipt-packet-route-primary/v1",
        "scope_commit": SCOPE,
        "source_commit": SOURCE,
        "source_identities": sources,
        "domain": {
            "parents": PARENTS,
            "before_masks": {arm: data["before"] for arm, data in ARMS.items()},
            "source_indices": {arm: data["source"] for arm, data in ARMS.items()},
            "lost_leaf": LEAF,
            "permutations": [k["permutation"] for k in keys if k["arm"] == "active"],
            "permutation_convention": "old view index i becomes permutation[i]",
            "record_count": 12,
        },
        "records": [expected_record(k["permutation"], k["arm"]) for k in keys],
        "failures": [],
        "scope": {
            "cross_version_composition": "audit wiring",
            "route_constructor": "unchanged original M1 layers",
            "original_campaign_reproduced": False,
            "complete_native_example_qualified": False,
            "native_bridge_status": "NOT_DERIVED",
        },
    }


def canonical_document(document):
    answer = copy.deepcopy(document)
    answer["source_identities"] = sorted(answer["source_identities"], key=lambda r: r["file"])
    return answer


def validate(document, expected):
    # Source-file listing order alone is semantically irrelevant. All scientific
    # identity records, serialized order and data fields are exact.
    strict_equal(canonical_document(document), expected)


def put(document, path, value):
    cursor = document
    for key in path[:-1]:
        cursor = cursor[key]
    cursor[path[-1]] = value


def negative_controls(document, expected):
    trials = []

    def register(name, change):
        corrupted = copy.deepcopy(document)
        change(corrupted)
        try:
            validate(corrupted, expected)
        except (ValueError, KeyError, TypeError, IndexError) as exc:
            trials.append({"name": name, "rejected": True, "reason": str(exc)})
        else:
            raise AssertionError("independent checker admitted corruption: " + name)

    register("missing identity", lambda d: d["records"].pop())
    register("duplicate replacing last identity", lambda d: d["records"].__setitem__(-1, copy.deepcopy(d["records"][0])))
    register("quiet receipt substituted into active identity", lambda d: put(d, ["records", 0, "receipt"], copy.deepcopy(d["records"][1]["receipt"])))
    register("wrong source address", lambda d: put(d, ["records", 0, "receipt", "index"], 0))
    register("false local trigger", lambda d: put(d, ["records", 0, "receipt", "trigger"], False))
    register("wrong retained old cap", lambda d: put(d, ["records", 0, "receipt", "tau_before"], 2))
    register("unbound constructor cap", lambda d: put(d, ["records", 0, "case_validation", "identity", 1, "q"], 2))
    register("changed receiver path", lambda d: d["records"][0]["output_minimal"]["path"][0][2].append(0))
    register("inverse route promoted as native orientation", lambda d: put(d, ["records", 0, "audit_analysis", "native_orientation_performed"], True))
    register("false native full-state adoption", lambda d: put(d, ["records", 0, "audit_analysis", "native_full_state_adoption_performed"], True))
    register("new diagnostic claimed as old campaign", lambda d: put(d, ["scope", "original_campaign_reproduced"], True))
    register("complete example falsely qualified", lambda d: put(d, ["scope", "complete_native_example_qualified"], True))
    register("false source provenance", lambda d: put(d, ["source_identities", 0, "git_blob"], "0" * 40))
    register("minimal malformed case promoted to verified", lambda d: put(d, ["records", 0, "minimal_route_verifier_errors"], []))
    register("compensated loss substituted for authentic receipt", lambda d: put(d, ["records", 0, "controls", "compensated_loss", "same_typed_receipt"], True))
    register("swapped cap falsely authenticated", lambda d: put(d, ["records", 0, "controls", "swapped_cap", "cap_matches_receipt"], True))
    register("integer substituted for boolean claim", lambda d: put(d, ["records", 0, "input_case_unchanged"], 1))
    return trials


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--primary", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--source-scope", choices=("full", "replay-only"), default="full")
    args = parser.parse_args()
    expected = expected_document(args.source_scope)
    supplied = load_json(args.primary)
    validate(supplied, expected)
    controls = negative_controls(supplied, expected)
    scientific = expected["records"]
    doc = {
        "schema": "receipt-packet-route-independent/v1",
        "scope_commit": SCOPE,
        "source_commit": SOURCE,
        "source_scope": args.source_scope,
        "status": "PASS",
        "original_or_primary_modules_imported": False,
        "method": "exhaustive bit-mask occurrence covers and closed-form three-root route; exact full-object equality",
        "complete_canonical_identities": [r["key"] for r in scientific],
        "record_count": 12,
        "original_source_identity_count": len(expected["source_identities"]),
        "full_scientific_record_sha256": hashlib.sha256(serial(scientific).encode()).hexdigest(),
        "primary_sha256": hashlib.sha256(args.primary.read_bytes()).hexdigest(),
        "active_forward": sum(r["audit_analysis"]["direction"] == "forward" for r in scientific),
        "active_reverse": sum(r["audit_analysis"]["direction"] == "reverse" for r in scientific),
        "quiet_singletons": sum(r["key"]["arm"] == "quiet" and len(r["output_minimal"]["path"]) == 1 for r in scientific),
        "active_live_input_absent": sum(r["key"]["arm"] == "active" and not r["audit_analysis"]["after_indices"] for r in scientific),
        "compensated_loss_changes_typed_receipt": 6,
        "minimal_route_certificates_malformed": 12,
        "validation_route_certificates_accepted": 12,
        "swapped_cap_diagnostics": 12,
        "rejection_controls": controls,
        "rejection_count": len(controls),
        "scope": {
            "endpoint_free_conditional_route_construction": True,
            "native_invocation_derived": False,
            "native_orientation_derived": False,
            "native_full_state_adoption_derived": False,
            "complete_native_example_qualified": False,
            "native_bridge_status": "NOT_DERIVED",
            "earlier_quiet_families_recertified": False,
            "source_trace_independently_reexecuted": False,
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(serial(doc))
    print(json.dumps({"status": "PASS", "records": 12, "rejections": len(controls), "source_scope": args.source_scope}, sort_keys=True))


if __name__ == "__main__":
    main()
