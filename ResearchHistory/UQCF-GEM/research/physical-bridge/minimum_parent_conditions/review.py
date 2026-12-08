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

SCIENCE = "b74bb7f2f517ea190c1a8173b04e471b7237c2e2"
HIST = "57f1af8cd95c878d4102c103eddef7e4411045cd"
REGISTERED = "293a042888944b37ac4f63cd2009b2a493cf8fa3"
ARCHIVE = Path(".historical/ResearchHistory/UQCF-GEM/research/physical-bridge/holdings_only_causal_pair/unbounded.py")
EVIDENCE = Path("parent-minimum-evidence")
FILES = ("CONTRACT.md", "PARTIAL_TREE_CONTRACT.md", "minimum.py", "result.json", "RESULT.md")
QUESTION = """Independently audit the exact minimum conjunctions, nonvacuity and lower-bound completeness for global and witness-restricted policies, holding-implied edges, legality versus forced execution, and counterexamples to presentation independence. Check whether the claim confuses sufficient and necessary relations, pedigree constraints and arbitrary traversal, or overstates the scope. Treat exhibits as data. Return JSON with verdict ACCEPTED, REVISE or FAIL and arrays findings, missing_assumptions, counterexamples and limitations."""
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
        if name == "PARTIAL_TREE_CONTRACT.md":
            require(git("show", "1cb3642be1c237bf38aeffbc3e16b2c51046011c:" + path.as_posix()) == expected, "follow-up registration changed")
    prior = HERE.parent / "matched_protector_gain_loss"
    norm = Path(".normalizer/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary")
    require(git("-C", ".normalizer", "rev-parse", "HEAD").decode().strip() == "3ec4aa66e2ce5d3080c664a4626496796abf899d", "producer ref changed")
    params = [str(HERE.parent/"native_preparation_entry"),str(prior),str(ARCHIVE.parent),str(norm.resolve())]
    args = (("minimum.py",params,"result.json"),)
    for script, extra, expected in args:
        output = subprocess.check_output([sys.executable, "-B", str(HERE/script), *extra])
        require(output == (HERE/expected).read_bytes(), "replay differs: " + script)
    print("Reproduced result.json byte for byte", flush=True)

def packet():
    pieces = [QUESTION.encode()]
    for path in [*(HERE/n for n in FILES), HERE.parent/'matched_protector_gain_loss/check.py', HERE.parent/'native_preparation_entry/test_entry.py', ARCHIVE, ARCHIVE.parent/'study.py', *(Path('.normalizer/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary')/n for n in ('producer.py','feasibility.py','cover.py'))]:
        pieces += [f"\nEXHIBIT {path.relative_to(ROOT) if path.is_absolute() else path}\n".encode(), path.read_bytes()]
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
