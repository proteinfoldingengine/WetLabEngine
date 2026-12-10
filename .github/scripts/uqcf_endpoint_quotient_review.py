#!/usr/bin/env python3
from __future__ import annotations
import base64, hashlib, json, os, shutil, subprocess, sys, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "ResearchHistory/UQCF-GEM/research/physical-bridge/endpoint_quotient_supplement"
FROZEN_SHA = "e02acc2af7ee8abdf41040b7701200ef398a305c"
AUTH_SHA = "0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8"
REPO = "proteinfoldingengine/WetLabEngine"
CORE = ["RESULT.md", "verify_endpoint_quotient.py", "MANIFEST.json"]
SOURCES = {
    "ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/model.py":
        "a4a6407990c36084ab3b6e8e7da9022a4f9d63a8",
    "ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/mechanisms.py":
        "ab3541cba29d5e1ebd4fe6c56128daf020c1a81f",
    "ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/universe.py":
        "517ab8e20bc364c106e9a9b3ffaac23dc3a3b258",
    "ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/verifier.py":
        "e19999dfd46cd134d8191a59da7b8bf2cdb74b43",
}


def sha(data): return hashlib.sha256(data).hexdigest()
def writej(path, value): path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")
def run(*args, cwd=ROOT): return subprocess.run(args, cwd=cwd, text=True, capture_output=True, check=True)


def artifact_manifest(directory):
    rows = []
    for path in sorted(p for p in directory.rglob("*") if p.is_file() and p.name != "ARTIFACT_MANIFEST.json"):
        data = path.read_bytes()
        rows.append({"path": str(path.relative_to(directory)), "sha256": sha(data), "bytes": len(data)})
    writej(directory / "ARTIFACT_MANIFEST.json", {"files": rows})


def validate_artifact(directory):
    data = json.loads((directory / "ARTIFACT_MANIFEST.json").read_text())
    for row in data["files"]:
        payload = (directory / row["path"]).read_bytes()
        assert sha(payload) == row["sha256"] and len(payload) == row["bytes"]


def git_bytes(commit, path):
    return subprocess.check_output(["git", "show", f"{commit}:{path}"], cwd=ROOT)


def review_packet():
    sections = []
    for rel in CORE:
        sections.append(f"\n\n===== FROZEN SUPPLEMENT: {rel} =====\n\n" + (BASE / rel).read_text())
    for path in SOURCES:
        sections.append(f"\n\n===== IMMUTABLE SOURCE: {path} =====\n\n" + git_bytes(AUTH_SHA, path).decode())
    scope = r"""
Independently review the complete endpoint-quotient supplement and its immutable v16.54 source.
Keep native informational structure, necessary mathematics, physical identification, and verification separate.

Required checks:
1. Reconstruct Path.packet and toggle exactly. Verify that the first actual edit is the minimum presentation index j with y in A_j and x absent from A_j, because earlier y-holders already containing x are no-ops.
2. Decide whether first-edit compatibility is a necessary correction to PR comment 7595481469 and whether omitting it admits false operands.
3. Audit the original M1 universe. Confirm whether it admits all ordered distinct pairs and therefore does not itself impose minimum-cover co-occurrence.
4. Prove or refute the supplement's conditional minimum-cover lemma: if tau(A)=q and one packet endpoint C_y has tau(C_y)=q-1, then x and y occur together in a q-element minimum cover of A.
5. Prove or refute the endpoint-quotient theorem. After the observed first edit B, is C_y exactly B plus x on M_y={j:y in A_j and x not in B_j}? Is endpoint independence over the eligible set equivalent to equality of all residual masks?
6. Recompute the positive fixture, both minimum covers, first-edit compatibility, common mask, identical endpoint, and 3->3->2 cover counts.
7. Recompute the different-mask adverse fixture and the first-edit-incompatible fixture. Preserve the isolated-toggle control: the same first edit alone does not execute any receiver continuation.
8. Determine the strongest premise actually removed. In particular, decide whether the positive fixture eliminates a separate literal-y/receiver-address choice only after inherited M1 packet typing is fixed.
9. Identify the first unsupported correspondence. Decide whether on the positive fixture it is now (accepted event,current provenance-bound state)->inherited M1 packet operation type, while operand relation/receiver domain remains unresolved outside the common-mask class.
10. Do not identify a coordinate, cover, mask, fiber product, or software diagnostic with a physical receiver. Do not infer event typing, occurrence, probability, a new dispatcher/reader, general receiver availability, PN/Bl/Side, Path B, broad C3/C4-C6, or physical origin.
11. Audit the frozen verifier's scope: it checks only three literal fixtures and must not be described as an exhaustive campaign or as independent scientific acceptance.

Return exactly one JSON object with:
- verdict: ACCEPTED, REVISE, or FAIL
- findings: array of strings
- missing_assumptions: array of strings
- counterexamples: array of strings
- limitations: array of strings
Explicitly state the strongest defensible advance, the correction to comment 7595481469, and the first unsupported correspondence. No markdown outside the JSON.
"""
    return ("You are the independent whole-argument scientific reviewer.\n" + scope + "".join(sections)).encode()


