"""Verify, review and publish the frozen forced-continuation argument."""
import hashlib
import json
import lzma
import os
from pathlib import Path
import subprocess
import sys
import tempfile


SCIENCE = "aca704e6c15333b4c84e99149ebff359470f5ee2"
SOURCE = "f8b69df0bff59e583dd7e48d30e69b4ed1d389e0"
DIR = Path("ResearchHistory/UQCF-GEM/research/physical-bridge/inherited_trim_consumer")
THEOREM = DIR / "FORCED_CONTINUATION_RECORD.md"
V26 = Path("ResearchHistory/UQCF-GEM/demos/v16.26-consistency-increment-law/engine.py")
V27 = Path("ResearchHistory/UQCF-GEM/demos/v16.27-increment-attribution-closure/engine.py")
ARCHIVE = Path("ResearchHistory/UQCF-GEM/demos/v16.27-increment-attribution-closure/completion/evidence/FULL_CERTIFICATES.json.xz")
Q872 = Path("ResearchHistory/UQCF-GEM/research/physical-bridge/loop-results/2026-11-30_1520_q872_RESULT.md")
OUT = Path("forced_continuation_evidence")
SCRIPTS = Path(".github/scripts").resolve()
sys.path.insert(0, str(SCRIPTS))
from uqcf_preparability_review import MODEL, accepted, call_model, parse_response


def sha(data):
    return hashlib.sha256(data).hexdigest()


def git_bytes(commit, path):
    return subprocess.check_output(["git", "show", f"{commit}:{path}"])


def identity():
    return dict(scientific_sha=SCIENCE, source_sha=SOURCE,
                workflow_sha=os.environ["UQCF_WORKFLOW_SHA"],
                run_id=os.environ["GITHUB_RUN_ID"],
                run_attempt=os.environ["GITHUB_RUN_ATTEMPT"])


def write_json(name, obj):
    (OUT / name).write_text(json.dumps(obj, indent=2, sort_keys=True) + "\n")


def verify_checkpoint():
    assert THEOREM.read_bytes() == git_bytes(SCIENCE, THEOREM)
    blobs = {
        V26: "c10ac57f988a439144e21898bd2b33ece0838a9b",
        V27: "48f132d141167d9cd85ff79ec41720b5dca4f8bb",
        ARCHIVE: "e74ea31df95a4d3a0cf1c4713e589aa2ad2a3409",
    }
    for path, expected in blobs.items():
        data = git_bytes(SOURCE, path)
        with tempfile.NamedTemporaryFile() as f:
            f.write(data)
            f.flush()
            got = subprocess.check_output(["git", "hash-object", f.name], text=True).strip()
        assert got == expected


def replay():
    verify_checkpoint()
    OUT.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as raw:
        raw = Path(raw)
        v26 = raw / "v26.py"
        archive = raw / "certificates.json.xz"
        v26.write_bytes(git_bytes(SOURCE, V26))
        archive.write_bytes(git_bytes(SOURCE, ARCHIVE))
        assert sha(lzma.decompress(archive.read_bytes())) == \
            "1397e6d798c73126fc547afffb4bb7f681645bd83665af9b7ae6a66e472c866d"
        producer = subprocess.check_output([
            sys.executable, "-B", str(DIR / "forced_continuation_producer.py"),
            str(v26), str(archive)])
    (OUT / "producer.json").write_bytes(producer)
    checker = subprocess.check_output([
        sys.executable, "-B", str(DIR / "forced_continuation_checker.py"),
        str(OUT / "producer.json")])
    (OUT / "checker.json").write_bytes(checker)
    produced, checked = json.loads(producer), json.loads(checker)
    assert produced["initial_legal_set"] == [[0, 3], [1, 3]]
    assert [x["unique_continuation"] for x in produced["arms"]] == [[0, 1], [1, 1]]
    assert [x["owner_at_1_after_second"] for x in produced["arms"]] == [[1], [0]]
    assert checked["status"] == "ACCEPTED" and checked["arms"] == 2
    assert set(checked["controls"].values()) == {"REJECTED"}
    assert len(checked["controls"]) == 8
    write_json("replay.json", dict(
        **identity(), producer_sha256=sha(producer), producer_bytes=len(producer),
        checker_sha256=sha(checker), checker_bytes=len(checker),
        source_blobs={str(V26): "c10ac57f988a439144e21898bd2b33ece0838a9b",
                      str(V27): "48f132d141167d9cd85ff79ec41720b5dca4f8bb",
                      str(ARCHIVE): "e74ea31df95a4d3a0cf1c4713e589aa2ad2a3409"},
        archive_raw_sha256=produced["archive_raw_sha256"],
        controls=checked["controls"], fixed_arms=2))


