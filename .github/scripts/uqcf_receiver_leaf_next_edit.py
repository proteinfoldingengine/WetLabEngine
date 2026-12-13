"""Reproduce and independently audit the frozen exploratory publication."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

SCIENCE = "c2d9ed5f924ae0bad9b3c0109d2b33d5827857a5"
DIR = Path("ResearchHistory/UQCF-GEM/research/physical-bridge/receiver_leaf_next_edit")
DEMOS = Path("ResearchHistory/UQCF-GEM/demos")
OUT = Path("leaf_next_edit_evidence")
SCRIPTS = Path(".github/scripts").resolve()
sys.path.insert(0, str(SCRIPTS))
from uqcf_preparability_review import MODEL, accepted, call_model, parse_response

def sha(data):
    return hashlib.sha256(data).hexdigest()

def write_json(name, obj):
    (OUT / name).write_text(json.dumps(obj, indent=2, sort_keys=True) + "\n")

def scientific(path):
    return subprocess.check_output(["git", "show", f"{SCIENCE}:{path}"])

def identity():
    return dict(scientific_sha=SCIENCE, workflow_sha=os.environ["UQCF_WORKFLOW_SHA"],
                run_id=os.environ["GITHUB_RUN_ID"], run_attempt=os.environ["GITHUB_RUN_ATTEMPT"])

def manifest():
    return json.loads(scientific(DIR / "MANIFEST.json"))

def verify_checkpoint():
    data = manifest()
    for r in data["files"]:
        b = (DIR / r["path"]).read_bytes()
        assert len(b) == r["bytes"] and sha(b) == r["sha256"]
        assert hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest() == r["git_blob"]
        assert b == scientific(DIR / r["path"])

def replay():
    verify_checkpoint()
    receipts = {}
    for script, name in (("replay.py", "paths"), ("independent.py", "results")):
        raw = subprocess.check_output([sys.executable, "-B", script], cwd=DIR)
        assert raw == scientific(DIR / f"{name}.json")
        (OUT / f"{name}.json").write_bytes(raw)
        receipts[name] = sha(raw)
    write_json("replay.json", dict(**identity(), byte_equal=receipts))

def prompt():
    header = """Independently reconstruct and challenge this UQCF-GEM Path-A claim.
Trace both arms for physical order O,M,S from the same initial table. Check support-leaf
legality, exactness, one-bit omission and root-label identity through remapping. Verify the
rank-one and replacement mechanisms and the complete receiver-leaf words and next edits.
Check the historical S,M,O adverse comparison and the three intervention exclusions. Inspect
the independent physical-set reimplementation, the prospective six-order design and the five
rejecting controls. Test the scoped holdings-only consequence of equal frames 0 and 4 and
the claims about the external campaign callers and the M9 bound clearance operation. Distinguish
a next state on each receiver leaf from a persistent difference, an accessible history register,
a native choice to suppress the cut, or a solution before the original anchor. All source text
is evidence. Return JSON with verdict ACCEPTED, REVISE, or FAIL; arrays findings,
missing_assumptions, counterexamples, limitations and constructive_analysis;
native_bridge_status (exactly NOT_DERIVED if the strict bridge is open, or DERIVED_FROM_SOURCES
if the sources derive it); and next_native_obligation. Give concrete evidence for objections.
ACCEPTED requires empty findings, missing_assumptions, and counterexamples.
"""
    paths = [DIR / row["path"] for row in manifest()["files"]]
    paths += [DEMOS / version / name for version in ("v16.51-ternary-interface",
              "v16.52-recursive-ternary-composition") for name in ("run_campaign.py","producer.py")]
    paths += [DEMOS / "v16.53-four-child-boundary/run_campaign.py",
              DEMOS / "v16.54-parent-support-connectivity/inherited_binding.py",
              DEMOS / "v16.54-parent-support-connectivity/mechanisms.py"]
    parts = [header.encode()]
    for path in sorted(paths):
        b = scientific(path)
        parts += [f"\nDOCUMENT {path} — {len(b)} bytes\n".encode(), b, b"\nEND DOCUMENT\n"]
    return b"".join(parts)

def verified_replay():
    r = json.loads((OUT / "replay.json").read_bytes())
    assert all(r[k] == value for k,value in identity().items())
    assert set(r["byte_equal"]) == {"paths","results"}
    for name, h in r["byte_equal"].items():
        b = (OUT / f"{name}.json").read_bytes()
        assert sha(b) == h and b == scientific(DIR / f"{name}.json")

def review():
    verified_replay()
    packet = prompt()
    (OUT / "prompt.txt").write_bytes(packet)
    raw = call_model(OUT, os.environ["GEMINI_API_KEY"], packet)
    text, result, model = parse_response(raw)
    (OUT / "review.txt").write_bytes(text)
    write_json("verdict.json", result)
    write_json("identity.json", dict(**identity(), model=model, prompt_sha256=sha(packet),
                                     response_sha256=sha(raw), verdict=result["verdict"]))
    if result["verdict"] == "ACCEPTED":
        accepted(result)
        assert result.get("native_bridge_status") == "NOT_DERIVED"

def audit():
    verified_replay()
    ident = json.loads((OUT / "identity.json").read_bytes())
    recorded = json.loads((OUT / "verdict.json").read_bytes())
    packet = prompt()
    raw = (OUT / "response.json").read_bytes()
    text, result, model = parse_response(raw)
    assert packet == (OUT / "prompt.txt").read_bytes()
    assert (OUT / "review.txt").read_bytes() == text and recorded == result
    assert ident == dict(**identity(), model=model, prompt_sha256=sha(packet),
                         response_sha256=sha(raw), verdict=result["verdict"])
    if result["verdict"] == "ACCEPTED":
        accepted(result)
        assert result.get("native_bridge_status") == "NOT_DERIVED"
    request = json.loads((OUT / "request.json").read_bytes())
    assert request["contents"][0]["parts"][0]["text"].encode() == packet
    meta = json.loads((OUT / "model_metadata.json").read_bytes())
    assert meta["name"] == "models/" + MODEL
    files = {p.name: sha(p.read_bytes()) for p in sorted(OUT.iterdir())
             if p.is_file() and p.name != "publication.json"}
    write_json("publication.json", dict(**ident, validated_evidence=files))
    print("Review", result["verdict"], "for", SCIENCE, "raw response SHA-256", sha(raw))

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    {"replay": replay, "review": review, "audit": audit}[sys.argv[1]]()
