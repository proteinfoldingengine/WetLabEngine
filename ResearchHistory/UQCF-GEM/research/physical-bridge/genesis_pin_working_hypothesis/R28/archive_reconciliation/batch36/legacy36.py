"""Batch 36. Reconcile the v16.54 certificate, audit and independent acceptance.

Use byte-exact files from the frozen archive. Arguments, in order, are
CERTIFICATION.json, evidence/receipts/actual-merge-audit.json and
INDEPENDENT_ACTUAL_MERGE_AUDIT_REVIEW.md. No network or campaign execution.
The last section counts planned operations, not observed run outcomes.
"""
import hashlib
import json
from math import comb
from pathlib import Path
import sys


def load(path, expected):
    raw = Path(path).read_bytes()
    git = hashlib.sha1(b"blob %d\0" % len(raw) + raw).hexdigest()
    if git != expected:
        raise ValueError(f"Wrong archived bytes for {path} (got {git})")
    return raw, hashlib.sha256(raw).hexdigest()


def reconcile(cert_path, receipt_path, review_path):
    raw, _ = load(cert_path, "f4a437eb13e204bd00912744cb3ee644bf7c710f")
    cert = json.loads(raw)
    raw, digest = load(receipt_path, "53d80e6de20c130222e169469fde71cdeef25c55")
    receipt = json.loads(raw)
    raw, signed = load(review_path, "8b2006b107ad3a0a8fbcc44fac919561048b12ae")
    review = raw.decode("utf-8")
    info = cert["independent_acceptance"]
    assert info["report_sha256"] == signed and info["verdict"] == "ACCEPT"
    assert not info["outstanding_findings"] and "ACCEPT the durable" in review
    audit = cert["durable_audit_receipt"]
    assert audit["sha256"] == digest and digest in review and audit["commit"] in review
    assert cert["status"] == "CLOSED/CERTIFIED" and receipt["status"] == "AUDIT_VERIFIED"
    obj, run, checks = (receipt[key] for key in ("objects", "execution", "verification"))
    assert cert["universal_higher_floor"] == receipt["universal_higher_floor"] == "OPEN"
    assert obj["universal_higher_floor"] == "OPEN" and "remains **OPEN**" in review
    merge = cert["actual_merge"]
    assert obj["pr"] == merge["pr"] == 102
    assert obj["base"] == cert["verified_integrated_parent"]
    assert [obj["base"], obj["head"]] == obj["actual_ordered_parents"] == merge["ordered_parents"]
    assert obj["actual_merge_tree"] == obj["head_tree"] == merge["tree"]
    assert merge["sha"] == obj["actual_merge_sha"] == run["scientific_sha"] == run["workflow_sha"]
    assert obj["reviewed_source_manifest_sha256"] == cert["reviewed_source_manifest_canonical_sha256"]
    assert run["conclusion"] == "success" and run["run"] == merge["run"]
    assert receipt["aggregation"]["run"] == merge["aggregation_run"]
    assert receipt["publication"]["run"] == merge["preservation_run"]
    assert receipt["publication"]["status"] == receipt["aggregation"]["status"] == "PASS"
    fresh = cert["fresh_reproduction"]
    assert fresh["run"] == checks["reference_run"] and fresh["source"] == obj["source"]
    assert cert["primary"]["source"] != fresh["source"]
    assert fresh["status"] == checks["reproduction"] == "BYTE_IDENTICAL"
    manifest = cert["scientific_manifest_sha256"]
    assert manifest == checks["scientific_manifest_sha256"]
    for field in [manifest, *merge["ordered_parents"], merge["sha"], merge["tree"],
                  receipt["publication"]["commit"]]:
        assert field in review
    assert run["development_controls"] == cert["development_controls"] == 83
    assert run["complete_domain_shards"] == cert["domain_shards"] == 8
    assert run["inherited_checks"] == cert["complete_inherited_checks"] == 1193
    assert checks["actual_scientific_files"] == cert["scientific_files"] == 77
    assert checks["original_archives"] == checks["archive_crcs"] == 9
    assert checks["git_blobs"] == checks["publication_manifest_files"] + 1 == 34
    assert checks["actual_merge_bindings"] == 8 and checks["source_files_per_binding"] == 20
    return {
        "stage": cert["stage"], "scope": cert["scope"],
        "universal_higher_floor": cert["universal_higher_floor"],
        "runs_in_order": [cert["primary"]["run"], fresh["run"], run["run"]],
        "recorded_merge_controls": run["development_controls"],
        "recorded_inherited_checks": run["inherited_checks"],
        "recorded_shards": run["complete_domain_shards"],
        "recorded_scientific_files": checks["actual_scientific_files"],
        "recorded_manifest_sha256": manifest, "verified_receipt_sha256": digest,
    }


def planned():
    # PROSPECTIVE_VALIDATION_PLAN.md section 3. M6 retains each transformation
    # index (r shifts times two palette orientations) even when endpoints coincide.
    sizes = [comb(h + q - 2, h) for h in (2, 3) for q in (3, 4)]
    refuse = sum(2 * (2 * n - 1) for n in sizes)
    transfer = sum(2 * (2 * n) for n in sizes)
    # M8 has 3 or 5 initially active labels, each paired with three lengths.
    # M9 uses one (shift, reversal) = (1, 1) per (h, q) at r = 2N.
    return {"M6_prescribed_guard_refusals": refuse, "M6_guard_transfers": transfer,
            "M6_operation_identities": refuse + transfer,
            "M8_loops": (3 + 5) * 3, "M9_star_lifts": len(sizes)}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    report = reconcile(*sys.argv[1:])
    report["planned_counts_only"] = planned()
    print(json.dumps(report, indent=2, sort_keys=True))
