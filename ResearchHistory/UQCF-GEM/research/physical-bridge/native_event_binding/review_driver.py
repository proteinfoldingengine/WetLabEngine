#!/usr/bin/env python3
"""Build a frozen evidence prompt; optionally call the inherited CI reviewer.

Only --build-only is intended for local use. A model call additionally requires
--verification-dir and a CI Git identity. No publication or GitHub writes occur.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import importlib.util
import json
import os
from pathlib import Path, PurePosixPath
import platform
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
MAX_PROMPT_CHARS = 360_000
HELPER_REF = "f750581d0d8e377a5a143041bf1e9b649ee05b70"
HELPERS = {
    "uqcf_preparability_review.py": "4c8029da503ed57f404e4424ecc243eb3c609347",
    "uqcf_preparability_integrity.py": "50b1043cda14b18b962f7930cf6a4391067a2a96",
}
MODEL = "gemini-3.1-pro-preview"
OLD_COMMIT = "f6d4d792aa6ec1d7c058eeb21fa3a4de267dacb8"
OLD_BLOBS = {
    "producer.py": "0501a1b32c0a660646ff95ecbb8a37a8f2e04b80",
    "feasibility.py": "9e995e21c9a477034a2fd4be615e28a2551b0bf9",
}
CURRENT_COMMIT = "0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8"
CURRENT_BLOBS = {
    "model.py": "a4a6407990c36084ab3b6e8e7da9022a4f9d63a8",
    "mechanisms.py": "ab3541cba29d5e1ebd4fe6c56128daf020c1a81f",
    "universe.py": "517ab8e20bc364c106e9a9b3ffaac23dc3a3b258",
    "verifier.py": "e19999dfd46cd134d8191a59da7b8bf2cdb74b43",
    "inherited_binding.py": "528d40b034d670b1ace3c4d75d84d62df3cef923",
}
SUITES = {
    "source_dispatch": ("source_dispatch/check_dispatch.py",
                        ("source_dispatch/results.json", "source_dispatch/full_original_run.json")),
    "clearance_constraints": ("clearance_constraints/check_constraints.py",
                              ("clearance_constraints/results.json", "clearance_constraints/universes.json")),
    "intervention": ("intervention/check_intervention.py", ("intervention/results.json",)),
    "response_quotient": ("theory/check_response_quotient.py", ("theory/results.json",)),
}
REQUIRED_DOCS = (
    "README.md", "PROVENANCE.md", "reproduce.py",
    "source_dispatch/REPORT.md", "source_dispatch/check_dispatch.py",
    "source_dispatch/source_setup.py", "source_dispatch/inventory.json",
    "clearance_constraints/REPORT.md", "clearance_constraints/check_constraints.py",
    "theory/REPORT.md", "theory/check_response_quotient.py",
    "intervention/REPORT.md", "intervention/check_intervention.py",
    "lineage/PRIOR_M9_README.md", "lineage/PRIOR_PARENT_PROJECTION_README.md",
    "lineage/PRIOR_OPPOSITE_PARENT_README.md",
)
OPTIONAL_DOCS = (
    "prior_review/quantum_sources/atomic_actualization.py",
    "prior_review/quantum_sources/ROC1_ASSESSMENT.md",
    "prior_review/quantum_sources/PAIR_ROLE_ASSESSMENT.md",
    "prior_review/quantum_sources/ONE_USE_REPORT.md",
    "prior_review/quantum_sources/inventory.json",
    "source_dispatch/INDEPENDENT_REVIEW.md",
    "clearance_constraints/INDEPENDENT_REVIEW.md",
    "theory/INDEPENDENT_REVIEW.md", "theory/INTERVENTION_REVIEW.md",
    "source_dispatch/independent_review_results.json",
    "clearance_constraints/independent_review_checks.json",
    "theory/intervention_review.json",
    "prior_review/endpoint_result.md", "prior_review/endpoint_review.txt",
    "prior_review/old_review.txt", "theory/REVIEW_BRIEF.md",
)


class EvidenceError(ValueError):
    """Static failure codes and controlled paths may be reported without secrets."""


def require(condition, code):
    if not condition:
        raise EvidenceError(code)


def sha256(raw):
    return hashlib.sha256(raw).hexdigest()


def git_blob(raw):
    return hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()


def parse_json(raw):
    def unique(pairs):
        value = {}
        for key, item in pairs:
            require(key not in value, "duplicate_json_key")
            value[key] = item
        return value
    return json.loads(raw, object_pairs_hook=unique)


def json_bytes(value):
    return (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode()


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(json_bytes(value))


def safe_name(name):
    require(isinstance(name, str) and name and "\\" not in name, "invalid_relative_path")
    path = PurePosixPath(name)
    require(not path.is_absolute() and not any(p in ("", ".", "..") for p in name.split("/")),
            "unsafe_relative_path")
    require(path.as_posix() == name, "noncanonical_relative_path")
    return name


def read_required(path, label):
    require(path.is_file(), "missing_required_file:" + label)
    require(not path.is_symlink(), "symlink_not_allowed:" + label)
    return path.read_bytes()


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], stderr=subprocess.PIPE)


def frozen_packet(packet_root, build_only):
    """Bind the whole packet manifest and its members to the actual Git HEAD."""
    try:
        repo = Path(git(packet_root, "rev-parse", "--show-toplevel").decode().strip()).resolve()
        head = git(repo, "rev-parse", "HEAD").decode().strip()
    except subprocess.CalledProcessError:
        raise EvidenceError("actual_git_head_required") from None
    require(re.fullmatch(r"[0-9a-f]{40}", head) is not None, "invalid_actual_git_head")
    ci = os.environ.get("CI", "").lower() in ("true", "1")
    github_sha = os.environ.get("GITHUB_SHA")
    if ci or not build_only:
        require(github_sha is not None, "github_sha_required_in_ci_or_model_mode")
    if github_sha is not None:
        require(github_sha == head, "github_sha_does_not_match_actual_head")
    if not build_only:
        require(os.environ.get("GITHUB_ACTIONS") == "true", "model_call_requires_github_actions")
    relative_root = packet_root.relative_to(repo).as_posix()
    manifest_raw = read_required(packet_root / "MANIFEST.json", "MANIFEST.json")
    manifest = parse_json(manifest_raw)
    require(isinstance(manifest, dict) and isinstance(manifest.get("files"), list),
            "invalid_packet_manifest_schema")
    indexed = {}
    for item in manifest["files"]:
        require(isinstance(item, dict), "invalid_manifest_item")
        name = safe_name(item.get("path"))
        require(name != "MANIFEST.json" and name not in indexed, "duplicate_or_self_manifest_member")
        require(type(item.get("bytes")) is int and item["bytes"] >= 0, "invalid_manifest_length")
        require(isinstance(item.get("sha256"), str)
                and re.fullmatch(r"[0-9a-f]{64}", item["sha256"]) is not None,
                "invalid_manifest_sha256")
        indexed[name] = item
    actual = {p.relative_to(packet_root).as_posix() for p in packet_root.rglob("*")
              if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"
              and p.relative_to(packet_root).as_posix() != "MANIFEST.json"}
    require(actual == set(indexed), "packet_manifest_is_not_complete")
    for name, item in indexed.items():
        path = packet_root / name
        require(path.resolve().is_relative_to(packet_root), "packet_member_outside_root")
        raw = read_required(path, name)
        require(len(raw) == item["bytes"] and sha256(raw) == item["sha256"],
                "packet_manifest_content_mismatch:" + name)
    for name in sorted(actual | {"MANIFEST.json"}):
        git_path = name if relative_root == "." else relative_root + "/" + name
        try:
            committed = git(repo, "show", head + ":" + git_path)
        except subprocess.CalledProcessError:
            raise EvidenceError("packet_member_not_in_head:" + name) from None
        require(committed == (packet_root / name).read_bytes(), "packet_differs_from_head:" + name)
    manifest_sha = sha256(manifest_raw)
    expected = os.environ.get("NATIVE_PACKET_MANIFEST_SHA256")
    if expected is not None:
        require(expected == manifest_sha, "expected_packet_manifest_sha256_mismatch")
    return repo, {
        "source_sha": head, "packet_path": relative_root,
        "packet_manifest_sha256": manifest_sha, "packet_file_count": len(indexed),
        "github_sha": github_sha, "github_actions": os.environ.get("GITHUB_ACTIONS") == "true",
        "run_id": os.environ.get("GITHUB_RUN_ID"),
        "run_attempt": os.environ.get("GITHUB_RUN_ATTEMPT"),
        "repository": os.environ.get("GITHUB_REPOSITORY"),
        "event_name": os.environ.get("GITHUB_EVENT_NAME"),
    }


def inherited_api(repo):
    """Import the exact pinned helper and its exact transitive integrity import."""
    scripts = repo / ".github" / "scripts"
    for name, blob in HELPERS.items():
        raw = read_required(scripts / name, ".github/scripts/" + name)
        require(git_blob(raw) == blob, "inherited_helper_blob_mismatch:" + name)
    prior = {name: sys.modules.pop(name, None)
             for name in ("uqcf_preparability_integrity", "uqcf_preparability_review")}
    sys.path.insert(0, str(scripts))
    try:
        spec = importlib.util.spec_from_file_location(
            "uqcf_preparability_review", scripts / "uqcf_preparability_review.py")
        require(spec is not None and spec.loader is not None, "helper_import_spec_failed")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    finally:
        sys.path.pop(0)
        for name, old in prior.items():
            sys.modules.pop(name, None)
            if old is not None:
                sys.modules[name] = old
    require(module.MODEL == MODEL, "inherited_model_changed")
    return module


def verification_inputs(packet_root, verification_dir, manifest_sha):
    """Validate every reproduction receipt, log and regenerated output."""
    directory = verification_dir.resolve()
    require(directory.is_dir(), "verification_directory_missing")
    files = {}
    def read(name):
        name = safe_name(name)
        path = directory / name
        require(path.resolve().is_relative_to(directory), "verification_member_outside_root")
        raw = read_required(path, "verification/" + name)
        files[name] = raw
        return raw
    run = parse_json(read("run_results.json"))
    for key in ("all_passed", "all_result_files_reproduced_exactly",
                "original_packet_outputs_unchanged", "manifest_present"):
        require(run.get(key) is True, "verification_false:" + key)
    require(run.get("status") == "PASS" and run.get("errors") == []
            and run.get("suite_count") == run.get("expected_suite_count") == 4
            and run.get("expected_output_files") == 6, "verification_summary_not_pass")
    require(run.get("packet_manifest_sha256") == manifest_sha, "verification_manifest_identity_mismatch")
    checks = run.get("checks")
    require(isinstance(checks, list) and len(checks) == 4, "verification_suite_count")
    seen = set()
    for check in checks:
        name = check.get("suite")
        require(name in SUITES and name not in seen, "verification_suite_identity")
        seen.add(name)
        script, paths = SUITES[name]
        require(check.get("script") == script and check.get("pass") is True
                and check.get("returncode") == 0 and check.get("errors") == [],
                "verification_suite_failed:" + name)
        require(parse_json(read(name + ".receipt.json")) == check, "verification_receipt_mismatch:" + name)
        for suffix in ("stdout", "stderr"):
            require(sha256(read(name + "." + suffix)) == check.get(suffix + "_sha256"),
                    "verification_log_hash_mismatch:" + name)
        validation = check.get("validation", {})
        require(validation.get("primary_status") == "PASS"
                and validation.get("linked_output_checks") == "PASS"
                and validation.get("primary_result") == paths[0], "verification_validation_failed:" + name)
        outputs = check.get("outputs")
        require(isinstance(outputs, list) and len(outputs) == len(paths), "verification_output_count:" + name)
        require({v.get("path") for v in outputs} == set(paths), "verification_output_identity:" + name)
        for item in outputs:
            path = item["path"]
            raw = read("results/" + path)
            expected = (packet_root / path).read_bytes()
            require(raw == expected and item.get("exact_bytes_equal") is True
                    and item.get("bytes") == item.get("expected_bytes") == len(raw)
                    and item.get("sha256") == item.get("expected_sha256") == sha256(raw),
                    "verification_output_hash_or_bytes_mismatch:" + path)
        require(parse_json(files["results/" + paths[0]]).get("status") == "PASS",
                "regenerated_primary_result_not_pass:" + name)
    manifests = parse_json(read("manifest_verification.json"))
    require(set(manifests) == {"original_before", "copy_before", "copy_after", "original_after"},
            "verification_manifest_phase_missing")
    for check in manifests.values():
        require(check.get("status") == "PASS" and check.get("checked") is True
                and check.get("manifest_sha256") == manifest_sha,
                "verification_manifest_phase_failed")
    runtime = parse_json(read("runtime.json"))
    require(runtime.get("scientific_sources_modified") is False, "verification_modified_sources")
    return files


class Inputs:
    def __init__(self, out):
        self.out = out
        self.records = {}
        self.data = {}

    def add(self, name, raw, origin, credit=None):
        name = safe_name(name)
        require(name not in self.records, "duplicate_review_input:" + name)
        destination = self.out / "inputs" / name
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(raw)
        record = {"path": name, "bytes": len(raw), "sha256": sha256(raw),
                  "origin": origin, "included_in_prompt": False}
        if credit is not None:
            record["source_credit"] = credit
        self.records[name] = record
        self.data[name] = raw
        return name

    def block(self, name):
        record = self.records[name]
        metadata = {key: value for key, value in record.items() if key != "included_in_prompt"}
        return ("\n\nBEGIN EXACT DOCUMENT\n" + json.dumps(metadata, sort_keys=True) + "\n"
                + self.data[name].decode("utf-8") + "\nEND EXACT DOCUMENT\n")


def add_original_sources(packet_root, inputs):
    """Use full original modules, with exact blob credits; no rewritten excerpts."""
    inventory = parse_json((packet_root / "source_dispatch/inventory.json").read_bytes())
    records = inventory.get("files")
    require(isinstance(records, list) and len(records) == len(CURRENT_BLOBS),
            "original_current_source_count")
    added, seen = [], set()
    for record in records:
        original_path = safe_name(record.get("path"))
        name = PurePosixPath(original_path).name
        require(name in CURRENT_BLOBS and name not in seen, "original_current_source_identity")
        seen.add(name)
        require(record.get("ref") == CURRENT_COMMIT
                and record.get("git_blob") == CURRENT_BLOBS[name], "original_current_source_credit")
        require(record.get("local") == "source_current/" + name, "original_current_source_local_path")
        raw = (packet_root / "source_dispatch" / record["local"]).read_bytes()
        require(git_blob(raw) == CURRENT_BLOBS[name] and sha256(raw) == record.get("sha256"),
                "original_current_source_hash:" + name)
        if name != "inherited_binding.py":
            for component in ("intervention", "theory"):
                duplicate = packet_root / component / "source" / name
                require(duplicate.read_bytes() == raw, "packet_source_copy_mismatch:" + component + "/" + name)
        added.append(inputs.add(
            "original/v16.54/" + name, raw, "exact frozen original source",
            {"commit": CURRENT_COMMIT, "path": original_path, "git_blob": CURRENT_BLOBS[name],
             "materialized_from": "source_dispatch/" + record["local"]}))
    bundle_raw = (packet_root / "source_dispatch/git_source_bundle.json").read_bytes()
    inputs.add("source_evidence/git_source_bundle.json", bundle_raw,
               "complete frozen source bundle; retained as evidence, not expanded in prompt")
    bundle = parse_json(bundle_raw)
    require(bundle.get("commit", {}).get("sha") == OLD_COMMIT, "original_parent_commit_mismatch")
    records = bundle.get("files")
    require(isinstance(records, list) and len(records) == 2, "original_parent_source_count")
    seen = set()
    for record in records:
        original_path = safe_name(record.get("path"))
        name = PurePosixPath(original_path).name
        require(name in OLD_BLOBS and name not in seen, "original_parent_source_identity")
        seen.add(name)
        require(record.get("sha") == OLD_BLOBS[name] and isinstance(record.get("content"), str),
                "original_parent_source_credit")
        raw = record["content"].encode("utf-8")
        require(git_blob(raw) == OLD_BLOBS[name], "original_parent_blob_mismatch:" + name)
        added.append(inputs.add(
            "original/v16.53/" + name, raw, "exact full source materialized from frozen bundle",
            {"commit": OLD_COMMIT, "path": original_path, "git_blob": OLD_BLOBS[name],
             "materialized_from": "source_dispatch/git_source_bundle.json"}))
    return added


def assemble_prompt(inputs, header_name, required_names, optional_names):
    """Make explicit which exact documents the reviewer receives within the cap."""
    header = inputs.data[header_name].decode("utf-8")
    included = [header_name, *required_names]
    omitted = []

    def render(names, excluded):
        digests = [{"path": n, "bytes": inputs.records[n]["bytes"],
                    "sha256": inputs.records[n]["sha256"]} for n in names]
        body = header + "\n\n# Frozen exact evidence\n"
        body += "".join(inputs.block(n) for n in names if n != header_name)
        body += "\n\n# Prompt input SHA-256 manifest\n"
        body += json.dumps({"files": digests, "optional_documents_omitted_for_budget": excluded},
                           sort_keys=True, separators=(",", ":"))
        body += "\n"
        return body

    require(len(render(included, optional_names)) <= MAX_PROMPT_CHARS,
            "required_prompt_exceeds_" + str(MAX_PROMPT_CHARS) + "_character_limit")
    for index, name in enumerate(optional_names):
        pending = omitted + optional_names[index + 1:]
        if len(render(included + [name], pending)) <= MAX_PROMPT_CHARS:
            included.append(name)
        else:
            omitted.append(name)
    prompt = render(included, omitted)
    require(len(prompt) <= MAX_PROMPT_CHARS, "final_prompt_exceeds_limit")
    for name in included:
        inputs.records[name]["included_in_prompt"] = True
    return prompt.encode("utf-8"), omitted


def build_inputs_and_prompt(packet_root, out, verification_dir=None, build_only=False):
    """Public local entry point; builds evidence but never calls the external model."""
    packet_root, out = packet_root.resolve(), out.resolve()
    require(not out.is_relative_to(packet_root), "review_output_must_be_outside_packet")
    repo, identity = frozen_packet(packet_root, build_only)
    api = inherited_api(repo)
    require(build_only or verification_dir is not None, "verification_dir_required_for_model_call")
    verification = {}
    if verification_dir is not None:
        require(not out.is_relative_to(verification_dir.resolve())
                and not verification_dir.resolve().is_relative_to(out),
                "review_and_verification_directories_must_be_separate")
        verification = verification_inputs(
            packet_root, verification_dir, identity["packet_manifest_sha256"])
    inputs = Inputs(out)
    header = inputs.add("REVIEW_PROMPT.md",
                        read_required(packet_root / "REVIEW_PROMPT.md", "REVIEW_PROMPT.md"),
                        "frozen reviewer instructions")
    (out / "packet_manifest.json").write_bytes((packet_root / "MANIFEST.json").read_bytes())
    inputs.add("packet/MANIFEST.json", (packet_root / "MANIFEST.json").read_bytes(),
               "complete packet manifest, verified against actual Git HEAD")
    for name in HELPERS:
        inputs.add("helpers/" + name, (repo / ".github/scripts" / name).read_bytes(),
                   "pinned inherited reviewer dependency",
                   {"commit": HELPER_REF, "git_blob": HELPERS[name]})
    run = {
        **identity, "built_at_utc": datetime.now(timezone.utc).isoformat(),
        "python": platform.python_version(), "implementation": platform.python_implementation(),
        "build_only": build_only, "requested_model": MODEL,
        "inherited_helper_ref": HELPER_REF, "inherited_helper_blobs": HELPERS,
        "verification_status": "PASS" if verification else "NOT_PROVIDED_BUILD_ONLY",
        "review_scope": "External argument/code review, not independent model-side code execution",
        "max_prompt_characters": MAX_PROMPT_CHARS,
    }
    write_json(out / "run_metadata.json", run)
    required = [inputs.add("run_metadata.json", json_bytes(run), "generated frozen run identity")]
    for name in REQUIRED_DOCS:
        required.append(inputs.add("packet/" + name,
                                   read_required(packet_root / name, name), "exact frozen packet file"))
    for name in ("NATIVE_RULE_CONTRACT.md", "LATEST_UPDATE.md"):
        if (packet_root / name).exists():
            required.append(inputs.add("packet/" + name,
                                       read_required(packet_root / name, name), "exact frozen packet file"))
    required.extend(add_original_sources(packet_root, inputs))
    for name, raw in sorted(verification.items()):
        added = inputs.add("verification/" + name, raw, "preceding CI reproduction evidence")
        if name in ("run_results.json", "manifest_verification.json", "runtime.json"):
            required.append(added)
    optional = []
    for name in OPTIONAL_DOCS:
        if (packet_root / name).is_file():
            optional.append(inputs.add("packet/" + name, (packet_root / name).read_bytes(),
                                       "earlier local review or receipt; evidence, not a verdict instruction"))
    prompt, omitted = assemble_prompt(inputs, header, required, optional)
    (out / "prompt.txt").write_bytes(prompt)
    input_manifest = {
        "source_sha": identity["source_sha"],
        "packet_manifest_sha256": identity["packet_manifest_sha256"],
        "files": [inputs.records[n] for n in sorted(inputs.records)],
        "optional_documents_omitted_for_budget": omitted,
        "prompt_sha256": sha256(prompt), "prompt_bytes": len(prompt),
        "prompt_characters": len(prompt.decode("utf-8")),
    }
    write_json(out / "input_manifest.json", input_manifest)
    return prompt, api, run


def verify_verdict(verdict):
    require(verdict.get("native_bridge_status") in ("DERIVED_FROM_SOURCES", "NOT_DERIVED"),
            "invalid_native_bridge_status")
    require(isinstance(verdict.get("constructive_analysis"), list), "invalid_constructive_analysis")
    require(isinstance(verdict.get("next_native_obligation"), str)
            and bool(verdict["next_native_obligation"].strip()), "missing_next_native_obligation")
    if verdict["verdict"] == "ACCEPTED":
        require(all(verdict[name] == [] for name in
                    ("findings", "missing_assumptions", "counterexamples")),
                "accepted_verdict_has_unresolved_findings")


def evidence_manifest(out, status):
    records = []
    for path in sorted(out.rglob("*")):
        if path.is_file() and path != out / "manifest.json":
            raw = path.read_bytes()
            records.append({"path": path.relative_to(out).as_posix(),
                            "bytes": len(raw), "sha256": sha256(raw)})
    write_json(out / "manifest.json", {"status": status, "files": records})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", required=True, type=Path,
                        help="Empty evidence directory outside the frozen packet.")
    parser.add_argument("--verification-dir", type=Path,
                        help="Prior reproduce.py output; required for a model call.")
    parser.add_argument("--build-only", action="store_true",
                        help="Build and hash inputs; do not read a key or call a model.")
    args = parser.parse_args()
    out = args.output_dir.expanduser().resolve()
    if out.is_relative_to(ROOT):
        parser.error("--output-dir must be outside the packet")
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        parser.error("--output-dir must be empty or nonexistent")
    out.mkdir(parents=True, exist_ok=True)
    sys.dont_write_bytecode = True
    status, stage = "FAIL", "build_inputs"
    try:
        prompt, api, run = build_inputs_and_prompt(
            ROOT, out, args.verification_dir, args.build_only)
        if args.build_only:
            status = "BUILT_ONLY"
            write_json(out / "build_result.json", {
                "status": status, "model_called": False,
                "prompt_sha256": sha256(prompt), "prompt_characters": len(prompt.decode("utf-8")),
                "source_sha": run["source_sha"]})
            print("Frozen review inputs built; no model call.")
            return 0
        stage = "model_call"
        key = os.environ.get("GEMINI_API_KEY")
        require(isinstance(key, str) and bool(key.strip()), "missing_gemini_api_key")
        raw = api.call_model(out, key, prompt)
        key = None
        stage = "parse_response"
        answer, verdict, returned_model = api.parse_response(raw)
        (out / "review.txt").write_bytes(answer)
        write_json(out / "verdict.json", verdict)
        verify_verdict(verdict)
        write_json(out / "review_run.json", {
            "status": "REVIEWED", "source_sha": run["source_sha"],
            "packet_manifest_sha256": run["packet_manifest_sha256"],
            "requested_model": MODEL, "returned_model": returned_model,
            "prompt_sha256": sha256(prompt), "response_sha256": sha256(raw),
            "review_sha256": sha256(answer), "verdict": verdict["verdict"],
            "native_bridge_status": verdict["native_bridge_status"],
            "input_manifest_sha256": sha256((out / "input_manifest.json").read_bytes())})
        status = verdict["verdict"]
        print("External review completed: " + status + ".")
        return 0 if status == "ACCEPTED" else 1
    except Exception as exc:
        failure = {"status": "FAIL", "stage": stage, "error_type": type(exc).__name__}
        if isinstance(exc, EvidenceError):
            failure["code"] = str(exc)
        http_status = getattr(exc, "code", None)
        if type(http_status) is int:
            failure["http_status"] = http_status
        write_json(out / "failure.json", failure)
        # Never print generic exception text, response bodies, headers or keys.
        print("Review driver failed; sanitized evidence retained.", file=sys.stderr)
        if isinstance(exc, EvidenceError):
            print("Validation code: " + str(exc), file=sys.stderr)
        return 1
    finally:
        evidence_manifest(out, status)


if __name__ == "__main__":
    raise SystemExit(main())
