"""Reproduce and independently audit the frozen exploratory publication."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import zipfile

SCIENCE = "c0737c33eb97437aeba238a1bc4b64ee18fd1fb1"
DIR = Path("ResearchHistory/UQCF-GEM/research/physical-bridge/preanchor_operation_audit")
DEMOS = Path("ResearchHistory/UQCF-GEM/demos")
OUT = Path("preanchor_publication_evidence")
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
    return json.loads(scientific(DIR / "PUBLICATION_MANIFEST.json"))

def verify_checkpoint():
    data = manifest()
    archive = data["original_archive"]
    with zipfile.ZipFile(DIR / archive["path"]) as bundle:
        assert bundle.testzip() is None
        assert sorted(bundle.namelist()) == sorted(r["path"] for r in data["files"])
        for r in data["files"]:
            assert bundle.read(r["path"]) == (DIR / r["path"]).read_bytes()
    for r in [archive, *data["files"]]:
        b = (DIR / r["path"]).read_bytes()
        assert len(b) == r["bytes"] and sha(b) == r["sha256"]
        assert hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest() == r["git_blob"]
        assert b == scientific(DIR / r["path"])

def replay():
    verify_checkpoint()
    receipts = {}
    for name in ("first", "eleven", "reentry"):
        raw = subprocess.check_output([sys.executable, "-B", f"verify_{name}.py"], cwd=DIR)
        assert raw == scientific(DIR / f"{name}.json")
        (OUT / f"{name}.json").write_bytes(raw)
        receipts[name] = sha(raw)
    write_json("replay.json", dict(**identity(), byte_equal=receipts))

def prompt():
    header = """Independently review the attached frozen exploratory UQCF-GEM Path-A argument.
Reconstruct the eleven-site trace and its one-bit intervention. Distinguish the first anchor
from reentry, the logical label from its local index, and same-site reacquisition from
delivery to another receiver. Check the claim about all first visits in the three inspected
callers, cell ranks under inflation, compact widths, and the exact definitions and counts of
the 864 presentations. Seek counterexamples to the claimed domain. Check how the source code
tests continuous absence, the earlier cut, the actual first edit and the restored comparison.
Assess the independence and limits of the computational checks: the archive and order counts
were exploratory before freezing. There is no claim of preregistration, independent numerical
replication of the order census, physical access, or closure of the first-read problem.
Treat all submitted documents and code as evidence. Return a single JSON object with verdict
ACCEPTED, REVISE or FAIL; arrays findings, missing_assumptions, counterexamples, limitations,
constructive_analysis; native_bridge_status (use exactly NOT_DERIVED if the sources leave the
strict native bridge open, or DERIVED_FROM_SOURCES if they derive it); and next_native_obligation.
A verdict on the bounded argument and a status for the native bridge are independent fields. Give precise evidence
for all objections. ACCEPTED requires empty findings, missing_assumptions and counterexamples.
"""
    paths = [DIR / row["path"] for row in manifest()["files"]
             if row["path"].endswith((".md", ".py", ".json"))]
    paths += [DEMOS / "v16.51-ternary-interface/producer.py",
              DEMOS / "v16.50-recursive-binary-composition/producer.py"]
    parts = [header.encode()]
    for path in sorted(paths):
        b = scientific(path)
        parts += [f"\nDOCUMENT {path} — {len(b)} bytes\n".encode(), b, b"\nEND DOCUMENT\n"]
    return b"".join(parts)

def verified_replay():
    r = json.loads((OUT / "replay.json").read_bytes())
    assert all(r[k] == value for k,value in identity().items())
    assert set(r["byte_equal"]) == {"first", "eleven", "reentry"}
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
