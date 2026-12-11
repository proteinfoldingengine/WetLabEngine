#!/usr/bin/env python3
"""Adversarial controls for the independent checker; no primary/native imports.

Each control starts from the same verified evidence and changes only the
recorded fields. The checker is copied with its frozen inputs into an isolated
temporary packet, so source-identity tests cannot alter the research packet.
An exception counts only when its type and exact message identify the intended
semantic guard. Absolute temporary paths never enter the result document.
"""

import argparse
import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import sys
import tempfile


sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
INPUTS = ("ORIGINAL_BASE.json", "ORIGINAL_CAMPAIGN.json", "DIAGNOSTICS.json",
          "FIXED_CONTROLS.json", "TRACE.json")


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def compact(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


def sha256(raw):
    return hashlib.sha256(raw).hexdigest()


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + "\n")


def get(value, path):
    for part in path:
        value = value[part]
    return value


def replace(file, path, value):
    return {"operation": "replace", "file": file, "path": path, "value": value}


def remove(file, path):
    return {"operation": "remove", "file": file, "path": path}


def move(file, path, destination):
    return {"operation": "move", "file": file, "path": path, "destination": destination}


def append_bytes(file, suffix):
    return {"operation": "append_bytes", "file": file, "suffix": suffix}


def cases(documents):
    """Choose the frozen identities explicitly, then define semantic mutations."""
    base = documents["ORIGINAL_BASE.json"]
    diag = documents["DIAGNOSTICS.json"]
    trace = documents["TRACE.json"]
    gi = next(i for i, graph in enumerate(base["graphs"]) if graph["pairs"])
    pair = base["graphs"][gi]["pairs"][0]
    ti = next(i for i, case in enumerate(diag["singleton_cases"])
              if case["id"] == "[2,[1,2,2],[2,2,1]]")
    twin = diag["singleton_cases"][ti]
    li = next(i for i, loss in enumerate(twin["losses"]) if loss["edit"] == 2)
    oi = next(i for i, row in enumerate(trace["observations"]) if row["name"] == "node3:[0,1,2]")
    original = next(i for i, row in enumerate(trace["observations"])
                    if row["name"] == "original_bound3_campaign")
    events = trace["observations"][oi]["events"]
    local_return = next(i for i, event in enumerate(events) if event["kind"] == "local_return")
    changed_snapshot = next(i for i, event in enumerate(events)
                            if event["kind"] == "full_state_snapshot" and i > local_return)
    selection = next(i for i, event in enumerate(events)
                     if event["kind"] == "goal_selection" and event["missing"] is not None)
    recolor_return = next(i for i, event in enumerate(events) if event["kind"] == "recolor_return")
    d, b, c, f, t = INPUTS[2], INPUTS[0], INPUTS[1], INPUTS[3], INPUTS[4]
    context = ["comparisons", 0, "arms"]
    receipt = ["singleton_cases", ti, "losses", li, "receipt"]
    event_path = ["observations", oi, "events"]
    result = []

    def add(identifier, purpose, message, mutation):
        result.append({"id": identifier, "purpose": purpose,
                       "expected_exception": "VerificationError", "expected_message": message,
                       "mutation": mutation})

    add("source_byte_identity", "An otherwise harmless source comment must invalidate the original Git blob.",
        "original Git blob: source/v16.39-theorem-validation/construct.py: exact value mismatch",
        append_bytes("source/v16.39-theorem-validation/construct.py", "\n# rejecting-control source mutation\n"))
    add("manifest_immutable_identity", "Equivalent parsed manifest contents cannot replace its frozen bytes.",
        "source manifest immutable identity", append_bytes("SOURCE_MANIFEST.json", "\n"))
    add("scope_immutable_identity", "The prospectively committed scope must retain its exact bytes.",
        "prospective scope immutable identity", append_bytes("SCOPE.md", "\n"))
    add("claimed_source_commit", "Scientific results cannot claim another original source revision.",
        "diagnostic source provenance: exact value mismatch",
        replace(d, ["source_commit"], "0" * 40))
    add("claimed_pre_correction_scope", "Results must identify the corrected pre-execution scope pin.",
        "diagnostic scope provenance: exact value mismatch",
        replace(d, ["scope_commit"], "4db95e866eec15ccafc972b66650edca16e878ab"))

    add("missing_canonical_graph", "A bounded-campaign graph may not be omitted.",
        "canonical graph coverage", remove(b, ["graphs", len(base["graphs"]) - 1]))
    add("same_count_duplicate_graph", "A duplicate graph cannot satisfy exact graph identity coverage.",
        "canonical graph views: exact value mismatch",
        replace(b, ["graphs", 1], copy.deepcopy(base["graphs"][0])))
    add("missing_canonical_incidence_edge", "A legal native edge may not be silently omitted.",
        "canonical graph edges: exact value mismatch", remove(b, ["graphs", gi, "edges", 0]))
    add("wrong_component_representative", "The original caller must use the reconstructed component representatives.",
        "canonical pair representatives: exact value mismatch",
        replace(b, ["graphs", gi, "pairs", 0, "representatives"], list(reversed(pair["representatives"]))))
    add("invalid_original_witness_move", "Endpoint agreement does not permit a non-incidence jump in a native witness.",
        "primary witness: graph incidence edge",
        replace(b, ["graphs", gi, "pairs", 0, "paths", 0], pair["representatives"]))
    add("missing_original_campaign_pair", "The single original caller identity is mandatory.",
        "campaign exact identity coverage", remove(c, ["records", 0]))

    add("missing_singleton_pair", "All 324 ordered endpoint pairs are required.",
        "singleton exact universe coverage", remove(d, ["singleton_cases", 0]))
    add("same_count_duplicate_singleton_pair", "A repeated case cannot substitute for a missing endpoint pair.",
        "singleton exact universe coverage",
        replace(d, ["singleton_cases", 0], copy.deepcopy(diag["singleton_cases"][1])))
    add("receipt_tau_substituted_for_parent_r", "The local neutral receipt's old tau cannot replace the retained parent target.",
        "retained parent coordinate: exact value mismatch",
        replace(d, ["singleton_cases", ti, "r"], 1))
    add("invalid_diagnostic_two_incidence_jump", "Removing a gain before the shared loss creates an illegal compound jump.",
        "single native incidence move", remove(d, ["singleton_cases", ti, "proof", "states", 1]))
    add("wrong_authentic_source_index", "An occurrence's indexed source is part of its complete receipt.",
        "complete authentic loss receipts: exact value mismatch", replace(d, receipt + ["index"], 1))
    add("parent_target_in_primitive_receipt", "A retained target of two cannot be substituted for the neutral primitive's old tau.",
        "complete authentic loss receipts: exact value mismatch", replace(d, receipt + ["tau_before"], 2))
    add("invented_primitive_trigger", "The shared neutral loss must remain a nontriggering authentic occurrence.",
        "complete authentic loss receipts: exact value mismatch", replace(d, receipt + ["trigger"], True))
    add("missing_stop_context", "All six actual-loss stopping contexts are required.",
        "stop context coverage", remove(d, ["stop_cases", 0]))
    add("same_count_duplicate_stop_context", "The six stopping cases must cover distinct transported identities.",
        "stop/singleton identity collision",
        replace(d, ["stop_cases", 0], copy.deepcopy(diag["stop_cases"][1])))
    add("wrong_context_receiver", "A legal alternative receiver from the other goal cannot be assigned to this context.",
        "context-specific next receiver or stop: exact value mismatch",
        replace(d, context + [0, "next"], {"view": 0, "node": 2, "direction": "gain"}))
    add("invented_stop_continuation", "The identical-receipt stopping arm must actually stop.",
        "context-specific next receiver or stop: exact value mismatch",
        replace(d, context + [2, "next"], {"view": 0, "node": 3, "direction": "gain"}))

    add("fixed_active_receipt_erased_trigger", "The original six-vertex active occurrence remains cover-increasing.",
        "fixed authentic active receipt: exact value mismatch", replace(f, ["rows", 0, "active", "trigger"], False))
    add("fixed_quiet_receipt_replaced", "The original six-vertex quiet occurrence cannot borrow the active source index.",
        "fixed authentic quiet receipt: exact value mismatch", replace(f, ["rows", 0, "quiet", "index"], 2))
    add("fixed_sufficient_domain_forged", "The post-state must not be falsely admitted to this sufficient constructor.",
        "fixed structural exclusion: exact value mismatch", replace(f, ["rows", 0, "classification", "sc"], True))

    add("missing_trace_observation", "All declared original and supplied trace identities must be present.",
        "trace exact observation coverage", remove(t, ["observations", len(trace["observations"]) - 1]))
    add("full_state_changed_before_local_return", "Reordering a changed M snapshot must not erase the two-phase computation boundary.",
        "trace changed full state must follow completed local return",
        move(t, event_path + [changed_snapshot], event_path + [local_return]))
    add("original_caller_relabelled_as_harness", "The original campaign caller is checked separately from supplied diagnostic invocations.",
        "trace original-versus-supplied caller provenance: exact value mismatch",
        replace(t, ["observations", original, "events", 0, "caller_file"], "primary.py"))
    add("harness_caller_relabelled_as_original", "A supplied diagnostic may not be presented as an original campaign invocation.",
        "trace original-versus-supplied caller provenance: exact value mismatch",
        replace(t, event_path + [0, "caller_file"], "campaign.py"))
    add("wrong_retained_goal_position", "The missing-goal branch must select the position belonging to this retained goal.",
        "trace goal selection state and missing guard: exact value mismatch",
        replace(t, event_path + [selection, "position"], 1))
    add("wrong_missing_goal_label", "The traced branch guard must retain the independently reconstructed absent label.",
        "trace goal selection state and missing guard: exact value mismatch",
        replace(t, event_path + [selection, "missing"], [4]))
    add("recolor_adoption_path_length", "A completed recoloring must consume exactly its native gain and loss steps.",
        "trace paired recolor adoption and path lengths: exact value mismatch",
        replace(t, event_path + [recolor_return, "path_length"], 2))
    add("wrong_full_state_adoption", "A full-state snapshot must equal the reconstructed adopted support.",
        "trace full-state adoption sequence: exact value mismatch",
        replace(t, event_path + [changed_snapshot, "support"], [7, 3, 2, 3]))
    add("wrong_local_returned_route", "The complete local route must agree before its full-state replay.",
        "trace complete local returned path: exact value mismatch",
        replace(t, event_path + [local_return, "path", 3], [2, 3, 2]))
    return result


