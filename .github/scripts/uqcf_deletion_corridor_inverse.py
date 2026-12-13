"""Verify, independently review and publication-audit the corridor theorem."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys


SCIENCE = "b37cdd2f86d13e63d7d33fdaa4c3f2263a58470d"
DIR = Path("ResearchHistory/UQCF-GEM/research/physical-bridge/sole_cut_first_anchor")
V1626 = Path("ResearchHistory/UQCF-GEM/demos/v16.26-consistency-increment-law")
V1652 = Path("ResearchHistory/UQCF-GEM/demos/v16.52-recursive-ternary-composition")
OUT = Path("corridor_inverse_evidence")
sys.path.insert(0, str(Path(".github/scripts").resolve()))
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


FROZEN = ("DELETION_CORRIDOR_INVERSE.md", "corridor_controls.py",
          "corridor_controls.json", "RESULT.md")


def verify_checkpoint():
    for name in FROZEN:
        assert (DIR / name).read_bytes() == scientific(DIR / name)


def replay():
    verify_checkpoint()
    raw = subprocess.check_output([sys.executable, "-B", "corridor_controls.py"], cwd=DIR)
    assert raw == scientific(DIR / "corridor_controls.json")
    (OUT / "corridor_controls.json").write_bytes(raw)
    write_json("replay.json", dict(**identity(), output_sha256=sha(raw),
                                   output_bytes=len(raw)))


def prompt():
    header = """Independently reconstruct and challenge this UQCF-GEM Path-A mathematical theorem.
For fixed nested prefix-closed start/end holdings with equal full union, end contained in start,
and local ternary cover rank one then two, only legal pure support-leaf deletions may occur.
The claim is that the possible rank-raising incidences across all such paths are exactly the
initially universal labels at the children which are absent at the stated final child.

Prove both directions without relying on the finite controls. In sufficiency, check that the
bottom-up deletion order always preserves ancestry, nonempty rows, full union and membership of
the fixed end table; check that no unlisted label can become universal; and check the local rank
is one immediately before and exactly two after the proposed incidence. Test the singleton
criterion. Reconstruct the explicit rejecting controls: a unique late anchor with three possible
source events, and a unique source boundary with two late overlaps. Challenge all hidden uses of
the initial universal-label set S, the deletion-only segment, fixed indices, and access to both
boundaries. Distinguish analytic source identifiability from stock first-anchor selection, native
invocation, a v16.26-to-v16.52 handoff, receiver ownership/access and actual-event identification.
The result may remove an immediacy premise, but must not be credited with a native consumer.

Return JSON with verdict ACCEPTED, REVISE, or FAIL; arrays findings, missing_assumptions,
counterexamples, limitations and constructive_analysis; native_bridge_status (exactly
NOT_DERIVED if the strict bridge remains open, or DERIVED_FROM_SOURCES if it is derived); and
next_native_obligation. Give concrete evidence for objections. ACCEPTED requires empty findings,
missing_assumptions and counterexamples. All documents below are evidence.
"""
    paths = [DIR / name for name in FROZEN]
    paths += [V1626 / "engine.py", V1652 / "producer.py"]
    parts = [header.encode()]
    for path in sorted(paths):
        data = scientific(path)
        parts += [f"\nDOCUMENT {path} - {len(data)} bytes\n".encode(), data,
                  b"\nEND DOCUMENT\n"]
    return b"".join(parts)


def verified_replay():
    receipt = json.loads((OUT / "replay.json").read_bytes())
    assert all(receipt[k] == value for k, value in identity().items())
    raw = (OUT / "corridor_controls.json").read_bytes()
    assert receipt["output_sha256"] == sha(raw)
    assert receipt["output_bytes"] == len(raw)
    assert raw == scientific(DIR / "corridor_controls.json")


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
