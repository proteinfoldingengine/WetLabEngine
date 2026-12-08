"""Review exact archived V1713 live two-level custody."""
import hashlib, json, os, subprocess, sys
from pathlib import Path
from uqcf_preparability_review import MODEL, call_model, parse_response

SCIENCE="b860b3303f0a19750267d9a90ed9b46a146da0bc"
D=Path("ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge")
OUT=Path("uqcf_v1713_two_level_custody_evidence")
BASE=Path("ResearchHistory/UQCF-GEM/demos")
ARCHIVE=BASE
HIST=Path("Tmp/TOE/Einstein_13_V1720 retained_bridge_core/v1713_shape_rg.py")
PATHS=[HIST,D/"V1713_TWO_LEVEL_CUSTODY.md",D/"V1713_P1_TWO_CUT_WITNESS.md",D/"v1713_two_cut_witness.py",D/"v1713_two_level_custody.py",D/"P1_CUT_RESIDUAL_PORT.md",D/"p1_cut_residual_port.py",D/"P1_LAST_WITNESS_CUT.md",D/"p1_last_witness_cut.py",D/"P1_GEOMETRY_POINT_REFERENCE_BOUNDARY.md",ARCHIVE/"v16.23-overlap-descent/engine.py",ARCHIVE/"v16.25-pruning-refinement-closure/engine.py",ARCHIVE/"v16.26-consistency-increment-law/engine.py",ARCHIVE/"v16.26-consistency-increment-law/verify.py",ARCHIVE/"v16.22-response-selection-closure/engine.py",ARCHIVE/"v15.40-global-balance-geometry-specificity/response_geometry.py",ARCHIVE/"v16.53-four-child-boundary/producer.py",ARCHIVE/"v16.53-four-child-boundary/verifier.py",ARCHIVE/"v16.53-four-child-boundary/coverage.py",ARCHIVE/"v16.53-four-child-boundary/feasibility.py",ARCHIVE/"v16.53-four-child-boundary/cover.py"]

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
    raw=subprocess.check_output([sys.executable,"-B",str(D/"v1713_two_level_custody.py"),str(ARCHIVE),str(HIST)])
    (OUT/"v1713_two_level_custody.json").write_bytes(raw)
    ret={"v1713_two_level_custody.json":digest(raw)}
    write("replay.json",dict(**identity(),sha256={str(p):digest(gitshow(p)) for p in PATHS},
         reproduced=ret))

def packet():
    h="""Independently audit the two-level V1713 custody construction. Re-derive exact reuse of the actual original loop's returned array, and check the observation wrappers/float versus exact standalone run. Derive the final patch from the two distinct first-level blocks using the same numeric pair, cancellation of the mixed term, the five listed two-row minors and the resulting global exact distinction only for fixed layout with nonzero g. Check actual P1 stock pre/post donor operand identities, separate event assignment and both after-cut replacements. In particular challenge whether the loop actually accepts the two events at different times (not claimed), records original provenance, requires a separate mailbox, or makes an original physical receiver observation. Distinguish fixed arrays, related cyclic relabelings and caller-assigned block order. Return exactly one JSON OBJECT only, not an array, with verdict ACCEPTED, REVISE or FAIL and arrays findings, missing_assumptions, counterexamples, limitations, constructive_analysis.
"""
    parts=[h.encode()]
    for p in PATHS:
        parts.extend((f"\nDOCUMENT {p}\n".encode(),gitshow(p),b"\nEND DOCUMENT\n"))
    for n in ("v1713_two_level_custody.json",):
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
