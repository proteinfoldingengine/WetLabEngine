#!/usr/bin/env python3
from __future__ import annotations

import base64
import hashlib
import json
import os
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "ResearchHistory/UQCF-GEM/research/physical-bridge/restriction_operational_access"
FROZEN_SHA = "c9c42bd22ec927cd336066cca908c984f9971ee4"
CORE = [
    "README.md",
    "SOURCE.md",
    "restriction_math/PROOF_REPORT.md",
    "binding_audit/REPORT.md",
    "run_results.json",
    "MANIFEST.json",
]
REPO = "proteinfoldingengine/WetLabEngine"


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def write_json(path: Path, value) -> None:
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def run(*args: str, cwd: Path = ROOT) -> subprocess.CompletedProcess:
    return subprocess.run(args, cwd=cwd, text=True, capture_output=True, check=True)


def manifest(directory: Path) -> None:
    rows = []
    for path in sorted(p for p in directory.rglob("*") if p.is_file() and p.name != "ARTIFACT_MANIFEST.json"):
        rows.append({"path": str(path.relative_to(directory)), "sha256": sha(path.read_bytes()), "bytes": path.stat().st_size})
    write_json(directory / "ARTIFACT_MANIFEST.json", {"files": rows})


def validate_manifest(directory: Path) -> None:
    data = json.loads((directory / "ARTIFACT_MANIFEST.json").read_text())
    for row in data["files"]:
        path = directory / row["path"]
        assert path.is_file()
        raw = path.read_bytes()
        assert sha(raw) == row["sha256"] and len(raw) == row["bytes"]


def packet() -> bytes:
    sections = []
    for rel in CORE[:4]:
        raw = (BASE / rel).read_text(encoding="utf-8")
        sections.append(f"\n\n===== {rel} =====\n\n{raw}")
    scope = """
Review the complete argument, not merely the numerical response. In particular:
1. Re-check the support-dominance theorem, selected/adaptive qualification, and local conditional-state bound.
2. Re-check the correction that the compressed effects are one POVM whose binary coarse-grainings are jointly measurable; noncommutativity and generated M2 do not by themselves establish incompatibility or physical access.
3. Re-check the conditional stock-absorber construction on Q, including quiet-state fixation, deficit 1/4 -> 1/16, loss probability 3/16, the common-loss versus loss-resolved alternatives, and the full-extension covariance qualification.
4. Challenge the physical correspondence: the triad binding, coordination of loss environments and invocation remain supplied. Decide whether any inspected source actually binds the writer rays to the absorber axes or supplies a live caller.
5. Assess the post-publication challenge that an equivariant coherent common return carries a sign-representation environment direction, while two sequential stock coordinate-writer calls populate only the exchange-symmetric sector because their native K_i commute. Treat this as a challenge to the positive construction, not as frozen evidence unless it follows from the packet.
6. Preserve adverse findings. Do not infer a probability law, observer receiver, autonomous launch, matching-coordinate event, or native bridge from a conditional channel calculation.
"""
    schema = """
Return exactly one JSON object with:
- verdict: one of ACCEPTED, REVISE, FAIL
- findings: array of strings
- missing_assumptions: array of strings
- counterexamples: array of strings
- limitations: array of strings
A verdict may accept the conditional mathematics while rejecting a native/physical claim. Explicitly state whether the strongest defensible result is conditional and identify the first unsupported correspondence. Do not use markdown outside the JSON object.
"""
    return ("You are an independent whole-argument scientific reviewer.\n" + scope + schema + "".join(sections)).encode("utf-8")


def verify(out: Path) -> None:
    subprocess.run(["git", "cat-file", "-e", FROZEN_SHA + "^{commit}"], cwd=ROOT, check=True)
    subprocess.run(["git", "diff", "--exit-code", FROZEN_SHA, "--", str(BASE.relative_to(ROOT))], cwd=ROOT, check=True)
    manifest_run = run(sys.executable, "VERIFY_MANIFEST.py", cwd=BASE)
    audit_run = run(sys.executable, "run_audit.py", cwd=BASE)
    published = json.loads((BASE / "run_results.json").read_text())
    assert published["all_assertions_passed"] is True
    assert published["native_initiation_derived"] is False
    hashes = {rel: sha((BASE / rel).read_bytes()) for rel in CORE}
    prompt = packet()
    (out / "review_input.md").write_bytes(prompt)
    (out / "verify_manifest.stdout").write_text(manifest_run.stdout, encoding="utf-8")
    (out / "verify_manifest.stderr").write_text(manifest_run.stderr, encoding="utf-8")
    (out / "run_audit.stdout").write_text(audit_run.stdout, encoding="utf-8")
    (out / "run_audit.stderr").write_text(audit_run.stderr, encoding="utf-8")
    write_json(out / "integrity.json", {
        "status": "PASS",
        "frozen_sha": FROZEN_SHA,
        "workflow_sha": os.environ.get("GITHUB_SHA"),
        "core_sha256": hashes,
        "prompt_sha256": sha(prompt),
        "native_bridge_status": "NOT_DERIVED",
        "external_review_completed": False,
    })
    manifest(out)


