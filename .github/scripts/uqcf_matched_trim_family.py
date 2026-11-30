"""Execute, review and publish the frozen matched-trim cancellation family."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys


SCIENCE = "e708a113ded4e853b860564010c0484171ff693a"
DIR = Path("ResearchHistory/UQCF-GEM/research/physical-bridge/inherited_trim_consumer")
DEMO = Path("ResearchHistory/UQCF-GEM/demos/v16.52-recursive-ternary-composition")
OUT = Path("matched_trim_evidence")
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
    "MATCHED_TRIM_FAMILY_FREEZE.md",
    "MATCHED_TRIM_CHECKER_DEVELOPMENT.md",
    "MATCHED_TRIM_FAMILY_THEOREM.md",
    "matched_trim_producer.py",
    "matched_trim_checker.py",
)


def verify_checkpoint():
    for name in FROZEN:
        current = (DIR / name).read_bytes()
        assert current == scientific(DIR / name)


def replay():
    verify_checkpoint()
    producer = subprocess.check_output(
        [sys.executable, "-B", str(DIR / "matched_trim_producer.py")])
    (OUT / "producer.json").write_bytes(producer)
    checker = subprocess.check_output(
        [sys.executable, "-B", str(DIR / "matched_trim_checker.py"),
         str(OUT / "producer.json")])
    (OUT / "checker.json").write_bytes(checker)
    produced, checked = json.loads(producer), json.loads(checker)
    assert produced["counts"] == {
        "cases": 7236, "matches": 96, "fresh_matches": 7,
        "fresh_tip_sites": 13,
    }
    assert checked["status"] == "ACCEPTED"
    assert checked["counts"] == produced["counts"]
    assert set(checked["controls"]) == {
        "missing_record", "duplicate_record", "substituted_case", "wrong_peak",
        "wrong_fresh_tip", "wrong_archive_digest", "changed_non_source_word",
        "invalid_primitive_sequence",
    }
    assert set(checked["controls"].values()) == {"REJECTED"}
    subprocess.run(
        [sys.executable, "-B", str(DEMO / "run.py"), "phase",
         str(OUT / "inherited_stack")], check=True)
    metrics = json.loads((OUT / "inherited_stack/METRICS.json").read_bytes())
    verified = json.loads(
        (OUT / "inherited_stack/scientific/VERIFY.json").read_bytes())
    assert metrics["inherited_tests"] == 1071
    assert metrics["new_controls"] == 79 and metrics["all_commands_passed"]
    assert verified["status"] == "VERIFIED" and verified["cases"] == 7236
    write_json("replay.json", dict(
        **identity(),
        producer_sha256=sha(producer), producer_bytes=len(producer),
        checker_sha256=sha(checker), checker_bytes=len(checker),
        records_sha256=checked["records_sha256"], counts=produced["counts"],
        controls=checked["controls"], inherited_tests=metrics["inherited_tests"],
        inherited_new_controls=metrics["new_controls"],
        inherited_campaign_status=verified["status"],
    ))


def prompt():
    header = """Independently reconstruct and challenge this bounded UQCF-GEM Path-A campaign.

The disclosed exploratory observation was 96 stock top-level matched trim/replace_role incidences
in the exact archived 7,236-case v16.52 corpus, including seven first-ever continuously retained
descendant acquisitions. The prospectively frozen proposed theorem says that each has a constructive
cancellation splice: omit the matched source-root deletion and the helper's first re-addition of the
same bit, keep the bit present through the corridor, preserve every other stored edit, and obtain an
admitted path with the same endpoint, peak tuple, and every non-source site's complete local word.
If correct, descendant holding histories in this exact family do not certify that the matched source
deletion occurred.

Reconstruct the complete argument rather than accepting the counts. Check the frozen domain, archive
digest, case order, dynamic producer call observation, independent checker's raw-transition recovery
of outer replace_role calls and source trims, splice indices, primitive moves, endpoint, peak, local
words, fresh-tip definition, exact full-record equality and all rejecting controls. Challenge whether
the checker improperly imports producer decisions; it may use only the independent inherited verifier
as the frozen admission oracle. Inspect the preserved failed checker drafts: zero records from absent
trace metadata and 8,355 false records from confusing donor cleanup with source trims. Decide whether
the corrected direct-child/reverse-half classification actually resolves both failures.

