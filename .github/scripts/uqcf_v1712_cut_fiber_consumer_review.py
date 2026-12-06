"""Review of the archived V1712 consumer on the P1 cut fiber."""
import hashlib, json, os, subprocess, sys
from pathlib import Path
from uqcf_preparability_review import MODEL, call_model, parse_response

SCIENCE="0caf37693fa95275109bb4cf7aa9df27496a3e09"
D=Path("ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge")
OUT=Path("uqcf_p1_v1712_cut_fiber_consumer_evidence")
BASE=Path("ResearchHistory/UQCF-GEM/demos")
ARCHIVE=BASE
HIST=Path("Tmp/TOE/Einstein_13_V1720 retained_bridge_core/v1712_rg.py")
PATHS=[HIST,D/"V1712_P1_CUT_FIBER_CONSUMER.md",D/"v1712_cut_fiber_consumer.py",D/"P1_CUT_RESIDUAL_PORT.md",D/"p1_cut_residual_port.py",D/"P1_LAST_WITNESS_CUT.md",D/"p1_last_witness_cut.py",D/"P1_GEOMETRY_POINT_REFERENCE_BOUNDARY.md",ARCHIVE/"v16.23-overlap-descent/engine.py",ARCHIVE/"v16.25-pruning-refinement-closure/engine.py",ARCHIVE/"v16.26-consistency-increment-law/engine.py",ARCHIVE/"v16.26-consistency-increment-law/verify.py",ARCHIVE/"v16.22-response-selection-closure/engine.py",ARCHIVE/"v15.40-global-balance-geometry-specificity/response_geometry.py",ARCHIVE/"v16.53-four-child-boundary/producer.py",ARCHIVE/"v16.53-four-child-boundary/verifier.py",ARCHIVE/"v16.53-four-child-boundary/coverage.py",ARCHIVE/"v16.53-four-child-boundary/feasibility.py",ARCHIVE/"v16.53-four-child-boundary/cover.py"]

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
    raw=subprocess.check_output([sys.executable,"-B",str(D/"v1712_cut_fiber_consumer.py"),str(ARCHIVE),str(HIST)])
    (OUT/"v1712_cut_fiber_consumer.json").write_bytes(raw)
    ret={"v1712_cut_fiber_consumer.json":digest(raw)}
    write("replay.json",dict(**identity(),sha256={str(p):digest(gitshow(p)) for p in PATHS},
         reproduced=ret))

def packet():
    h="""Independently challenge the same-stock-cut archival V1712 test. Check two-chart prior versus P1 collision, exact original rg_step operand and role semantics, six-cycle orientation-independent retention admitted only for positive fixed all-ones chart, and canonical grade-to-patch correspondence NOT derived. Verify index-level symbolic Qtensor formula, deactivation of eigenvalue clipping including archived probes, affine tensor quadratic, exact coefficients, disjoint 1/8 vs 1/4 ranges in both ports/placements, and exact 5/53 vs 8/53 alias. Review the before/after and zero-coupling controls and that actual grader/cut does not call V1712. Separate historical runtime consumer, metric diagnostic/norm, physical ownership and native binding. Return exactly one JSON OBJECT only, not an array, with verdict ACCEPTED, REVISE or FAIL and arrays findings, missing_assumptions, counterexamples, limitations, constructive_analysis.
"""
    parts=[h.encode()]
    for p in PATHS:
        parts.extend((f"\nDOCUMENT {p}\n".encode(),gitshow(p),b"\nEND DOCUMENT\n"))
    for n in ("v1712_cut_fiber_consumer.json",):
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
