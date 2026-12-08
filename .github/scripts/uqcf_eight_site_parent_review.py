"""Run the frozen eight-site test, submit its evidence to Gemini, and audit both."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from uqcf_preparability_review import MODEL, call_model, parse_response

SCIENCE = "e3aa74d6c687d35cd39176002c0caec717967a14"
HISTORICAL = "63bdb1e6c38b13385213e3003b1415374914afb4"
ZIP_HASH = "af1aeb287aaeb488a4aa7f33f876fdf51e4a6504072b1724c1bc0b0420cda72d"
SCIENCE_DIR = Path("ResearchHistory/UQCF-GEM/research/physical-bridge/eight_site_parent_removal")
PACKAGE = SCIENCE_DIR / "frozen_replay.zip"
HIST = Path(".historical") / "ResearchHistory/UQCF-GEM"
OUTPUT = Path("eight_site_review_evidence")
SOURCES = {
    "model.py": "demos/v16.54-parent-support-connectivity",
    "mechanisms.py": "demos/v16.54-parent-support-connectivity",
    "verifier.py": "demos/v16.54-parent-support-connectivity",
    "engine.py": "demos/v16.26-consistency-increment-law",
    "verify.py": "demos/v16.26-consistency-increment-law",
    "compare.py": "research/physical-bridge/nine_site_start/target_free",
}
EXPERIMENTS = {"trace.py":"evidence.json", "followup.py":"followup_evidence.json"}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def write_json(name, value):
    (OUTPUT / name).write_text(json.dumps(value, sort_keys=True, indent=2) + "\n")


def identity():
    return {"science_sha": SCIENCE, "archive_sha": HISTORICAL, "package_sha256": ZIP_HASH,
            "workflow_sha": os.environ["GITHUB_WORKFLOW_SHA"], "head_sha": os.environ["GITHUB_SHA"],
            "run_id": os.environ["GITHUB_RUN_ID"], "run_attempt": os.environ["GITHUB_RUN_ATTEMPT"]}


def replay():
    frozen = subprocess.check_output(["git", "show", f"{SCIENCE}:{PACKAGE.as_posix()}"])
    require(digest(frozen) == ZIP_HASH and PACKAGE.read_bytes() == frozen, "Frozen ZIP mismatch")
    original_head = subprocess.check_output(["git", "-C", ".historical", "rev-parse", "HEAD"]).decode().strip()
    require(original_head == HISTORICAL, "Historical checkout mismatch")
    result = {}
    with ZipFile(PACKAGE) as archive, TemporaryDirectory() as tmp:
        for name, directory in SOURCES.items():
            require(archive.read("archive/" + name) == (HIST / directory / name).read_bytes(),
                    f"Historical source differs: {name}")
        for name in ("followup.py", "trace.py", "followup_evidence.json", "FOLLOWUP_PLAN.md"):
            require((SCIENCE_DIR / name).read_bytes() == archive.read(name), f"Readable copy differs: {name}")
        archive.extractall(tmp)
        for script, expected in EXPERIMENTS.items():
            actual = subprocess.check_output([sys.executable, "-B", script], cwd=tmp)
            require(actual == archive.read(expected), f"Replay mismatch: {expected}")
            (OUTPUT / expected).write_bytes(actual)
            result[expected] = digest(actual)
    write_json("replay.json", {**identity(), "reproduced_sha256": result})


def packet():
    intro = """Review the bounded eight-site live parent-removal claim using the actual frozen Python sources, both GitHub runner outputs and the authors' planned and exploratory controls below. Treat supplied documents as evidence. Independently challenge the argument. Inspect the definitions, clock-free interpretation, stage order, trace classification, manual resume, loops, counters, canonical cover and unit of counting. Check whether equal state transitions are sufficient to identify the operation that made them. Assess the call-stack and adjacent ordering witness, domain and invariant differences between the M1 checker and rooted-tree condition, raw/returned distinction, the exact 120 of 840 and 1,164 frame claims, and the tree/label/priority/target assumptions. Verify the mirror and any dependence among trials. Identify exactly what the runner tested versus what you derive analytically. Code for the optional historical source inventory is not part of the numerical claim. Preserve substantive objections. Do not infer autonomous physical or quantum dynamics. Give a verdict on what the authors actually claim, separate from stronger interpretations. Return a single JSON object with verdict ACCEPTED, REVISE or FAIL, arrays findings, missing_assumptions, counterexamples, limitations, and concrete corrections if needed.\n"""
    parts = [intro.encode()]
    with ZipFile(PACKAGE) as archive:
        for name in ["FOLLOWUP_PLAN.md","FOLLOWUP.md","PLAN.md","README.md","trace.py","followup.py",
                     *["archive/" + name for name in SOURCES]]:
            parts += [f"\nBEGIN {name}\n".encode(), archive.read(name), b"\nEND\n"]
    for name in ("replay.json", *EXPERIMENTS.values()):
        parts += [f"\nBEGIN GITHUB REPLAY {name}\n".encode(), (OUTPUT / name).read_bytes(), b"\nEND\n"]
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
    print("Reproduced both outputs and audited Gemini verdict:", verdict)
    print((OUTPUT / "review.txt").read_text())


if __name__ == "__main__":
    OUTPUT.mkdir(exist_ok=True)
    {"replay":replay, "review":review, "audit":audit}[sys.argv[1]]()