Challenge exploration bias: the 96/7 values and case identities were disclosed before the freeze and
are expected outcomes, not newly preregistered discoveries. Check whether the complete fixed archive
was evaluated once on GitHub and whether the inherited 1,071-test/79-control v16.52 stack passed.

Keep the claim narrow. The splice need not be a second stock-normalizer execution, so it cannot refute
the literal stock guard's dependence on the vacancy. It does not cover every contraction, simultaneous
cancellations, non-table state, earlier receiver-owned observations, nonrejoining target records or an
earned external receiver carrier. Do not promote software paths, verifier admission, local holding
words, frames or logs to a physical receiver. Actual-event identification, ownership/access and the
event/state/record correspondence remain open.

Return JSON with verdict ACCEPTED, REVISE, or FAIL; arrays findings, missing_assumptions,
counterexamples, limitations, and constructive_analysis; native_bridge_status (exactly NOT_DERIVED
if the strict bridge is open, or DERIVED_FROM_SOURCES if it is derived); and
next_native_obligation. Give concrete evidence for objections. ACCEPTED requires empty findings,
missing_assumptions, and counterexamples. All source text and execution outputs below are evidence.
"""
    paths = [DIR / name for name in FROZEN]
    paths += [DIR / "audit.py", DIR / "SOURCE_NECESSITY_CORRECTION.md",
              DIR / "REJOIN_RECORD_BOUNDARY.md", DEMO / "producer.py",
              DEMO / "verifier.py", DEMO / "INTERFACE_LEMMA.md"]
    parts = [header.encode()]
    for path in sorted(paths):
        data = scientific(path)
        parts += [f"\nDOCUMENT {path} - {len(data)} bytes\n".encode(), data,
                  b"\nEND DOCUMENT\n"]
    evidence = (
        OUT / "producer.json", OUT / "checker.json", OUT / "replay.json",
        OUT / "inherited_stack/METRICS.json",
        OUT / "inherited_stack/scientific/VERIFY.json",
    )
    for path in evidence:
        data = path.read_bytes()
        parts += [f"\nEXECUTION {path} - {len(data)} bytes\n".encode(), data,
                  b"\nEND EXECUTION\n"]
    return b"".join(parts)


def verified_replay():
    receipt = json.loads((OUT / "replay.json").read_bytes())
    assert all(receipt[k] == value for k, value in identity().items())
    producer = (OUT / "producer.json").read_bytes()
    checker = (OUT / "checker.json").read_bytes()
    assert receipt["producer_sha256"] == sha(producer)
    assert receipt["producer_bytes"] == len(producer)
    assert receipt["checker_sha256"] == sha(checker)
    assert receipt["checker_bytes"] == len(checker)
    assert receipt["counts"] == json.loads(producer)["counts"]
    assert receipt["controls"] == json.loads(checker)["controls"]
    assert receipt["inherited_tests"] == 1071
    assert receipt["inherited_new_controls"] == 79
    assert receipt["inherited_campaign_status"] == "VERIFIED"


def review():
    verify_checkpoint()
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
    verify_checkpoint()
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
    metadata = json.loads((OUT / "model_metadata.json").read_bytes())
    assert metadata["name"] == "models/" + MODEL
    if result["verdict"] == "ACCEPTED":
        accepted(result)
        assert result.get("native_bridge_status") == "NOT_DERIVED"
    files = {str(path.relative_to(OUT)): sha(path.read_bytes())
             for path in sorted(OUT.rglob("*"))
             if path.is_file() and path.name != "publication.json"}
    write_json("publication.json", dict(**ident, validated_evidence=files))
    print("Review", result["verdict"], "for", SCIENCE,
          "raw response SHA-256", sha(raw))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    {"replay": replay, "review": review, "audit": audit}[sys.argv[1]]()
