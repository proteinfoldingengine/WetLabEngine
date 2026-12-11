#!/usr/bin/env python3
"""Prospective, bounded replay of unchanged original M1 layers source.

This file may be prepared before preregistration. Scientific execution requires
the published authorization commit argument. It instruments calls observationally;
it does not modify the original producer or verifier.
"""
from __future__ import annotations

import argparse
import copy
import gzip
import hashlib
import importlib.util
import io
import itertools
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "source"
MAX_CASES = 10_000
MAX_VERTICES = 1_000_000


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def digest(value):
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def plain(rows):
    return [sorted(row) for row in rows]


def check_sources():
    manifest = json.loads((HERE / "SOURCE_MANIFEST.json").read_text())
    for item in manifest["files"]:
        content = (SOURCE / item["name"]).read_bytes()
        blob = hashlib.sha1(b"blob " + str(len(content)).encode() + b"\0" + content).hexdigest()
        if len(content) != item["bytes"] or blob != item["git_blob"]:
            raise RuntimeError("Original source identity changed: " + item["name"])
        if hashlib.sha256(content).hexdigest() != item["sha256"]:
            raise RuntimeError("Original source SHA256 changed: " + item["name"])
    return manifest


def load_source(name):
    spec = importlib.util.spec_from_file_location(name, SOURCE / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def make_case(rows, k, floors, peak):
    return {"identity": ["M1", {"kind": "layers", "k": k, "a": floors, "q": 3},
                         plain(rows), {"peak": peak}]}


def edits(path):
    answer = []
    for before, after in zip(path, path[1:]):
        changes = []
        for i, (a, b) in enumerate(zip(before, after)):
            aa, bb = set(a), set(b)
            changes.extend([i, x, "add"] for x in sorted(bb-aa))
            changes.extend([i, x, "delete"] for x in sorted(aa-bb))
        answer.append(changes)
    return answer


def transformed_path(path, label_map=None, row_order=None):
    output = []
    for state in path:
        selected = state if row_order is None else [state[i] for i in row_order]
        output.append([sorted(label_map[x] if label_map is not None else x for x in row)
                       for row in selected])
    return output


def covariance(record, reference, label_map=None, row_order=None):
    expected = transformed_path(reference["path"], label_map, row_order)
    actual = record["path"]
    ordered = [actual[0], actual[-1]] == [expected[0], expected[-1]]
    unordered = sorted(map(canonical, [actual[0], actual[-1]])) == sorted(
        map(canonical, [expected[0], expected[-1]]))
    return {
        "ordered_endpoints": ordered,
        "unordered_endpoints": unordered,
        "full_emitted_path": actual == expected,
        "full_emitted_path_up_to_reversal": actual == expected or actual == expected[::-1],
        "expected_emitted_path_sha256": digest(expected),
        "actual_emitted_path_sha256": digest(actual),
    }


class OriginalRunner:
    def __init__(self, model, producer, verifier):
        self.model, self.producer, self.verifier = model, producer, verifier
        self.cases = []
        self.verification_errors = []
        self.case_count = 0

    def produce(self, case, observe=False):
        packets = []
        active = {}
        previous_output = {}
        packet_code = self.model.Path.packet.__code__
        family_code = self.producer.packet_family.__code__

        def trace(frame, event, arg):
            if frame.f_code is not packet_code:
                return trace
            if event == "call" and frame.f_back is not None and frame.f_back.f_code is family_code:
                variables = frame.f_locals
                parent = frame.f_back.f_locals
                if parent.get("kind") != "layers":
                    return trace
                obj = variables["self"]
                leg = int(parent["reverse"])
                before = obj.last
                active[id(frame)] = {
                    "leg": leg,
                    "pair": [variables["x"], variables["y"]],
                    "caller_cover": list(parent["h"]),
                    "explicit_original_argument": variables["original"] is not None,
                    "before": before,
                    "start": len(obj.vertices)-1,
                    "previous_output_is_before": previous_output.get(leg) is before if leg in previous_output else None,
                }
            elif event == "return" and id(frame) in active:
                saved = active.pop(id(frame))
                variables = frame.f_locals
                obj = variables["self"]
                after = obj.last
                segment = [plain(s) for s in obj.vertices[saved["start"]:]]
                packets.append({
                    "leg": saved["leg"],
                    "pair": saved["pair"],
                    "caller_cover": saved["caller_cover"],
                    "explicit_original_argument": saved["explicit_original_argument"],
                    "captures_current_state_object": variables["base"] is saved["before"],
                    "captures_previous_packet_output_object": saved["previous_output_is_before"],
                    "before": plain(saved["before"]),
                    "after": plain(after),
                    "primitive_path": segment,
                    "primitive_edits": edits(segment),
                })
                previous_output[saved["leg"]] = after
            return trace

        old_trace = sys.gettrace()
        try:
            if observe:
                sys.settrace(trace)
            record = self.producer.packet_family(case)
        finally:
            if observe:
                sys.settrace(old_trace)
        if active:
            raise RuntimeError("Unclosed observed packet call")
        if len(record["path"]) > MAX_VERTICES:
            raise RuntimeError("Original vertex resource bound exceeded")
        return record, packets

    def run(self, panel, key, case, observe=False):
        if self.case_count >= MAX_CASES:
            raise RuntimeError("Prospective case bound exceeded")
        self.case_count += 1
        record, packets = self.produce(case, observe)
        errors = self.verifier.verify_record(case, record)
        self.cases.append({"panel": panel, "key": key, "case": case, "record": record})
        if errors:
            self.verification_errors.append({"panel": panel, "key": key, "errors": errors})
        return record, packets, errors


def lifecycle(record, packets):
    first = next(p for p in packets if p["leg"] == 0)
    edge = first["primitive_path"][:2]
    emitted = record["path"]
    original = record["facts"]["original_path"]
    exact_count = lambda path: sum([a, b] == edge for a, b in zip(path, path[1:]))
    reverse_count = lambda path: sum([a, b] == edge[::-1] for a, b in zip(path, path[1:]))
    signature = first["primitive_edits"][0]
    return {
        "first_constructed_occurrence": signature,
        "first_complete_before_state": edge[0],
        "first_complete_after_state": edge[1],
        "input_present_in_emitted_path": edge[0] in emitted,
        "emitted_path_starts_at_input": emitted[0] == edge[0],
        "exact_occurrence_in_emitted_path": exact_count(emitted),
        "reversed_exact_occurrence_in_emitted_path": reverse_count(emitted),
        "local_edit_pattern_in_emitted_path": edits(emitted).count(signature),
        "exact_occurrence_in_preclip_path": exact_count(original),
        "reversed_exact_occurrence_in_preclip_path": reverse_count(original),
        "all_packet_captures_current": all(p["captures_current_state_object"] for p in packets),
        "all_continuations_capture_previous_output": all(
            p["captures_previous_packet_output_object"] for p in packets
            if p["captures_previous_packet_output_object"] is not None),
        "packet_pairs": {str(leg): [p["pair"] for p in packets if p["leg"] == leg]
                         for leg in (0, 1)},
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--authorization-commit", required=True,
                        help="Read-back prospective contract commit; 40 hex digits")
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9a-f]{40}", args.authorization_commit):
        parser.error("a complete prospective commit SHA is required")
    source_manifest = check_sources()
    model = load_source("model")
    producer = load_source("mechanisms")
    verifier = load_source("verifier")
    runner = OriginalRunner(model, producer, verifier)
    archive_summary = []
    by_k = {}
    for k in (4, 5, 6):
        count = 0
        for mask in range(1, 1 << k):
            tail = [x for x in range(k) if mask & (1 << x)]
            rows = [[x] for x in range(k)] + [tail]
            for floor in range(1, len(tail)+1):
                case = make_case(rows, k, [1]*k+[floor], k)
                key = f"t{k}-mask{mask}-floor{floor}"
                record, packets, errors = runner.run("archive", key, case, True)
                life = lifecycle(record, packets)
                expected = {"0": [[0, y] for y in range(1, k-2)],
                            "1": [[k-1, y] for y in range(k-2, 1, -1)]}
                archive_summary.append({"key": key, "verification_errors": errors,
                                        "packet_schedule_matches_prediction": life["packet_pairs"] == expected,
                                        "lifecycle": life, "record_sha256": digest(record)})
                count += 1
        by_k[str(k)] = count

    base = [[0], [1], [2], [4], [5], [2, 4], [3, 4]]
    diagnostics = {}
    original_records = {}
    for name, replacement, peak in (("A", [2], 5), ("B", [3], 5),
                                    ("mask", [4], 4), ("ambiguity", [2, 3], 5)):
        rows = copy.deepcopy(base)
        rows[2] = replacement
        case = make_case(rows, 6, [1]*7, peak)
        record, packets, errors = runner.run("diagnostic", name, case, True)
        replay, _ = runner.produce(case, False)
        forward = [p for p in packets if p["leg"] == 0]
        diagnostics[name] = {
            "case": case,
            "verification_errors": errors,
            "observer_matches_uninstrumented_record": replay == record,
            "packets": packets,
            "lifecycle": lifecycle(record, packets),
            "forward_endpoint_probes": [forward[-1]["after"][i] for i in (5, 6)],
            "emitted_endpoint_probes": [[record["path"][j][i] for i in (5, 6)] for j in (0, -1)],
            "record_sha256": digest(record),
        }
        original_records[name] = record

    cov_results = {"label_permutation": [], "row_rotation": []}
    first_cov_failures = {}
    for name in ("A", "B"):
        original = original_records[name]
        input_rows = diagnostics[name]["case"]["identity"][2]
        for permutation in itertools.permutations(range(6)):
            rows = transformed_path([input_rows], label_map=permutation)[0]
            case = make_case(rows, 6, [1]*7, 5)
            key = name + "-label-" + "".join(map(str, permutation))
            record, _, errors = runner.run("label_permutation", key, case)
            comparison = covariance(record, original, label_map=permutation)
            cov_results["label_permutation"].append({"key": key, "permutation": permutation,
                                                       "verification_errors": errors, **comparison})
            if not comparison["unordered_endpoints"] and "label_permutation" not in first_cov_failures:
                first_cov_failures["label_permutation"] = {
                    "key": key, "permutation": permutation, "actual": record["path"],
                    "expected": transformed_path(original["path"], label_map=permutation)}
        for shift in range(7):
            order = tuple(range(shift, 7)) + tuple(range(shift))
            rows = transformed_path([input_rows], row_order=order)[0]
            case = make_case(rows, 6, [1]*7, 5)
            key = name + "-rows-" + "".join(map(str, order))
            record, _, errors = runner.run("row_rotation", key, case)
            comparison = covariance(record, original, row_order=order)
            cov_results["row_rotation"].append({"key": key, "row_order": order,
                                                 "verification_errors": errors, **comparison})
            if not comparison["full_emitted_path"] and "row_rotation" not in first_cov_failures:
                first_cov_failures["row_rotation"] = {
                    "key": key, "row_order": order, "actual": record["path"],
                    "expected": transformed_path(original["path"], row_order=order)}

    # These are deliberately malformed certificates, not modified science cases.
    seed_case = diagnostics["A"]["case"]
    seed = original_records["A"]
    reject_results = []
    bad = copy.deepcopy(seed)
    bad["path"].pop(len(bad["path"])//2)
    reject_results.append({"mutation": "delete_middle_emitted_vertex",
                           "errors": verifier.verify_record(seed_case, bad)})
    bad = copy.deepcopy(seed)
    bad["path"][0][0] = [5]
    reject_results.append({"mutation": "replace_first_endpoint_row",
                           "errors": verifier.verify_record(seed_case, bad)})
    bad = copy.deepcopy(seed)
    bad["facts"]["original_path"][0][0] = [5]
    reject_results.append({"mutation": "replace_preclip_first_endpoint_row",
                           "errors": verifier.verify_record(seed_case, bad)})

    fields = ("ordered_endpoints", "unordered_endpoints", "full_emitted_path", "full_emitted_path_up_to_reversal")
    summaries = {panel: {"cases": len(values),
                         "covariant_counts": {field: sum(v[field] for v in values) for field in fields}}
                 for panel, values in cov_results.items()}
    checks = {
        "source_bytes_verified": True,
        "case_count_is_1762": runner.case_count == 1762,
        "archived_case_count_is_304": len(archive_summary) == 304,
        "all_original_certificates_accept": not runner.verification_errors,
        "all_archive_pair_schedules_match": all(r["packet_schedule_matches_prediction"] for r in archive_summary),
        "all_observed_outputs_match_uninstrumented": all(d["observer_matches_uninstrumented_record"] for d in diagnostics.values()),
        "all_malformed_certificates_reject": all(r["errors"] for r in reject_results),
        "same_first_local_occurrence_all_diagnostics": all(
            d["lifecycle"]["first_constructed_occurrence"] == [[1, 0, "add"]] for d in diagnostics.values()),
    }
    status = "PASS_BOUNDED_REPLAY_AND_REJECTING_CONTROLS" if all(checks.values()) else "CHECK_FAILURE_RETAINED"
    result = {
        "status": status,
        "native_binding": "NOT_DERIVED",
        "authorization_commit": args.authorization_commit,
        "source_commit": source_manifest["source_commit"],
        "checks": checks,
        "case_count": runner.case_count,
        "additional_uninstrumented_diagnostic_replays": 4,
        "archive": {
            "cases": len(archive_summary), "by_k": by_k,
            "multi_packet_cases": by_k["5"] + by_k["6"],
            "exact_first_occurrence_survives_emitted_path_count": sum(
                r["lifecycle"]["exact_occurrence_in_emitted_path"] > 0 for r in archive_summary),
            "input_present_emitted_path_count": sum(r["lifecycle"]["input_present_in_emitted_path"] for r in archive_summary),
            "all_reuse_current_state": all(r["lifecycle"]["all_packet_captures_current"] for r in archive_summary),
            "all_reuse_previous_output": all(r["lifecycle"]["all_continuations_capture_previous_output"] for r in archive_summary),
        },
        "diagnostics": diagnostics,
        "covariance": summaries,
        "first_covariance_failures": first_cov_failures,
        "malformed_certificate_controls": reject_results,
        "verification_errors": runner.verification_errors,
        "limits": {"cases": MAX_CASES, "vertices_per_case": MAX_VERTICES},
        "scope": [
            "The 304 archive cases are exactly the M1 layers subset, not the complete inherited protocol suite.",
            "Four diagnostic inputs and their relabelings/row rotations are new source-admissible fixtures outside the archived enumerated universe.",
            "The candidate occurrence is the same first local construction edit, not an identical complete global transition; it is not admissible as the initial live event of the final tau<=3 path.",
            "The changed remote relation is an input fixture; this test does not derive an earlier producer for that relation.",
            "Packet output adoption is local to a path-construction routine; the emitted clipped path must be checked separately.",
            "Counterfactual quietness is evaluated on the same two probe rows; rejection is never counted as quietness.",
        ],
    }
    for name, value in (("CASES.json", runner.cases), ("ARCHIVE_TRACE.json", archive_summary),
                        ("COVARIANCE.json", cov_results), ("STRUCTURAL_RESULT.json", result)):
        (HERE / name).write_text(canonical(value) + "\n")
    packed = []
    for name in ("CASES.json", "ARCHIVE_TRACE.json", "COVARIANCE.json"):
        raw = (HERE / name).read_bytes()
        output = io.BytesIO()
        with gzip.GzipFile(filename="", fileobj=output, mode="wb", mtime=0) as stream:
            stream.write(raw)
        compressed = output.getvalue()
        (HERE / (name + ".gz")).write_bytes(compressed)
        packed.append({"raw_name": name, "raw_bytes": len(raw),
                       "raw_sha256": hashlib.sha256(raw).hexdigest(),
                       "packed_name": name + ".gz", "packed_bytes": len(compressed),
                       "packed_sha256": hashlib.sha256(compressed).hexdigest()})
    (HERE / "PACKED_ARTIFACTS.json").write_text(json.dumps(packed, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"status": status, "checks": checks, "case_count": runner.case_count,
                      "archive": result["archive"], "covariance": summaries,
                      "native_binding": "NOT_DERIVED"}, indent=2, sort_keys=True))
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