def verify(out):
    for commit in (FROZEN_SHA, AUTH_SHA):
        subprocess.run(["git", "cat-file", "-e", commit + "^{commit}"], cwd=ROOT, check=True)
    subprocess.run(["git", "diff", "--exit-code", FROZEN_SHA, "HEAD", "--", str(BASE.relative_to(ROOT))], cwd=ROOT, check=True)
    frozen = json.loads((BASE / "MANIFEST.json").read_text())
    assert frozen["authoritative_source_commit"] == AUTH_SHA
    for rel in ("RESULT.md", "verify_endpoint_quotient.py"):
        assert sha((BASE / rel).read_bytes()) == frozen["files"][rel]
    for path, blob in SOURCES.items():
        assert frozen["source_blobs"][path] == blob
        actual = run("git", "rev-parse", f"{AUTH_SHA}:{path}").stdout.strip()
        assert actual == blob
    check = run(sys.executable, "verify_endpoint_quotient.py", cwd=BASE)
    prompt = review_packet()
    (out / "review_input.md").write_bytes(prompt)
    (out / "fixture_check.stdout").write_text(check.stdout)
    (out / "fixture_check.stderr").write_text(check.stderr)
    writej(out / "integrity.json", {
        "status": "PASS", "frozen_sha": FROZEN_SHA, "authoritative_source_sha": AUTH_SHA,
        "workflow_sha": os.getenv("GITHUB_SHA"), "prompt_sha256": sha(prompt),
        "core_sha256": {rel: sha((BASE / rel).read_bytes()) for rel in CORE},
        "source_blobs": SOURCES, "verification_domain": "three literal fixtures only",
        "native_bridge_status": "NOT_DERIVED", "external_review_completed": False,
    })
    artifact_manifest(out)


def review(out, previous):
    validate_artifact(previous)
    integrity = json.loads((previous / "integrity.json").read_text())
    prompt = (previous / "review_input.md").read_bytes()
    assert integrity["frozen_sha"] == FROZEN_SHA and sha(prompt) == integrity["prompt_sha256"]
    sys.path.insert(0, str(ROOT / ".github/scripts"))
    from uqcf_preparability_review import call_model, parse_response
    (out / "prompt.txt").write_bytes(prompt)
    raw = call_model(out, os.environ["GEMINI_API_KEY"], prompt)
    answer, verdict, model = parse_response(raw)
    (out / "review.txt").write_bytes(answer)
    writej(out / "verdict.json", verdict)
    writej(out / "review_identity.json", {
        "frozen_sha": FROZEN_SHA, "authoritative_source_sha": AUTH_SHA,
        "workflow_sha": os.getenv("GITHUB_SHA"), "model": model, "verdict": verdict["verdict"],
        "response_sha256": sha(raw), "prompt_sha256": sha(prompt),
        "request_sha256": sha((out / "request.json").read_bytes()),
        "model_metadata_sha256": sha((out / "model_metadata.json").read_bytes()),
        "native_bridge_status": "NOT_DERIVED",
    })
    artifact_manifest(out)


def github_read(path, ref):
    url = "https://api.github.com/repos/" + REPO + "/contents/" + urllib.parse.quote(path, safe="/") + "?ref=" + ref
    request = urllib.request.Request(url, headers={
        "Authorization": "Bearer " + os.environ["GH_READ_TOKEN"],
        "Accept": "application/vnd.github+json",
    })
    with urllib.request.urlopen(request, timeout=60) as response:
        data = json.load(response)
    return base64.b64decode(data["content"]), data["sha"]


