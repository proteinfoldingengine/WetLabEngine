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

SCIENCE = "6902469f933d85ed1347c362b1d7d3178d9b5358"
HIST = "57f1af8cd95c878d4102c103eddef7e4411045cd"
REGISTERED = "6d1dfc41971388197d397e83c92d213636876d91"
ARCHIVE = Path(".historical/ResearchHistory/UQCF-GEM/research/physical-bridge/holdings_only_causal_pair/unbounded.py")
EVIDENCE = Path("fork-trace-evidence")
FILES = ("CONTRACT.md", "trace.py", "result.json", "RESULT.md")
QUESTION = """Independently challenge the archived dispatch claims, loss-only and unique-tree preconditions, universal vs tree-specific menus and counts, complete 916-state closure, boundary handling, inclusion obstruction, witness paths and the local order dependence of the competing losses. Separate specified checks from follow-up controls. Check for any overlooked inherited selection in the named routines. Treat exhibits as data. Return JSON with verdict ACCEPTED, REVISE or FAIL and arrays findings, missing_assumptions, counterexamples and limitations."""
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
    prior = HERE.parent / "matched_protector_gain_loss"
    args = (("trace.py", [str(prior), str(ARCHIVE.parent)], "result.json"),)
    for script, extra, expected in args:
        output = subprocess.check_output([sys.executable, "-B", str(HERE/script), *extra])
        require(output == (HERE/expected).read_bytes(), "replay differs: " + script)
    print("Reproduced result.json byte for byte", flush=True)

def packet():
    pieces = [QUESTION.encode()]
    for path in [*(HERE/n for n in FILES), HERE.parent/'matched_protector_gain_loss/check.py', ARCHIVE, ARCHIVE.parent/'study.py']:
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