def review(out: Path, previous: Path) -> None:
    validate_manifest(previous)
    integrity = json.loads((previous / "integrity.json").read_text())
    assert integrity["status"] == "PASS" and integrity["frozen_sha"] == FROZEN_SHA
    prompt = (previous / "review_input.md").read_bytes()
    assert sha(prompt) == integrity["prompt_sha256"]
    sys.path.insert(0, str(ROOT / ".github/scripts"))
    from uqcf_preparability_review import call_model, parse_response
    (out / "prompt.txt").write_bytes(prompt)
    raw = call_model(out, os.environ["GEMINI_API_KEY"], prompt)
    answer, verdict, model = parse_response(raw)
    (out / "review.txt").write_bytes(answer)
    write_json(out / "verdict.json", verdict)
    write_json(out / "review_identity.json", {
        "frozen_sha": FROZEN_SHA,
        "workflow_sha": os.environ.get("GITHUB_SHA"),
        "model": model,
        "verdict": verdict["verdict"],
        "response_sha256": sha(raw),
        "prompt_sha256": sha(prompt),
        "request_sha256": sha((out / "request.json").read_bytes()),
        "model_metadata_sha256": sha((out / "model_metadata.json").read_bytes()),
        "native_bridge_status": "NOT_DERIVED",
    })
    manifest(out)


def read_github(path: str, ref: str) -> tuple[bytes, str]:
    url = "https://api.github.com/repos/" + REPO + "/contents/" + urllib.parse.quote(path, safe="/") + "?ref=" + ref
    req = urllib.request.Request(url, headers={
        "Authorization": "Bearer " + os.environ["GH_READ_TOKEN"],
        "Accept": "application/vnd.github+json",
    })
    with urllib.request.urlopen(req, timeout=60) as response:
        data = json.load(response)
    return base64.b64decode(data["content"]), data["sha"]


def publication(out: Path, previous: Path, reviewed: Path) -> None:
    validate_manifest(previous)
    validate_manifest(reviewed)
    integrity = json.loads((previous / "integrity.json").read_text())
    identity = json.loads((reviewed / "review_identity.json").read_text())
    assert identity["frozen_sha"] == FROZEN_SHA
    assert identity["response_sha256"] == sha((reviewed / "response.json").read_bytes())
    assert identity["prompt_sha256"] == sha((reviewed / "prompt.txt").read_bytes())
    assert (reviewed / "prompt.txt").read_bytes() == (previous / "review_input.md").read_bytes()
    sys.path.insert(0, str(ROOT / ".github/scripts"))
    from uqcf_preparability_review import parse_response
    answer, verdict, model = parse_response((reviewed / "response.json").read_bytes())
    assert answer == (reviewed / "review.txt").read_bytes()
    assert verdict == json.loads((reviewed / "verdict.json").read_text())
    assert model == identity["model"]
    immutable = []
    for rel in CORE:
        repo_path = str((BASE / rel).relative_to(ROOT))
        raw, blob = read_github(repo_path, FROZEN_SHA)
        assert raw == (BASE / rel).read_bytes()
        immutable.append({"path": repo_path, "blob": blob, "sha256": sha(raw)})
    write_json(out / "publication_audit.json", {
        "status": "PASS",
        "frozen_sha": FROZEN_SHA,
        "workflow_sha": os.environ.get("GITHUB_SHA"),
        "review_verdict": verdict["verdict"],
        "model": model,
        "response_sha256": sha((reviewed / "response.json").read_bytes()),
        "immutable_readback": immutable,
        "adverse_evidence_preserved": True,
        "native_bridge_status": "NOT_DERIVED",
        "physical_result_claimed": False,
    })
    shutil.copy2(reviewed / "response.json", out / "response.raw.json")
    shutil.copy2(reviewed / "review.txt", out / "review.txt")
    shutil.copy2(reviewed / "verdict.json", out / "verdict.json")
    manifest(out)


def archive(out: Path, previous: Path, reviewed: Path, published: Path) -> None:
    for source in (previous, reviewed, published):
        validate_manifest(source)
    shutil.copytree(previous, out / "verification")
    shutil.copytree(reviewed, out / "review")
    shutil.copytree(published, out / "publication")
    write_json(out / "ARCHIVE_RECEIPT.json", {
        "status": "PASS",
        "frozen_sha": FROZEN_SHA,
        "workflow_sha": os.environ.get("GITHUB_SHA"),
        "run_id": os.environ.get("GITHUB_RUN_ID"),
        "native_bridge_status": "NOT_DERIVED",
    })
    manifest(out)


def main() -> None:
    mode = sys.argv[1]
    out = Path(sys.argv[2]).resolve()
    out.mkdir(parents=True, exist_ok=True)
    try:
        if mode == "verify":
            verify(out)
        elif mode == "review":
            review(out, Path(sys.argv[3]).resolve())
        elif mode == "publication":
            publication(out, Path(sys.argv[3]).resolve(), Path(sys.argv[4]).resolve())
        elif mode == "archive":
            archive(out, Path(sys.argv[3]).resolve(), Path(sys.argv[4]).resolve(), Path(sys.argv[5]).resolve())
        else:
            raise ValueError("unknown mode")
    except Exception as exc:
        write_json(out / "failure.json", {
            "status": "INCOMPLETE",
            "error_type": type(exc).__name__,
            "http_status": getattr(exc, "code", None),
        })
        manifest(out)
        raise


if __name__ == "__main__":
    main()