def apply_mutation(packet, baseline, mutation):
    """Return an exact small patch record, including original values/hashes."""
    file = mutation["file"]
    is_result = file in INPUTS
    path = packet / "results" / file if is_result else packet / file
    record = copy.deepcopy(mutation)
    if mutation["operation"] == "append_bytes":
        before = path.read_bytes()
        after = before + mutation["suffix"].encode()
        path.write_bytes(after)
        record.update({"before_sha256": sha256(before), "after_sha256": sha256(after)})
        return record
    require(is_result, "JSON mutation must name a scientific input")
    value = json.loads(baseline[file])
    parts = mutation["path"]
    parent = get(value, parts[:-1])
    before = copy.deepcopy(parent[parts[-1]])
    if mutation["operation"] == "replace":
        require(compact(before) != compact(mutation["value"]), "Mutation must change its target")
        parent[parts[-1]] = copy.deepcopy(mutation["value"])
    elif mutation["operation"] == "remove":
        del parent[parts[-1]]
    elif mutation["operation"] == "move":
        destination = mutation["destination"]
        require(parts[:-1] == destination[:-1] and isinstance(parent, list), "Move stays in one event array")
        item = parent.pop(parts[-1])
        parent.insert(destination[-1], item)
    else:
        raise AssertionError("Unknown mutation operation")
    record["before"] = before
    write_json(path, value)
    return record


