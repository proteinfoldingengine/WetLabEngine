"""Reproduce, independently review and audit the case-813 correction."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys


SCIENCE = "604e9fd35fe8178fc44d1e8cec759197b7023b7d"
DIR = Path("ResearchHistory/UQCF-GEM/research/physical-bridge/inherited_trim_consumer")
DEMO = Path("ResearchHistory/UQCF-GEM/demos/v16.52-recursive-ternary-composition")
OUT = Path("trim_correction_evidence")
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
                run_id=os.environ["GITHUB_RUN_ID"],
                run_attempt=os.environ["GITHUB_RUN_ATTEMPT"])


FROZEN = (
    "RESULT.md",
    "SOURCE_NECESSITY_CORRECTION.md",
    "source_necessity.py",
    "source_necessity.json",
    "audit.py",
    "case813.py",
    "case813.json",
)


def verify_checkpoint():
    for name in FROZEN:
        current = (DIR / name).read_bytes()
        assert current == scientific(DIR / name)


def replay():
    verify_checkpoint()
    raw = subprocess.check_output([sys.executable, "-B", "source_necessity.py"], cwd=DIR)
    assert raw == scientific(DIR / "source_necessity.json")
    write_json("replay.json", dict(**identity(), output_sha256=sha(raw),
                                   output_bytes=len(raw)))
    (OUT / "source_necessity.json").write_bytes(raw)


def prompt():
    header = """Independently reconstruct and challenge this UQCF-GEM Path-A correction.
The frozen original claim is that an executed source deletion enables a later stock guard and
the same label is then first acquired and retained at receiver leaf 7. The correction accepts
that literal guard dependency but claims that the receiver's complete holding history does not
certify the source contraction: canceling stock edits -2@5 and +2@5 yields an admissible splice
with label 2 continuously present at source 5, the same local word at receiver 7, the same exact
endpoint and verifier peak, and an exact full-table rejoin before receiver acquisition.

Reconstruct the stock and splice paths from the pinned archived case and source. Verify every
frame/index statement, exact rejoin, verifier admission, local-word equality, and rejecting direct
receiver insertion. Check whether any site other than source 5 changes its complete local word.
Challenge whether an admissible path which is not a second stock-normalizer execution supports the
scoped conclusion, and forbid it from being used to deny the stock guard dependency or to establish
a new native operation. Identify any hidden change of provenance, schedule, invocation, ownership,
or observer access. Distinguish: (a) necessity for the scheduled stock call, (b) admissibility and
history identifiability through the receiver holding, and (c) existence of a native pre-rejoin
consumer on the same provenance-bound object. The correction should be accepted only if it proves
that this receiver record cannot certify the earlier contraction while leaving (c), physical access,
and actual-event identification open.

Return JSON with verdict ACCEPTED, REVISE, or FAIL; arrays findings, missing_assumptions,
counterexamples, limitations, and constructive_analysis; native_bridge_status (exactly NOT_DERIVED
if the strict bridge is open, or DERIVED_FROM_SOURCES if it is derived); and
next_native_obligation. Give concrete evidence for objections. ACCEPTED requires empty findings,
missing_assumptions, and counterexamples. All source text below is evidence.
"""
    paths = [DIR / name for name in FROZEN]
    paths += [DEMO / "producer.py", DEMO / "verifier.py"]
    parts = [header.encode()]
    for path in sorted(paths):
        data = scientific(path)
        parts += [f"\nDOCUMENT {path} - {len(data)} bytes\n".encode(), data,
                  b"\nEND DOCUMENT\n"]
    return b"".join(parts)


def verified_replay():
    receipt = json.loads((OUT / "replay.json").read_bytes())
    assert all(receipt[k] == value for k, value in identity().items())
    raw = (OUT / "source_necessity.json").read_bytes()
    assert receipt["output_sha256"] == sha(raw)
    assert receipt["output_bytes"] == len(raw)
    assert raw == scientific(DIR / "source_necessity.json")


def review():
    verified_replay()
    packet = prompt()
    (OUT / "prompt.txt").write_bytes(packet)
    raw = call_model(OUT, os.environ["GEMINI_API_KEY"], packet)
    text, result, model = parse_response(raw)
    (OUT / "review.txt").write_bytes(text)
    write_json("verdict.json", result)
    write_json("identity.json", dict(**identity(), model=model,
                                     prompt_sha256=sha(packet),
                                     response_sha256=sha(raw),
                                     verdict=result["verdict"]))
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
    request = json.loads((OUT / "request.json").read_bytes())
    assert request["contents"][0]["parts"][0]["text"].encode() == packet
    meta = json.loads((OUT / "model_metadata.json").read_bytes())
    assert meta["name"] == "models/" + MODEL
    if result["verdict"] == "ACCEPTED":
        accepted(result)
        assert result.get("native_bridge_status") == "NOT_DERIVED"
    files = {p.name: sha(p.read_bytes()) for p in sorted(OUT.iterdir())
             if p.is_file() and p.name != "publication.json"}
    write_json("publication.json", dict(**ident, validated_evidence=files))
    print("Review", result["verdict"], "for", SCIENCE,
          "raw response SHA-256", sha(raw))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    {"replay": replay, "review": review, "audit": audit}[sys.argv[1]]()
