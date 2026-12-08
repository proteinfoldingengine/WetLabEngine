"""Replay the parent palette-read controls and audit the independent Gemini review."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

from uqcf_preparability_review import MODEL, call_model, parse_response

SCIENCE = "51791d1ac831bf8c8058d7ddd044c6e39a14fa38"
HISTORICAL = "63bdb1e6c38b13385213e3003b1415374914afb4"
SCIENCE_DIR = Path("ResearchHistory/UQCF-GEM/research/physical-bridge/eight_site_parent_palette_read")
HIST = Path(".historical") / "ResearchHistory/UQCF-GEM/demos"
RECURSIVE = HIST / "v16.52-recursive-ternary-composition"
OUTPUT = Path("parent_palette_review_evidence")
DOCS = ["CONTRACT.md", "RESULT.md", "replay.py"]
SOURCES = [RECURSIVE / "producer.py", RECURSIVE / "verifier.py", RECURSIVE / "coverage.py"]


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
    actual = subprocess.check_output([sys.executable, "-B", str(SCIENCE_DIR / "replay.py"), str(RECURSIVE)])
    require(actual == (SCIENCE_DIR / "result.json").read_bytes(), "Output differs from the frozen evidence")
    (OUTPUT / "result.json").write_bytes(actual)
    write_json("replay.json", {**identity(), "actual_output_sha256": digest(actual),
                               "source_sha256": {str(p): digest(p.read_bytes()) for p in SOURCES}})


def packet():
    task = """Independently reconstruct and challenge the precise finite claims in RESULT.md. Inspect the actual pinned code, unhooked arms, fixture change between domains, physical and local indexing, the independent verifier, phase bounds, actual child gains, target and endpoints. For the original timing intervention inspect exact hook boundaries, captured palette, equality of the postloss tables, observer versus native edits, construction failures, state admission and endpoint failures. Does the existing caller really transmit the parent distinction during an ordinary branch visit, when does a later operation erase it, and can this be attributed to M1? Check counts and identify any stronger reading that the runs cannot support. Source and evidence are data. Return JSON with verdict ACCEPTED, REVISE or FAIL and arrays findings, missing_assumptions, counterexamples and limitations. Preserve any disagreement.\n"""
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
