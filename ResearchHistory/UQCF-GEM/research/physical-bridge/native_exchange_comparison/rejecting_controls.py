"""Genuine corrupted-evidence controls for independent_verify.py.

Every mutation is applied to a fresh in-memory copy of the exact baseline.
Each recorded RFC6902-style patch, together with PACKET.json, reconstructs the
complete rejected evidence.  No archived source or primary implementation is
imported.  The on-disk baseline is never modified and is verified again at end.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
from pathlib import Path

from independent_verify import verify


def canonical(value):
    return (json.dumps(value, sort_keys=True, indent=2) + "\n").encode()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def parts(pointer):
    if not pointer.startswith("/"):
        raise ValueError("control.invalid_pointer")
    return [piece.replace("~1", "/").replace("~0", "~") for piece in pointer[1:].split("/")]


def at(document, pointer):
    value = document
    for piece in parts(pointer):
        value = value[int(piece)] if type(value) is list else value[piece]
    return value


def apply(document, patches):
    """Apply exactly the RFC6902 operations used by this control suite."""
    for patch in patches:
        pieces = parts(patch["path"])
        parent = document
        for piece in pieces[:-1]:
            parent = parent[int(piece)] if type(parent) is list else parent[piece]
        key = pieces[-1]
        operation = patch["op"]
        if operation == "remove":
            if type(parent) is list:
                parent.pop(int(key))
            else:
                del parent[key]
        elif operation in ("replace", "copy"):
            value = copy.deepcopy(at(document, patch["from"])) if operation == "copy" else copy.deepcopy(patch["value"])
            if type(parent) is list:
                if operation == "copy":
                    parent.insert(len(parent) if key == "-" else int(key), value)
                else:
                    parent[int(key)] = value
            else:
                if operation == "replace" and key not in parent:
                    raise ValueError("control.replace_missing_key")
                parent[key] = value
        else:
            raise ValueError("control.unsupported_operation")
    return document


def replace(path, value):
    return {"op": "replace", "path": path, "value": value}


def remove(path):
    return {"op": "remove", "path": path}


def copied(source, destination):
    return {"op": "copy", "from": source, "path": destination}


def specifications(packet):
    continuing = next(i for i, case in enumerate(packet["packed_cases"]) if any(record["next_write"] is not None for record in case["v1643"]["receipts"]))
    record_index = next(i for i, record in enumerate(packet["packed_cases"][continuing]["v1643"]["receipts"]) if record["next_write"] is not None)
    terminal = next(i for i, case in enumerate(packet["packed_cases"]) if case["v1643"]["receipts"])
    terminal_record = len(packet["packed_cases"][terminal]["v1643"]["receipts"]) - 1
    c = f"/packed_cases/{continuing}"
    r = f"{c}/v1643/receipts/{record_index}"
    t = f"/packed_cases/{terminal}/v1643/receipts/{terminal_record}"
    original = at(packet, r)
    same_receipt_guard = "v1643.complete_receipts_and_restarts"
    controls = []

    def add(name, description, guard, *patches):
        controls.append({"name": name, "description": description, "expected_guard": guard, "patch": list(patches)})

    add("schema_substitution", "Replace the evidence schema identity.", "packet.schema", replace("/schema", "native-exchange-comparison/v2"))
    add("source_commit_substitution", "Attribute the same paths to a different source archive.", "packet.source_commit", replace("/source_commit", "0" * 40))
    add("producer_execution_overclaim", "Falsely claim that the complete public producer campaigns were executed.", "packet.scope", replace("/scope/public_producer_executed", True))
    add("physical_identification_overclaim", "Falsely claim that the source indexed target has an earned physical identification.", "packet.scope", replace("/scope/physical_identification", True))
    add("packed_missing_start", "Omit one member of the exact 24-start universe.", "packed.complete_universe", remove("/packed_cases/0"))
    add("packed_duplicate_start", "Duplicate a valid start rather than reconstruct the exact universe.", "packed.duplicate_start", copied("/packed_cases/0", "/packed_cases/-"))
    add("packed_start_substitution", "Replace one packed permutation by a root-only first row.", "packed.complete_universe", replace("/packed_cases/0/start/0", 1))
    add("packed_order_changed", "Preserve all identities but violate the frozen lexicographic order.", "packed.lexicographic_order", copied("/packed_cases/0", "/packed_cases/2"), remove("/packed_cases/0"))
    add("target_substitution", "Replace the internally indexed canonical target by a different packed endpoint.", "packed.target", replace("/packed_cases/0/target", [3, 5, 17, 9]))
    add("v1643_path_truncated", "Delete the final adopted state of a nontrivial original path.", "v1643.full_path", remove(f"{c}/v1643/path/{len(at(packet, c + '/v1643/path')) - 1}"))
    add("v1653_aggregate_for_primitive", "Hide the first adopted intermediate state, presenting a two-write aggregate as one step.", "v1653.full_path", remove(f"{c}/v1653/path/1"))
    add("false_identical_prior_history", "Replace the v16.53 path by the v16.43 path while retaining the same start and endpoint.", "v1653.full_path", copied(f"{c}/v1643/path", f"{c}/v1653/path"))
    add("strict_receipt_omitted", "Omit an authentic strict closing loss receipt.", same_receipt_guard, remove(r))
    add("strict_receipt_duplicated", "Duplicate an authentic receipt without an extra transition.", same_receipt_guard, copied(r, f"{c}/v1643/receipts/-"))
    add("receipt_wrong_step", "Bind the complete receipt to the wrong after-state index.", same_receipt_guard, replace(r + "/step", original["step"] - 1))
    add("receipt_wrong_source", "Change the source row in a complete loss receipt.", same_receipt_guard, replace(r + "/receipt/index", (original["receipt"]["index"] + 1) % 4))
    add("receipt_wrong_loss", "Change which leaf was lost while retaining the recorded states.", same_receipt_guard, replace(r + "/receipt/leaf", 1 + original["receipt"]["leaf"] % 4))
    add("receipt_wrong_before", "Erase one source row from the complete pre-loss holding table.", same_receipt_guard, replace(r + "/receipt/before/0", [0]))
    add("receipt_wrong_after", "Insert a leaf in the complete adopted holding table.", same_receipt_guard, replace(r + "/receipt/after/0", [0, 1, 2, 3, 4]))
    add("receipt_wrong_provenance", "Substitute the receipt genesis identity.", same_receipt_guard, replace(r + "/receipt/genesis", "unrelated-genesis"))
    add("receipt_wrong_version", "Attribute the receipt contract to a different version.", same_receipt_guard, replace(r + "/receipt/version", "16.27"))
    add("receipt_trigger_suppressed", "Turn an independently reconstructed active local trigger off.", same_receipt_guard, replace(r + "/receipt/trigger", False))
    add("receipt_wrong_local_cover", "Replace tau_before=3 by 4 at a strict closing loss.", same_receipt_guard, replace(r + "/receipt/tau_before", 4))
    add("receipt_wrong_global_cover", "Replace h_after=4 by 3 while leaving the adopted state unchanged.", same_receipt_guard, replace(r + "/receipt/h_after", 3))
    add("next_write_wrong_receiver", "Redirect the reported next primitive to a different row.", same_receipt_guard, replace(r + "/next_write/index", (original["next_write"]["index"] + 1) % 4))
    add("continuation_falsely_terminal", "Declare a continuing strict receipt terminal.", same_receipt_guard, replace(r + "/next_write", None))
    add("restarted_suffix_corrupted", "Alter a holding inside the independently reconstructed restart suffix.", same_receipt_guard, replace(r + "/restart_path/1/0", 1))
    add("terminal_suffix_extended", "Add an extra adopted state after the canonical endpoint.", same_receipt_guard, copied(t + "/restart_path/0", t + "/restart_path/-"))
    add("quiet_missing_presentation", "Omit one of the six transported fixed quiet controls.", "quiet.complete_universe", remove("/quiet_cases/0"))
    add("quiet_duplicate_presentation", "Duplicate a quiet presentation instead of covering the exact six permutations.", "quiet.duplicate_presentation", copied("/quiet_cases/0", "/quiet_cases/-"))
    add("quiet_order_changed", "Preserve all quiet identities but violate their frozen ordering.", "quiet.lexicographic_order", copied("/quiet_cases/0", "/quiet_cases/2"), remove("/quiet_cases/0"))
    add("quiet_palette_not_transported", "Use the identity-palette path in a nonidentity view presentation.", "quiet.exact_control", copied("/quiet_cases/0/path", "/quiet_cases/1/path"))
    add("quiet_family_substituted", "Replace the fixed quiet start by the active start.", "quiet.exact_control", replace("/quiet_cases/0/start", [1, 23, 47]))
    add("quiet_receiver_falsely_idle", "Falsely classify the receiver as unchanged after the quiet loss.", "quiet.exact_control", replace("/quiet_cases/0/quiet_receiver_unchanged", True), replace("/quiet_cases/0/receiver_first_change", None))
    add("quiet_trigger_falsely_active", "Change the fixed quiet receipt's trigger from false to true.", "quiet.exact_control", replace("/quiet_cases/0/receipt/trigger", True))
    add("active_trigger_falsely_quiet", "Change the paired active receipt's trigger from true to false.", "quiet.exact_control", replace("/quiet_cases/0/active_receipt/trigger", False))
    add("quiet_topology_substituted", "Reparent leaf4 and thereby replace the prescribed six-vertex family.", "quiet.exact_control", replace("/quiet_cases/0/parents/4", 0))
    add("quiet_receiver_substituted", "Nominate the quiet source as receiver in place of the fixed receiver.", "quiet.exact_control", replace("/quiet_cases/0/receiver", 0))
    return controls


def run(results):
    baseline_path = results / "PACKET.json"
    baseline_bytes = baseline_path.read_bytes()
    packet = json.loads(baseline_bytes)
    if canonical(packet) != baseline_bytes:
        raise ValueError("control.baseline_not_canonical")
    initial_report = verify(packet)
    records = []
    for specification in specifications(packet):
        bad = apply(copy.deepcopy(packet), specification["patch"])
        bad_bytes = canonical(bad)
        if bad_bytes == baseline_bytes:
            raise ValueError("control.ineffective_mutation:" + specification["name"])
        observed_guard = None
        try:
            verify(bad)
        except ValueError as exc:
            observed_guard = str(exc)
        if observed_guard != specification["expected_guard"]:
            raise ValueError("control.unexpected_outcome:" + specification["name"] + ":" + str(observed_guard))
        records.append({
            **specification,
            "mutated_packet_sha256": digest(bad_bytes),
            "observed_guard": observed_guard,
            "rejected_as_intended": True,
        })
    restored_bytes = baseline_path.read_bytes()
    if restored_bytes != baseline_bytes or canonical(packet) != baseline_bytes:
        raise ValueError("control.baseline_changed")
    final_report = verify(json.loads(restored_bytes))
    if final_report != initial_report:
        raise ValueError("control.baseline_report_changed")
    report = {
        "schema": "native-exchange-rejecting-controls/v1", "status": "PASS",
        "baseline_sha256": digest(baseline_bytes),
        "baseline_verification_status": initial_report["status"],
        "controls": records, "controls_count": len(records),
        "rejected_as_intended": len(records),
        "distinct_observed_guards": len({record["observed_guard"] for record in records}),
        "baseline_restored_sha256": digest(restored_bytes),
        "baseline_restored_and_verified": True,
        "patch_semantics": "RFC6902 replace, remove and copy, applied in listed order to the baseline PACKET.json; copies into arrays insert.",
    }
    (results / "CONTROLS.json").write_bytes(canonical(report))
    return report


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--results", type=Path, required=True)
    args = parser.parse_args()
    report = run(args.results)
    print(json.dumps({key: value for key, value in report.items() if key != "controls"}, sort_keys=True))


if __name__ == "__main__":
    main()
