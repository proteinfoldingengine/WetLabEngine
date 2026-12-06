"""Reproduce and independently audit the frozen exploratory publication."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

SCIENCE = "543899bc10981014b474c0b52e8191d47ed87590"
DIR = Path("ResearchHistory/UQCF-GEM/research/physical-bridge/three_recipient_cover")
DEMOS = Path("ResearchHistory/UQCF-GEM/demos")
OUT = Path("star_quiet_archive_evidence")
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

DOCUMENTS = ("STAR_QUIET_ARCHIVE.md", "star_quiet_archive.py", "star_quiet_archive.json", "STAR_LIVE_READ.md", "STAR_ENTRY_SOURCES.json")

def sources():
    return json.loads(scientific(DIR / "STAR_ENTRY_SOURCES.json"))

def replay():
    for name in DOCUMENTS:
        assert (DIR / name).read_bytes() == scientific(DIR / name)
    for rec in sources():
        path = DEMOS / rec["path"]
        data = path.read_bytes()
        assert data == scientific(path) and len(data) == rec["bytes"] and sha(data) == rec["sha256"]
        assert hashlib.sha1(b"blob " + str(len(data)).encode() + bytes([0]) + data).hexdigest() == rec["git_blob"]
    raw = subprocess.check_output([sys.executable, "-B", "star_quiet_archive.py"], cwd=DIR)
    assert raw == scientific(DIR / "star_quiet_archive.json")
    (OUT / "star_quiet_archive.json").write_bytes(raw)
    write_json("replay.json", dict(**identity(), byte_equal={"star_quiet_archive":sha(raw)}))

def prompt():
    header = """Independently evaluate STAR_QUIET_ARCHIVE.md, with its reproducer, frozen per-domain
counts and original worker and graph producer. The prior live-read paper supplies context.
Check the mathematical reasoning for suffix equality from any opening trim frame of the
star worker at fixed presentation, the packed case, and whether an original control variable
could survive the cut and change future outputs in the matched comparison. Inspect the
arithmetic for all eleven domains and the two stored active and quiet path pairs. State
whether the source-indexed full path and a receiver's later local observations distinguish
the same histories. Explain any counterexample or missing premise. Return JSON with
verdict ACCEPTED, REVISE or FAIL; arrays findings, missing_assumptions, counterexamples,
limitations and constructive_analysis; quiet_suffix_status SUPPORTED, REFUTED or UNRESOLVED;
and next_native_obligation. A separate native_bridge_status field is DERIVED_FROM_SOURCES
only if the full Genesis Pin claim is proved: the information itself selects the launch of
a cut before the original ternary anchor and carries a same-object record into a native
consumer without supplied priority, schedule, restart, added reader or label map. Otherwise
return NOT_DERIVED in that field. Assess both propositions independently. An accepted report
requires empty findings, missing_assumptions and counterexamples; use limitations for
boundaries the report already states. If you identify a substantive error, describe it
and return REVISE or FAIL.
"""
    paths = [DIR / n for n in DOCUMENTS]
    paths += [DEMOS / r["path"] for r in sources() if r["path"].endswith(".py")]
    parts = [header.encode()]
    for path in sorted(paths):
        b = scientific(path)
        parts += [f"\nDOCUMENT {path} — {len(b)} bytes\n".encode(), b, b"\nEND DOCUMENT\n"]
    return b"".join(parts)

def verified_replay():
    r = json.loads((OUT / "replay.json").read_bytes())
    assert all(r[k] == value for k,value in identity().items())
    assert set(r["byte_equal"]) == {"star_quiet_archive"}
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
        assert result.get("quiet_suffix_status") == "SUPPORTED"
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
        assert result.get("quiet_suffix_status") == "SUPPORTED"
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
