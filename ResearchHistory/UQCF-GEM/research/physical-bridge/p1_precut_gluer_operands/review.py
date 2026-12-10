"""Replay frozen evidence and verify the repository's independent-model receipt."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / ".github/scripts"))
from uqcf_preparability_review import MODEL, call_model, parse_response

SCIENCE = "a88fb9ba666f298cc0f6406eff815f9e2683df2f"
REGISTRATION = "3205cefbf0f54250eea3a3de6e76acbf8d7482b9"
BASE = "3ec4aa66e2ce5d3080c664a4626496796abf899d"
EVIDENCE = ROOT / "precut-reader-evidence"
SCIENCE_FILES = ("CONTRACT.md", "RESULT.md", "check.py", "result.json")
ARCHIVE_FILES = [
    "ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/producer.py",
    "ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/verifier.py",
    "ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/cover.py",
    "ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/coverage.py",
    "ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/feasibility.py",
    "ResearchHistory/UQCF-GEM/demos/v16.23-overlap-descent/engine.py",
    "ResearchHistory/UQCF-GEM/demos/v16.25-pruning-refinement-closure/engine.py"
]
QUESTION = """Review the registered question, proof, stock operations and executable as evidence. Independently derive or refute all three subchart classes, the 108-pair counts and the adaptive acceptance-only obstruction. Check whether full numerical return and binary responses have been distinguished, whether the live graded arrays are supplied, and whether any existing stock behavior chooses the restrictions or writes the return into the receiver. Verify all positive results with their exact premises. Give JSON with verdict ACCEPTED, REVISE or FAIL, findings, missing_assumptions, counterexamples and limitations arrays."""


def frozen(path, revision):
    name = str(path.relative_to(ROOT))
    data = subprocess.check_output(["git", "show", revision + ":" + name])
    if path.read_bytes() != data:
        raise ValueError("Frozen input mismatch: " + name)
    return data


def replay_and_prompt():
    pieces = [QUESTION.encode()]
    for name in SCIENCE_FILES:
        path = HERE / name
        contents = frozen(path, SCIENCE)
        if name == "CONTRACT.md":
            frozen(path, REGISTRATION)
        pieces.extend([("\nEXHIBIT " + name + "\n").encode(), contents])
    for name in ARCHIVE_FILES:
        contents = frozen(ROOT / name, BASE)
        pieces.extend([("\nARCHIVE " + name + "\n").encode(), contents])
    result = subprocess.check_output([sys.executable, "-B", str(HERE / "check.py")])
    if result != (HERE / "result.json").read_bytes():
        raise ValueError("Scientific replay differs from frozen result")
    print("Reproduced all 6,840 calls and stock-run counts byte for byte.", flush=True)
    return b"".join(pieces)


def receipt(prompt, raw):
    _, answer, returned = parse_response(raw)
    return {
        "run_id": os.environ["GITHUB_RUN_ID"], "attempt": os.environ["GITHUB_RUN_ATTEMPT"],
        "runner_sha": os.environ["GITHUB_SHA"], "science": SCIENCE, "registration": REGISTRATION,
        "base": BASE, "requested_model": MODEL, "returned_model": returned,
        "review": answer, "prompt_sha256": hashlib.sha256(prompt).hexdigest(),
        "response_sha256": hashlib.sha256(raw).hexdigest()
    }


def main(mode):
    prompt = replay_and_prompt()
    if mode == "review":
        EVIDENCE.mkdir()
        (EVIDENCE / "prompt.txt").write_bytes(prompt)
        raw = call_model(EVIDENCE, os.environ["GEMINI_API_KEY"], prompt)
        row = receipt(prompt, raw)
        (EVIDENCE / "receipt.json").write_text(json.dumps(row, sort_keys=True, indent=2)+"\n")
    elif mode == "audit":
        raw = (EVIDENCE / "response.json").read_bytes()
        row = receipt(prompt, raw)
        request = json.loads((EVIDENCE / "request.json").read_bytes())
        metadata = json.loads((EVIDENCE / "model_metadata.json").read_bytes())
        assert (EVIDENCE / "prompt.txt").read_bytes() == prompt
        assert request["contents"][0]["parts"][0]["text"].encode() == prompt
        assert metadata["name"] == "models/" + MODEL
        assert json.loads((EVIDENCE / "receipt.json").read_bytes()) == row
        print("RECEIPT " + json.dumps(row, sort_keys=True), flush=True)
    else:
        raise ValueError("Unknown mode")


if __name__ == "__main__":
    main(sys.argv[1])
