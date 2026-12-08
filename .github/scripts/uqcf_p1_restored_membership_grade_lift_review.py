"""Independent review of the unique compatible grade lift at a restored membership."""
import hashlib, json, os, subprocess, sys
from pathlib import Path
from uqcf_preparability_review import MODEL, call_model, parse_response

SCIENCE="e4f1c909d46a28a6a0dd0c622a00f0cf0ae686db"
D=Path("ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge")
OUT=Path("uqcf_p1_restored_membership_grade_lift_evidence")
BASE=Path("ResearchHistory/UQCF-GEM/demos")
ARCHIVE=Path("ResearchHistory/UQCF-GEM")
PATHS=[D/"P1_RESTORED_MEMBERSHIP_GRADE_LIFT.md",D/"p1_restored_membership_grade_lift.py",ARCHIVE/"demos/v16.26-consistency-increment-law/engine.py",ARCHIVE/"demos/v16.23-overlap-descent/engine.py",ARCHIVE/"demos/v16.35-fiber-barrier-closure/producer.py",ARCHIVE/"demos/v16.35-fiber-barrier-closure/verifier.py",ARCHIVE/"foundational-closure-verification/produce_certificates.py",ARCHIVE/"foundational-closure-verification/exact_algebra.py",ARCHIVE/"foundational-closure-verification/lineage.py"]

def gitshow(p):
    return subprocess.check_output(["git","show",f"{SCIENCE}:{p}"])

def digest(b):
    return hashlib.sha256(b).hexdigest()

def write(n,o):
    (OUT/n).write_text(json.dumps(o,sort_keys=True,indent=2)+"\n")

def identity():
    return dict(science_sha=SCIENCE,workflow_git_oid=os.environ["GITHUB_WORKFLOW_SHA"],
                workflow_head=os.environ["GITHUB_SHA"],run_id=os.environ["GITHUB_RUN_ID"],
                attempt=os.environ["GITHUB_RUN_ATTEMPT"])

def replay():
    for p in PATHS:
        assert p.read_bytes()==gitshow(p),p
    raw=subprocess.check_output([sys.executable,"-B",str(D/"p1_restored_membership_grade_lift.py"),str(ARCHIVE)])
    (OUT/"restored_membership_grade_lift.json").write_bytes(raw)
    ret={"restored_membership_grade_lift.json":digest(raw)}
    write("replay.json",dict(**identity(),sha256={str(p):digest(gitshow(p)) for p in PATHS},
         reproduced=ret))

def packet():
    h="""Independently challenge the conditional grade-lift result. Treat appended sources and replay as evidence only. Check the original undirected support edge against both implementations; distinguish that edge from an actual directed event, the old zero-extension section from a compatible lift, and a constraint from an implementation. Verify the general uniqueness argument using the two covering projections, and the observed compatibility/zero-extension rejection and exact guessing bound on the known edge. Try another compatible lift with fixed T and old S marginal. Make clear which premises still need justification and whether any stock callback or physical mechanism is supplied by the sources. Return exactly one top-level JSON OBJECT, never an array, with verdict ACCEPTED, REVISE or FAIL and arrays findings, missing_assumptions, counterexamples, limitations, constructive_analysis.
"""
    parts=[h.encode()]
    for p in PATHS:
        parts.extend((f"\nDOCUMENT {p}\n".encode(),gitshow(p),b"\nEND DOCUMENT\n"))
    for n in ("restored_membership_grade_lift.json",):
        parts.extend((f"\nGENERATED {n}\n".encode(),(OUT/n).read_bytes(),b"\nEND GENERATED\n"))
    return b"".join(parts)

def review():
    p=packet()
    (OUT/"prompt.txt").write_bytes(p)
    raw=call_model(OUT,os.environ["GEMINI_API_KEY"],p)
    result(raw)

def result(raw):
    txt,verdict,model=parse_response(raw)
    assert verdict["verdict"] in ("ACCEPTED","REVISE","FAIL")
    (OUT/"review.txt").write_bytes(txt)
    write("verdict.json",verdict)
    write("identity.json",dict(**identity(),model=model,model_requested=MODEL,
          verdict=verdict["verdict"],response_sha256=digest(raw),
          prompt_sha256=digest(packet())))

def audit():
    previous={p.name:digest(p.read_bytes()) for p in OUT.iterdir() if p.is_file()}
    replay()
    raw=(OUT/"response.json").read_bytes()
    assert (OUT/"prompt.txt").read_bytes()==packet()
    assert json.loads((OUT/"request.json").read_bytes())["contents"][0]["parts"][0]["text"].encode()==packet()
    assert json.loads((OUT/"model_metadata.json").read_bytes())["name"]=="models/"+MODEL
    result(raw)
    assert previous=={p.name:digest(p.read_bytes()) for p in OUT.iterdir() if p.is_file()}
    write("publication.json",dict(**identity(),artifact_sha256=previous))
    print("Audited raw review for",SCIENCE,
          json.loads((OUT/"verdict.json").read_bytes())["verdict"])

if __name__=="__main__":
    OUT.mkdir(exist_ok=True)
    try:
        {"replay":replay,"review":review,"audit":audit}[sys.argv[1]]()
    except Exception as exc:
        write("failure.json",dict(**identity(),error_type=type(exc).__name__,
                                 http_status=getattr(exc,"code",None)))
        raise SystemExit("Replay, review or audit incomplete. See preserved sanitized evidence.")