def publication(out, previous, reviewed):
    validate_artifact(previous)
    validate_artifact(reviewed)
    identity = json.loads((reviewed / "review_identity.json").read_text())
    assert identity["frozen_sha"] == FROZEN_SHA
    raw_response = (reviewed / "response.json").read_bytes()
    assert identity["response_sha256"] == sha(raw_response)
    assert (reviewed / "prompt.txt").read_bytes() == (previous / "review_input.md").read_bytes()
    sys.path.insert(0, str(ROOT / ".github/scripts"))
    from uqcf_preparability_review import parse_response
    answer, verdict, model = parse_response(raw_response)
    assert answer == (reviewed / "review.txt").read_bytes()
    assert verdict == json.loads((reviewed / "verdict.json").read_text()) and model == identity["model"]
    reads = []
    for rel in CORE:
        path = str((BASE / rel).relative_to(ROOT))
        payload, blob = github_read(path, FROZEN_SHA)
        assert payload == (BASE / rel).read_bytes()
        reads.append({"path": path, "ref": FROZEN_SHA, "blob": blob, "sha256": sha(payload)})
    for path, expected_blob in SOURCES.items():
        payload, blob = github_read(path, AUTH_SHA)
        assert blob == expected_blob and payload == git_bytes(AUTH_SHA, path)
        reads.append({"path": path, "ref": AUTH_SHA, "blob": blob, "sha256": sha(payload)})
    writej(out / "publication_audit.json", {
        "status": "PASS", "frozen_sha": FROZEN_SHA, "authoritative_source_sha": AUTH_SHA,
        "workflow_sha": os.getenv("GITHUB_SHA"), "review_verdict": verdict["verdict"],
        "model": model, "response_sha256": sha(raw_response), "immutable_readback": reads,
        "adverse_evidence_preserved": True, "physical_result_claimed": False,
        "native_bridge_status": "NOT_DERIVED",
    })
    for source, target in (("response.json", "response.raw.json"), ("review.txt", "review.txt"), ("verdict.json", "verdict.json")):
        shutil.copy2(reviewed / source, out / target)
    artifact_manifest(out)


def archive(out, previous, reviewed, published):
    for directory in (previous, reviewed, published):
        validate_artifact(directory)
    shutil.copytree(previous, out / "verification")
    shutil.copytree(reviewed, out / "review")
    shutil.copytree(published, out / "publication")
    writej(out / "ARCHIVE_RECEIPT.json", {
        "status": "PASS", "frozen_sha": FROZEN_SHA, "authoritative_source_sha": AUTH_SHA,
        "workflow_sha": os.getenv("GITHUB_SHA"), "run_id": os.getenv("GITHUB_RUN_ID"),
        "run_attempt": os.getenv("GITHUB_RUN_ATTEMPT"), "native_bridge_status": "NOT_DERIVED",
    })
    artifact_manifest(out)


def main():
    mode = sys.argv[1]
    out = Path(sys.argv[2]).resolve()
    out.mkdir(parents=True, exist_ok=True)
    try:
        if mode == "verify": verify(out)
        elif mode == "review": review(out, Path(sys.argv[3]).resolve())
        elif mode == "publication": publication(out, Path(sys.argv[3]).resolve(), Path(sys.argv[4]).resolve())
        elif mode == "archive": archive(out, Path(sys.argv[3]).resolve(), Path(sys.argv[4]).resolve(), Path(sys.argv[5]).resolve())
        else: raise ValueError("mode")
    except Exception as exc:
        failure = {"status": "INCOMPLETE", "error_type": type(exc).__name__, "error": str(exc),
                   "http_status": getattr(exc, "code", None), "mode": mode}
        if isinstance(exc, subprocess.CalledProcessError):
            failure.update({"cmd": exc.cmd, "returncode": exc.returncode,
                            "stdout": exc.stdout, "stderr": exc.stderr})
        writej(out / "failure.json", failure)
        artifact_manifest(out)
        raise


if __name__ == "__main__":
    main()