def prompt():
    header = """Independently reconstruct and challenge this UQCF-GEM Path-A analytical argument.

The proposed theorem concerns the inherited v16.26 atomic retained-view deletion. It proves exactly
how the endpoint-free legal deletion set can change after one legal deletion. The strongest positive
construction uses an original v16.27 paired witness: two first events start from the same table, leave
site 1 with the same owner fiber, but each after-table admits exactly one legal continuation in the
same view as the first event. Accepting actual continued occurrence, that second inherited deletion
writes distinct terminal owner fibers at site 1. The stock archived paths take those continuations.

Reconstruct Theorems 3.1 and 4.1 from the definitions. In particular check whether only the parent of
the removed leaf can newly become deletable in the changed view, whether only moves at the removed
site can lose union preservation, and whether the paired singleton legal sets genuinely make the
endpoint irrelevant in the fixed witness. Check the producer against the immutable stock v16.26
source and original v16.27 archive. Check the independent checker without relying on producer decision
functions and inspect all rejecting controls.

Challenge every interpretation boundary. The stock v16.27 legal_steps implementation is endpoint
filtered; the analytical singleton result, not that software enumerator, must remove endpoint choice
for the focal arms. Actual atemporal occurrence is accepted input, but an arbitrary mathematical
deletion is not thereby identified with a physical event. The second deletion is earned only as an
existing system-side operation consuming the exact retained after-table. A vertex, view index,
singleton legal move, owner fiber, certificate or software enumeration is not a receiver or available
observation. Decide whether the proof earns only a same-object event/state/consumer/state trace and
leaves receiver ownership/access as the first unsupported correspondence.

The disclosed archive scan counts are exploratory diagnostics and are not part of the theorem or a
new prospectively enumerated campaign. The frozen claim is the general analytical proof plus the two
fixed original witness arms. Q872 is included to prevent reusing anonymous merge counts as a receiver.

Return JSON with verdict ACCEPTED, REVISE, or FAIL; arrays findings, missing_assumptions,
counterexamples, limitations, and constructive_analysis; native_bridge_status (exactly NOT_DERIVED
unless a native receiver and access are actually derived); and next_native_obligation. Give concrete
evidence for objections. ACCEPTED requires empty findings, missing_assumptions, and counterexamples.
"""
    docs = [
        (str(THEOREM), git_bytes(SCIENCE, THEOREM)),
        (str(V26), git_bytes(SOURCE, V26)),
        (str(V27), git_bytes(SOURCE, V27)),
        (str(Q872), git_bytes(SOURCE, Q872)),
        (str(DIR / "forced_continuation_producer.py"),
         (DIR / "forced_continuation_producer.py").read_bytes()),
        (str(DIR / "forced_continuation_checker.py"),
         (DIR / "forced_continuation_checker.py").read_bytes()),
    ]
    parts = [header.encode()]
    for name, data in docs:
        parts += [f"\nDOCUMENT {name} - {len(data)} bytes\n".encode(), data,
                  b"\nEND DOCUMENT\n"]
    for path in (OUT / "producer.json", OUT / "checker.json", OUT / "replay.json"):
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
    assert receipt["fixed_arms"] == 2
    assert set(receipt["controls"].values()) == {"REJECTED"}


def review():
    verify_checkpoint()
    verified_replay()
    packet = prompt()
    (OUT / "prompt.txt").write_bytes(packet)
    raw = call_model(OUT, os.environ["GEMINI_API_KEY"], packet)
    text, result, model = parse_response(raw)
    (OUT / "review.txt").write_bytes(text)
    write_json("verdict.json", result)
    write_json("identity.json", dict(
        **identity(), model=model, prompt_sha256=sha(packet),
        response_sha256=sha(raw), verdict=result["verdict"]))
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
    assert text == (OUT / "review.txt").read_bytes() and result == recorded
    assert ident == dict(**identity(), model=model, prompt_sha256=sha(packet),
                         response_sha256=sha(raw), verdict=result["verdict"])
    request = json.loads((OUT / "request.json").read_bytes())
    assert request["contents"][0]["parts"][0]["text"].encode() == packet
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
