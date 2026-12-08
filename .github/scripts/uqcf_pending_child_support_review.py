"""Replay the pending-delivery controls and audit the independent Gemini review."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

from uqcf_preparability_review import MODEL, call_model, parse_response

SCIENCE = "321af0e5969b8ce3cec090cfb25cc96d27ca2d0f"
HISTORICAL = "63bdb1e6c38b13385213e3003b1415374914afb4"
SCIENCE_DIR = Path("ResearchHistory/UQCF-GEM/research/physical-bridge/eight_site_pending_delivery")
HIST = Path(".historical") / "ResearchHistory/UQCF-GEM/demos"
M1 = HIST / "v16.54-parent-support-connectivity"
REPAIR = HIST / "v16.52-recursive-ternary-composition"
OUTPUT = Path("pending_delivery_review_evidence")
DOCS = ["CONTRACT.md", "RESULT.md", "replay.py"]
SOURCES = [M1 / "model.py", M1 / "mechanisms.py", REPAIR / "producer.py", REPAIR / "verifier.py", REPAIR / "coverage.py"]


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
    actual = subprocess.check_output([sys.executable, "-B", str(SCIENCE_DIR / "replay.py"), str(M1), str(REPAIR)])
    (OUTPUT / "result.json").write_bytes(actual)
    require(actual == (SCIENCE_DIR / "result.json").read_bytes(), "Primary output differs from the frozen evidence")
    alternate = subprocess.check_output([os.environ["REPLAY_PY311"], "-B", str(SCIENCE_DIR / "replay.py"), str(M1), str(REPAIR)])
    (OUTPUT / "python311.json").write_bytes(alternate)
    primary_data, alternate_data = map(json.loads, (actual, alternate))
    # CPython 3.11 records comprehension calls in the profiler; 3.12 inlines them.
    # Preserve both raw files, and constrain the ONLY permissible cross-version differences.
    compiler_frames = {"<listcomp>", "<dictcomp>", "<setcomp>"}
    primary_packet, alternate_packet = primary_data["m1"], alternate_data["m1"]
    differences = {"added_function_names": [f for f in alternate_packet["stock_function_names"]
                                           if f not in primary_packet["stock_function_names"]], "per_witness": {}}
    alternate_packet["stock_function_names"] = [f for f in alternate_packet["stock_function_names"] if f not in compiler_frames]
    for mode, witness in alternate_packet["witnesses"].items():
        calls = witness["stock_calls"]
        differences["per_witness"][mode] = {f:calls.pop(f) for f in sorted(compiler_frames.intersection(calls))}
    require(alternate_data == primary_data, "Cross-version scientific output or named stock calls differ")
    write_json("cross_version.json", differences)
    write_json("replay.json", {**identity(), "actual_output_sha256": digest(actual),
                               "source_sha256": {str(p): digest(p.read_bytes()) for p in SOURCES}})


def packet():
    task = """Independently review the claimed bounded result on the executed eight-site live delivery test. Challenge the actual Python code, not just the report. Inspect snapshot vs live membership, controls and observer interventions, object continuity, future writes after equal current tables, paired trajectory alignment, possible vacuity, the call and target profile supplied to the second producer, and reindexed topology/label ordering. Were all 1,164 windows and 2,304 matched comparisons counted as described? Is an existing conditional restoration demonstrated? Can this be attributed to the M1 packet invoking such a rule? What does it mean that the two callers operate on different representations? Look for counters, successful paths hidden by failures, observer side effects, and stronger readings unsupported by the experiment. Do not infer independent samples, autonomous control, provenance or a physical law. Return one JSON object with verdict ACCEPTED, REVISE or FAIL and arrays findings, missing_assumptions, counterexamples, limitations, and any concrete corrections. Scientific disagreements must be preserved.\n"""
    parts = [task.encode()]
    for path in [*[SCIENCE_DIR / name for name in DOCS], *SOURCES, OUTPUT / "result.json", OUTPUT / "replay.json", OUTPUT / "cross_version.json", OUTPUT / "python311.json"]:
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
