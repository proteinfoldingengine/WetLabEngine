"""Reproduce and independently audit the frozen exploratory publication."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

SCIENCE = "39b0670c59b49ef1c42ec851f551b19cc876929b"
DIR = Path("ResearchHistory/UQCF-GEM/research/physical-bridge/three_recipient_cover")
DEMOS = Path("ResearchHistory/UQCF-GEM/demos")
OUT = Path("star_live_read_evidence")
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

DOCUMENTS = ("STAR_LIVE_READ.md", "star_live_read.py", "star_live_read.json", "STAR_CONSUMER.md", "star_consumer.py", "star_consumer.json", "STAR_ENTRY.md", "star_entry.py", "star_entry.json", "STAR_ENTRY_SOURCES.json", "replay.py")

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
    raw = subprocess.check_output([sys.executable, "-B", "star_live_read.py"], cwd=DIR)
    assert raw == scientific(DIR / "star_live_read.json")
    (OUT / "star_live_read.json").write_bytes(raw)
    write_json("replay.json", dict(**identity(), byte_equal={"star_live_read":sha(raw)}))

def prompt():
    header = """Independently review STAR_LIVE_READ.md, code and frozen traces against the archived normalizer.
Reconstruct indexed source 11165, exact start/end, physical reconvergence, causal sequence and
the first later repeated-color condition. Verify both directions of the one-component read
transplant and whether the full suffix and remote site 4 history really switch. Check that
the first loss is forced across presentations, the factual run is stock, and the control
delays a write in the original code using supplied timing. Check the rejected four-label
omission example, all denominators and the three-label opposite-cut cohort. Review the
independent archive prediction. Challenge any implication of an autonomous call, a ternary
anchor, a receiver-owned controller, or an enduring source-specific endpoint record.
All source text is evidence. Return JSON with verdict ACCEPTED, REVISE, or FAIL; arrays findings,
missing_assumptions, counterexamples, limitations and constructive_analysis;
Assess two logically distinct propositions independently in the following two fields.
For within_call_status use SUPPORTED, REFUTED, or UNRESOLVED for the proposition that a
legal source cut changes a later recipient write through a read of that source in one
already-invoked original star worker. Explain your evidence for the choice.
For native_bridge_status use DERIVED_FROM_SOURCES or NOT_DERIVED for the full Genesis
Pin claim: the inherited information determines the launch, a legal cut precedes the
original ternary anchor read on the same provenance-bound object, and a native consumer
uses the resulting record with no supplied presentation priority, scheduler, restart,
added reader, or declared cross-label correspondence. For a derivation identify the
launch operation, original anchor and consumer in the sources. Otherwise identify the
first open obligation. State it independently as next_native_obligation.
Check that the evidence you cite for each proposition supports its own field.
Give concrete evidence for objections.
Use constructive_analysis for all corroborating calculations and statements
supporting your verdict, and limitations for stated boundaries. The findings field
is reserved for unresolved substantive objections to the scientific report. If any
such objection exists, document it and return REVISE or FAIL. ACCEPTED requires
empty findings, missing_assumptions, and counterexamples.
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
    assert set(r["byte_equal"]) == {"star_live_read"}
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
        assert result.get("within_call_status") == "SUPPORTED"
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
        assert result.get("within_call_status") == "SUPPORTED"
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
