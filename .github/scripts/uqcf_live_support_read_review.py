"""Replay the live support-read controls and audit the independent Gemini review."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

from uqcf_preparability_review import MODEL, call_model, parse_response

SCIENCE = "87a7f6793764ed8e57cabb8879b0657f495f20e6"
HISTORICAL = "63bdb1e6c38b13385213e3003b1415374914afb4"
SCIENCE_DIR = Path("ResearchHistory/UQCF-GEM/research/physical-bridge/eight_site_live_support_read")
HIST = Path(".historical") / "ResearchHistory/UQCF-GEM/demos"
M1 = HIST / "v16.54-parent-support-connectivity"
OUTPUT = Path("live_support_review_evidence")
DOCS = ["CONTRACT.md", "RESULT.md", "replay.py"]
SOURCES = [M1 / "model.py", M1 / "mechanisms.py"]


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def write_json(name, value):
    (OUTPUT / name).write_text(json.dumps(value, sort_keys=True, indent=2) + "\n")


def identity():
    return {"science_sha": SCIENCE, "archive_sha": HISTORICAL, 
            "workflow_sha": os.environ["GITHUB_WORKFLOW_SHA"], "head_sha": os.environ["GITHUB_SHA"],
            "run_id": os.environ["GITHUB_RUN_ID"], "run_attempt": os.environ["GITHUB_RUN_ATTEMPT"]}


def replay():
    original_head = subprocess.check_output(["git", "-C", ".historical", "rev-parse", "HEAD"]).decode().strip()
    require(original_head == HISTORICAL, "Historical checkout mismatch")
    for name in [*DOCS, "result.json"]:
        path = SCIENCE_DIR / name
        pinned = subprocess.check_output(["git", "show", f"{SCIENCE}:{path.as_posix()}"])
        require(pinned == path.read_bytes(), "Frozen input differs: " + name)
    for path in SOURCES:
        relative = path.relative_to(".historical").as_posix()
        pinned = subprocess.check_output(["git", "-C", ".historical", "show", f"{HISTORICAL}:{relative}"])
        require(pinned == path.read_bytes(), "Archived source differs: " + relative)
    actual = subprocess.check_output([sys.executable, "-B", str(SCIENCE_DIR / "replay.py"), str(M1)])
    require(actual == (SCIENCE_DIR / "result.json").read_bytes(), "Output differs from the frozen evidence")
    (OUTPUT / "result.json").write_bytes(actual)
    write_json("replay.json", {**identity(), "actual_output_sha256": digest(actual),
                               "source_sha256": {str(p): digest(p.read_bytes()) for p in SOURCES}})


def packet():
    task = """Independently review the bounded live M1 tests. The source files, replay, prospectively committed contract, claim, and GitHub runner output follow as evidence. Check the eligibility denominator and two mirrors, side effects and ordering of the hook, same path and same entry snapshot across both calls, producer edits versus observer edits, matched sham comparison, attempts versus successful child gains, the suffix oracle, the endpoint comparison and its temporal interpretation. Are any positive or negative claims broader than the code? Can an already supplied second pass react locally to the missing label, when does it do so, and was its start caused by the loss? Identify concrete counterexamples or corrections. Judge this finite software claim without promoting it to an autonomous event or physical law. Return one JSON object with verdict ACCEPTED, REVISE or FAIL plus arrays findings, missing_assumptions, counterexamples, limitations.\n"""
    parts = [task.encode()]
    for path in [*[SCIENCE_DIR / name for name in DOCS], *SOURCES, OUTPUT / "result.json", OUTPUT / "replay.json"]:
        parts += [f"\\nBEGIN {path.as_posix()}\\n".encode(), path.read_bytes(), b"\\nEND\\n"]
    return b"".join(parts)


def record_response(raw):
    answer, verdict, model = parse_response(raw)
    (OUTPUT / "review.txt").write_bytes(answer)
    write_json("verdict.json", verdict)
    write_json("identity.json", {**identity(), "model":model, "model_requested":MODEL,
                                 "prompt_sha256":digest(packet()), "response_sha256":digest(raw),
                                 "verdict":verdict["verdict"]})


def review():
    prompt = packet()
    (OUTPUT / "prompt.txt").write_bytes(prompt)
    record_response(call_model(OUTPUT, os.environ["GEMINI_API_KEY"], prompt))


def manifest():
    return {p.name:digest(p.read_bytes()) for p in OUTPUT.iterdir() if p.is_file()}


def audit():
    received = manifest()
    replay()
    prompt = packet()
    require((OUTPUT / "prompt.txt").read_bytes() == prompt, "Prompt reconstruction differs")
    request = json.loads((OUTPUT / "request.json").read_bytes())
    require(request["contents"][0]["parts"][0]["text"].encode() == prompt, "Submitted prompt differs")
    metadata = json.loads((OUTPUT / "model_metadata.json").read_bytes())
    require(metadata["name"] == "models/" + MODEL, "Model identity mismatch")
    record_response((OUTPUT / "response.json").read_bytes())
    require(manifest() == received, "Separate-runner byte comparisons differ")
    verdict = json.loads((OUTPUT / "verdict.json").read_bytes())["verdict"]
    write_json("publication.json", {**identity(), "verdict": verdict, "artifact_sha256": received})
    print("Reproduced the live-control output and audited Gemini verdict:", verdict)
    print((OUTPUT / "review.txt").read_text())


if __name__ == "__main__":
    OUTPUT.mkdir(exist_ok=True)
    {"replay":replay, "review":review, "audit":audit}[sys.argv[1]]()
