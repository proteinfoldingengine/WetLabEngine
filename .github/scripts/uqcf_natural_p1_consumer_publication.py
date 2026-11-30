"""Separate immutable prompt, source and raw-review publication audit."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import urllib.error

from uqcf_natural_p1_consumer_review import (BASE, FILES, OUT, SCIENCE, build_prompt,
    documents, identity, source_material)


TARGET = Path("natural_p1_consumer_publication")
MODEL = "gemini-3.1-pro-preview"


def sha256(raw):
    return hashlib.sha256(raw).hexdigest()


def audit():
    manifest = json.loads((OUT / "artifact_manifest.json").read_bytes())
    required = {"integrity.json", "prompt.txt", "model_metadata.json", "request.json",
                "response.json", "review.txt", "verdict.json", "review_identity.json"}
    if not required.issubset(manifest):
        raise ValueError("incomplete original review evidence")
    for name, expected in manifest.items():
        raw = (OUT / name).read_bytes()
        if Path(name).name != name or len(raw) != expected["bytes"] or sha256(raw) != expected["sha256"]:
            raise ValueError("review artifact mismatch")

    docs = documents()
    sources, excerpts = source_material(docs)
    prompt = build_prompt(docs, excerpts)
    integrity = json.loads((OUT / "integrity.json").read_bytes())
    review = json.loads((OUT / "review_identity.json").read_bytes())
    current = identity()
    if integrity.get("status") != "PASS" or integrity.get("scientific_execution") is not False:
        raise ValueError("invalid integrity evidence")
    if any(integrity.get(k) != v or review.get(k) != v for k, v in current.items()):
        raise ValueError("run identity mismatch")
    if integrity.get("documents") != {name: sha256(raw) for name, raw in docs.items()}:
        raise ValueError("document identity mismatch")
    if integrity.get("sources") != sources:
        raise ValueError("source manifest mismatch")
    if (OUT / "prompt.txt").read_bytes() != prompt or review.get("prompt_sha256") != sha256(prompt):
        raise ValueError("exact prompt mismatch")

    metadata = json.loads((OUT / "model_metadata.json").read_bytes())
    if metadata.get("name") != "models/" + MODEL or "generateContent" not in metadata.get("supportedGenerationMethods", []):
        raise ValueError("model availability evidence mismatch")
    expected_request = {"contents": [{"role": "user", "parts": [{"text": prompt.decode("utf-8")}]}],
                        "generationConfig": {"temperature": 0, "maxOutputTokens": 32768,
                                             "responseMimeType": "application/json"}}
    request = (json.dumps(expected_request, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8")
    if (OUT / "request.json").read_bytes() != request:
        raise ValueError("request bytes mismatch")
    raw_response = (OUT / "response.json").read_bytes()
    if review.get("response_sha256") != sha256(raw_response):
        raise ValueError("response digest mismatch")
    response = json.loads(raw_response)
    returned = response.get("modelVersion")
    if returned != review.get("model_returned") or not isinstance(returned, str) or not (returned == MODEL or returned.startswith(MODEL + "-")):
        raise ValueError("returned model mismatch")
    candidates = response.get("candidates")
    if response.get("promptFeedback", {}).get("blockReason") or not isinstance(candidates, list) or len(candidates) != 1 or candidates[0].get("finishReason") != "STOP":
        raise ValueError("incomplete raw response")
    answer = "\n".join(part["text"] for part in candidates[0]["content"]["parts"]
                       if not part.get("thought", False) and isinstance(part.get("text"), str)).strip().encode("utf-8")
    if answer != (OUT / "review.txt").read_bytes():
        raise ValueError("raw answer mismatch")
    verdict = json.loads(answer)
    if verdict != json.loads((OUT / "verdict.json").read_bytes()):
        raise ValueError("verdict reconstruction mismatch")
    if verdict.get("verdict") != "ACCEPTED" or any(verdict.get(k) != [] for k in ("findings", "missing_assumptions", "counterexamples")):
        raise ValueError("unresolved review objection")
    if verdict.get("native_bridge_status") != "NOT_DERIVED":
        raise ValueError("native scope mismatch")

    TARGET.mkdir(exist_ok=True)
    receipt = dict(current, status="PASS", scientific_sha=SCIENCE, model=returned,
                   documents=integrity["documents"], source_count=len(sources), sources=sources,
                   prompt_sha256=sha256(prompt), response_sha256=sha256(raw_response),
                   scientific_execution=False, native_bridge="NOT_DERIVED")
    (TARGET / "publication.json").write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print("Separate immutable source, prompt and raw-response publication audit PASS.")


def main():
    TARGET.mkdir(exist_ok=True)
    try:
        audit()
    except Exception as exc:
        if isinstance(exc, urllib.error.HTTPError):
            (TARGET / "http-error.bin").write_bytes(exc.read())
        (TARGET / "failure.json").write_text(json.dumps(
            {"status": "PUBLICATION_AUDIT_FAILED", "error_type": type(exc).__name__,
             "http_status": getattr(exc, "code", None)}, indent=2) + "\n", encoding="utf-8")
        raise SystemExit("Publication audit failed; original review evidence retained.")
    finally:
        (TARGET / "artifact_manifest.json").write_text(json.dumps({
            p.name: {"bytes": p.stat().st_size, "sha256": sha256(p.read_bytes())}
            for p in TARGET.iterdir() if p.is_file() and p.name != "artifact_manifest.json"},
            indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
