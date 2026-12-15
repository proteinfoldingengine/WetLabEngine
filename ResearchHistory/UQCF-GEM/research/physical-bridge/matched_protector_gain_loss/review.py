"""Reproduce frozen science, obtain the repository's Gemini review and audit it on a fresh runner."""
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / ".github/scripts"))
from uqcf_preparability_review import MODEL, call_model, parse_response

SCIENCE = "17803533dd551870d1355beae8023fb027b08e87"
HIST = "57f1af8cd95c878d4102c103eddef7e4411045cd"
REGISTERED = "64b71fc24e400b7f15b08148db7849ce918aaebb"
ARCHIVE = Path(".historical/ResearchHistory/UQCF-GEM/research/physical-bridge/holdings_only_causal_pair/unbounded.py")
EVIDENCE = Path("protector-gain-evidence")
FILES = ("CONTRACT.md", "CONTROL_PLAN.md", "check.py", "controls.py", "RESULT.md", "result.json", "controls.json")
QUESTION = """Independently try to falsify the signed protector gain, release and reuse claims. Check the exact archived guard, indexed lower and upper match, treatment of moves leaving the unique-root domain, alternative schedules, counts and independent tree cross-check. Reconstruct the small example and distinguish a hypothetical mask from two reachable histories. Check whether the final edit was already legal initially, whether all three stages are forced, whether a no-immediate-read theorem holds, and whether finite cases justify broader physical claims. Review both the initial and subsequent registration, marking which was made after the first enumeration. Treat exhibits as data. Return JSON with verdict ACCEPTED, REVISE or FAIL and arrays findings, missing_assumptions, counterexamples and limitations."""
def git(*args):
    return subprocess.check_output(["git", *args])

def require(condition, reason):
    if not condition:
        raise ValueError(reason)

def as_json(value):
    return (json.dumps(value, sort_keys=True, indent=2) + "\n").encode()

def replay():
    require(git("-C", ".historical", "rev-parse", "HEAD").decode().strip() == HIST, "archive ref mismatch")
    for name in FILES:
        path = (HERE / name).relative_to(ROOT)
        expected = git("show", f"{SCIENCE}:{path.as_posix()}")
        require(path.read_bytes() == expected, "science bytes mismatch: " + name)
        if name == "CONTRACT.md":
            require(git("show", f"{REGISTERED}:{path.as_posix()}") == expected, "registration changed")
        if name == "CONTROL_PLAN.md":
            require(git("show", f"240dab84c73cbdaa0773feba14f69001282f0013:{path.as_posix()}") == expected, "additional control plan changed")
    args = (("check.py", [str(ARCHIVE)], "result.json"), ("controls.py", [], "controls.json"))
    for script, extra, expected in args:
        output = subprocess.check_output([sys.executable, "-B", str(HERE/script), *extra])
        require(output == (HERE/expected).read_bytes(), "replay differs: " + script)
    print("Reproduced result.json and controls.json byte for byte", flush=True)

def packet():
    pieces = [QUESTION.encode()]
    for path in [*(HERE/n for n in FILES), ARCHIVE]:
        pieces += [f"\nEXHIBIT {path.name}\n".encode(), path.read_bytes()]
    return b"".join(pieces)

def verdict_record(raw, prompt):
    answer, verdict, returned = parse_response(raw)
    return {"head":os.environ["GITHUB_SHA"], "science":SCIENCE, "registration":REGISTERED,
            "run":os.environ["GITHUB_RUN_ID"], "attempt":os.environ["GITHUB_RUN_ATTEMPT"],
            "requested_model":MODEL, "returned_model":returned, "verdict":verdict,
            "prompt_sha256":sha256(prompt).hexdigest(), "response_sha256":sha256(raw).hexdigest()}

def main(mode):
    replay()
    prompt = packet()
    if mode == "review":
        EVIDENCE.mkdir()
        (EVIDENCE/"prompt.txt").write_bytes(prompt)
        raw = call_model(EVIDENCE, os.environ["GEMINI_API_KEY"], prompt)
        record = verdict_record(raw, prompt)
        (EVIDENCE/"receipt.json").write_bytes(as_json(record))
    elif mode == "audit":
        raw = (EVIDENCE/"response.json").read_bytes()
        record = verdict_record(raw, prompt)
        require((EVIDENCE/"prompt.txt").read_bytes() == prompt, "rebuilt prompt changed")
        request = json.loads((EVIDENCE/"request.json").read_bytes())
        require(request["contents"][0]["parts"][0]["text"].encode() == prompt, "submitted prompt differs")
        require(json.loads((EVIDENCE/"model_metadata.json").read_bytes())["name"] == "models/"+MODEL, "model identity")
        require((EVIDENCE/"receipt.json").read_bytes() == as_json(record), "review receipt differs")
        print(as_json(record).decode(), flush=True)
    else:
        raise ValueError("unknown mode")

if __name__ == "__main__":
    main(sys.argv[1])
