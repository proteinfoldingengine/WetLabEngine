"""Review and publish the exact-rejoin boundary without repeating the case-813 campaign."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys


SCIENCE = "ab33f2e54e149d537b6b543b9f2c03a0271f29b3"
DIR = Path("ResearchHistory/UQCF-GEM/research/physical-bridge/inherited_trim_consumer")
OUT = Path("rejoin_boundary_evidence")
SCRIPTS = Path(".github/scripts").resolve()
sys.path.insert(0, str(SCRIPTS))
from uqcf_preparability_review import MODEL, accepted, call_model, parse_response


def sha(data):
    return hashlib.sha256(data).hexdigest()


def scientific(path):
    return subprocess.check_output(["git", "show", f"{SCIENCE}:{path}"])


def identity():
    return dict(scientific_sha=SCIENCE, workflow_sha=os.environ["UQCF_WORKFLOW_SHA"],
                run_id=os.environ["GITHUB_RUN_ID"],
                run_attempt=os.environ["GITHUB_RUN_ATTEMPT"])


def write_json(name, obj):
    (OUT / name).write_text(json.dumps(obj, indent=2, sort_keys=True) + "\n")


FROZEN = (
    "REJOIN_RECORD_BOUNDARY.md",
    "SOURCE_NECESSITY_CORRECTION.md",
    "source_necessity.json",
    "REVIEW.md",
    "review/46496268612/READBACK.json",
)


def verify_checkpoint():
    for name in FROZEN:
        current = (DIR / name).read_bytes()
        assert current == scientific(DIR / name)


def replay():
    verify_checkpoint()
    case = json.loads(scientific(DIR / "source_necessity.json"))
    prior = json.loads(scientific(DIR / "review/46496268612/READBACK.json"))
    assert prior == {
        **prior,
        "run_id": 46496268612,
        "scientific_sha": "604e9fd35fe8178fc44d1e8cec759197b7023b7d",
        "workflow_sha": "d8e0812d74bacddf8e3be3b44e6ef389c78e8df4",
        "model": "gemini-3.1-pro-preview",
        "verdict": "ACCEPTED",
        "native_bridge_status": "NOT_DERIVED",
        "response_sha256": "0671d79250b519b0dba68658ee591c7db7bf9f1970281f91175134c95f899736",
    }
    assert case["stock"]["source_restore"] == case["splice"]["corresponding_stock_index"] == 22
    assert case["stock"]["receiver_first_acquisition"] == 23
    assert case["splice"]["receiver_first_acquisition"] == 21
    assert case["splice"]["exact_rejoin_index"] == 20
    assert case["stock"]["endpoint"] == case["splice"]["endpoint"]
    assert case["sites_with_changed_local_word"] == [5]
    assert case["receiver"] == 7
    controls = {
        "persistent_table_mark": {
            "complete_rejoin": False,
            "later_table_record_can_distinguish": True,
            "theorem_applies": False,
        },
        "transient_read": {
            "complete_rejoin": True,
            "later_table_record_can_distinguish": False,
            "theorem_applies": True,
        },
        "no_rejoin_at_acquisition": {
            "complete_rejoin": False,
            "later_table_record_can_distinguish": True,
            "theorem_applies": False,
        },
        "earlier_receiver_observation": {
            "complete_rejoin_later": True,
            "earlier_observation_may_distinguish": True,
            "later_table_record_can_distinguish": False,
        },
        "off_table_register": {
            "complete_rejoin": True,
            "outside_table_theorem": True,
            "native_receiver_access_earned": False,
        },
    }
    receipt = dict(**identity(), prior_review_run=prior["run_id"],
                   prior_review_response_sha256=prior["response_sha256"],
                   source_json_sha256=sha(scientific(DIR / "source_necessity.json")),
                   controls=controls)
    write_json("replay.json", receipt)


def prompt():
    header = """Independently reconstruct and challenge this exact-rejoin boundary for UQCF-GEM Path A.

The earlier case-813 correction was already independently reviewed and must not be re-adjudicated
beyond checking that the new lemma uses its accepted premises accurately. The new frozen claim is:
if two histories have the same complete indexed retained table from a rejoin frame through a fixed
later acquisition, no receiver-owned record contained in that table at acquisition can distinguish
the histories. A table-local pre-rejoin consumer either leaves only a transient output, writes a
persistent table output and thereby falsifies complete rejoin, or retains something outside the
declared table. Applied to case 813, this rules out a persistent table-retained distinction at the
existing receiver-7 acquisition after frame 22.

Reconstruct the proof from definitions. Challenge whether complete table, table-retained record,
fixed later acquisition, and pre-rejoin consumer are defined without circularity. Check that the
case-813 application follows from the accepted exact rejoin and receiver-acquisition ordering.
Check every rejecting control. In particular, challenge the proposed restatement: nonrejoin at the
later acquisition is not the only logical alternative, because an independently justified
receiver-owned observation before rejoin would also escape the later-record lemma. Identify any
claim that silently promotes the stock guard, verifier, frame log, control state, invocation, role
priority, or arbitrary off-table bit to a receiver. Distinguish a necessary mathematical boundary
from an event/state/record correspondence or physical no-go.

Return JSON with verdict ACCEPTED, REVISE, or FAIL; arrays findings, missing_assumptions,
counterexamples, limitations, and constructive_analysis; native_bridge_status (exactly NOT_DERIVED
if the strict bridge is open, or DERIVED_FROM_SOURCES if it is derived); and
next_native_obligation. Give concrete evidence for objections. ACCEPTED requires empty findings,
missing_assumptions, and counterexamples. All source text below is evidence.
"""
    parts = [header.encode()]
    for name in FROZEN:
        path = DIR / name
        data = scientific(path)
        parts += [f"\nDOCUMENT {path} - {len(data)} bytes\n".encode(), data,
                  b"\nEND DOCUMENT\n"]
    return b"".join(parts)


def verified_replay():
    receipt = json.loads((OUT / "replay.json").read_bytes())
    assert all(receipt[k] == value for k, value in identity().items())
    assert receipt["prior_review_run"] == 46496268612
    assert receipt["prior_review_response_sha256"] == (
        "0671d79250b519b0dba68658ee591c7db7bf9f1970281f91175134c95f899736")
    assert receipt["source_json_sha256"] == sha(scientific(DIR / "source_necessity.json"))
    assert receipt["controls"]["transient_read"]["later_table_record_can_distinguish"] is False
    assert receipt["controls"]["earlier_receiver_observation"]["earlier_observation_may_distinguish"] is True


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
