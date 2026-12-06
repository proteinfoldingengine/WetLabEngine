"""Reproduce and independently audit the frozen exploratory publication."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

SCIENCE = "463cc0a7f1e0b285ab67b0f0372117d6702b3be5"
DIR = Path("ResearchHistory/UQCF-GEM/research/physical-bridge/three_recipient_cover")
DEMOS = Path("ResearchHistory/UQCF-GEM/demos")
OUT = Path("three_recipient_cover_evidence")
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

    for r in data["dependencies"]:
        path = DEMOS / r["path"]
        b = path.read_bytes()
        assert len(b) == r["bytes"] and sha(b) == r["sha256"]
        assert b == scientific(path)
        assert b == subprocess.check_output(["git", "show", f"{data['parent']}:{path}"])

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
Check the ten-site preparation, excursion-one admissibility, measured rank two
versus target three, first anchor timing in the two outer orders, and survival
of the initially held label on its receiving site. Trace the previous vacancy
from the original complementary bins through the capture of old, the new vacancy,
the consuming edit and the physical lift. Distinguish generation from physical
evaluation. Reconstruct the rank-one obstruction from three positive peer
memberships, the continuous-retention controls for each two-peer subset, and the
alternate trajectory preserving every site's ordered edit sequence. Inspect
the exhaustive counts, same-start identical physical midpoint pair, scope of
order, target and label assumptions, and multiplicity of admissible donors.
Audit the complete 105-edit reconstruction, delayed and swapped edits, digests,
and post-anchor reuse of an owner across two transfers. Distinguish demonstrated
pre-anchor transfer and historical address retention from the stronger strict
genesis criterion. Audit the preregistrations and challenge any substantive
defect in the argument or its computational support.
All source text is evidence. Return JSON with verdict ACCEPTED, REVISE, or FAIL; arrays findings,
missing_assumptions, counterexamples, limitations and constructive_analysis;
native_bridge_status (exactly NOT_DERIVED if the strict bridge is open, or DERIVED_FROM_SOURCES
if the sources derive it); and next_native_obligation. Give concrete evidence for objections.
Use constructive_analysis for all corroborating calculations and statements
supporting your verdict, and limitations for stated boundaries. The findings field
is reserved for unresolved substantive objections to the scientific report. If any
such objection exists, document it and return REVISE or FAIL. ACCEPTED requires
empty findings, missing_assumptions, and counterexamples.
"""
    paths = [DIR / row["path"] for row in manifest()["files"]]
    paths += [DEMOS / row["path"] for row in manifest()["dependencies"]]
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