def run(results):
    results = results.resolve()
    baseline = {name: (results / name).read_bytes() for name in INPUTS}
    documents = {name: json.loads(raw) for name, raw in baseline.items()}
    checker_raw = (ROOT / "independent_verify.py").read_bytes()
    mutations = cases(documents)
    records = []
    with tempfile.TemporaryDirectory(prefix="parent_context_rejection_") as tmp:
        packet = Path(tmp) / "packet"
        packet.mkdir()
        shutil.copytree(ROOT / "source", packet / "source")
        for name in ("SCOPE.md", "SOURCE_MANIFEST.json", "independent_verify.py"):
            shutil.copyfile(ROOT / name, packet / name)
        result_copy = packet / "results"
        result_copy.mkdir()
        for name, raw in baseline.items():
            (result_copy / name).write_bytes(raw)
        spec = importlib.util.spec_from_file_location("isolated_parent_context_verifier", packet / "independent_verify.py")
        verifier = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(verifier)
        verified = verifier.verify_directory(result_copy)
        require(verified["status"] == "PASS", "Unmutated independent baseline must pass")
        for definition in mutations:
            file = definition["mutation"]["file"]
            target = result_copy / file if file in INPUTS else packet / file
            original_bytes = target.read_bytes()
            patch = apply_mutation(packet, baseline, definition["mutation"])
            observed = None
            try:
                verifier.verify_directory(result_copy)
            except Exception as exc:
                observed = {"type": type(exc).__name__, "message": str(exc)}
            finally:
                target.write_bytes(original_bytes)
            passed = observed == {"type": definition["expected_exception"], "message": definition["expected_message"]}
            record = {"id": definition["id"], "purpose": definition["purpose"], "mutation": patch,
                      "expected_rejection": {"type": definition["expected_exception"], "message": definition["expected_message"]},
                      "actual_rejection": observed, "rejected_by_intended_guard": passed}
            records.append(record)
        restored = verifier.verify_directory(result_copy)
        require(restored == verified, "All mutations must restore the exact baseline")
    # The controls never modify the real scientific inputs or source files.
    require(all((results / name).read_bytes() == raw for name, raw in baseline.items()),
            "Original result bytes changed during mutation controls")
    passed = all(row["rejected_by_intended_guard"] for row in records)
    report = {"schema": "parent-context-rejecting-controls-v1", "status": "PASS" if passed else "FAIL",
              "source_commit": verified["source_commit"], "scope_commit": verified["scope_commit"],
              "source_manifest_sha256": verified["source_manifest_sha256"],
              "checker_sha256": sha256(checker_raw), "input_sha256": verified["input_sha256"],
              "baseline_status": verified["status"], "restored_baseline_identical": True,
              "controls": records, "control_count": len(records),
              "rejected_by_intended_guard_count": sum(row["rejected_by_intended_guard"] for row in records),
              "distinct_exact_rejection_messages": len({row["expected_rejection"]["message"] for row in records}),
              "method": {"api": "independent_verify.verify_directory(path)",
                         "primary_imported": False, "original_scientific_modules_imported": False,
                         "source_mutations_isolated": True,
                         "accepts_unexpected_exception_as_success": False,
                         "execution_timestamps_or_temporary_paths_recorded": False}}
    write_json(results / "REJECTING_CONTROLS.json", report)
    require(passed, "At least one adversarial control did not reach its intended semantic guard")
    print(compact({"status": report["status"], "control_count": len(records),
                   "rejected_by_intended_guard_count": report["rejected_by_intended_guard_count"],
                   "distinct_exact_rejection_messages": report["distinct_exact_rejection_messages"]}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path, required=True)
    args = parser.parse_args()
    run(args.results)
