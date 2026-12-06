"""Review of historical V1713 on two same-run stock P1 cut values."""
import hashlib, json, os, subprocess, sys
from pathlib import Path
from uqcf_preparability_review import MODEL, call_model, parse_response

SCIENCE="4e13e2d2723fc1027f9f506fb6072f63ee2b82dd"
D=Path("ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge")
OUT=Path("uqcf_v1713_two_cut_witness_evidence")
BASE=Path("ResearchHistory/UQCF-GEM/demos")
ARCHIVE=BASE
HIST=Path("Tmp/TOE/Einstein_13_V1720 retained_bridge_core/v1713_shape_rg.py")
PATHS=[HIST,D/"V1713_P1_TWO_CUT_WITNESS.md",D/"v1713_two_cut_witness.py",D/"P1_CUT_RESIDUAL_PORT.md",D/"p1_cut_residual_port.py",D/"P1_LAST_WITNESS_CUT.md",D/"p1_last_witness_cut.py",D/"P1_GEOMETRY_POINT_REFERENCE_BOUNDARY.md",ARCHIVE/"v16.23-overlap-descent/engine.py",ARCHIVE/"v16.25-pruning-refinement-closure/engine.py",ARCHIVE/"v16.26-consistency-increment-law/engine.py",ARCHIVE/"v16.26-consistency-increment-law/verify.py",ARCHIVE/"v16.22-response-selection-closure/engine.py",ARCHIVE/"v15.40-global-balance-geometry-specificity/response_geometry.py",ARCHIVE/"v16.53-four-child-boundary/producer.py",ARCHIVE/"v16.53-four-child-boundary/verifier.py",ARCHIVE/"v16.53-four-child-boundary/coverage.py",ARCHIVE/"v16.53-four-child-boundary/feasibility.py",ARCHIVE/"v16.53-four-child-boundary/cover.py"]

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
    raw=subprocess.check_output([sys.executable,"-B",str(D/"v1713_two_cut_witness.py"),str(ARCHIVE),str(HIST)])
    (OUT/"v1713_two_cut_witness.json").write_bytes(raw)
    ret={"v1713_two_cut_witness.json":digest(raw)}
    write("replay.json",dict(**identity(),sha256={str(p):digest(gitshow(p)) for p in PATHS},
         reproduced=ret))

def packet():
    h="""Independently challenge the same-stock two-loss witness. Check whether at cuts 4 and 11 the grade overlay truly isolates x and y, whether bare current data at 11 with y fixed are blind to x and both bare grades after 11 are blind to both for this family, and whether `currently` vs the entire prior history and the supplied event binding are correctly distinguished. Verify exact v1713 metric/runtime Weyl contraction, no clipping near the points, rational equal magnitude/mismatched Weyl, exact nonzero determinant and condition-number bound, local rather than global or physical observability. Verify simultaneous label/slot swap blindness and archive patch versus rounded printing and unknown placement. Check mathematical chart coordinate rank and exact source binding scope. Return exactly one JSON OBJECT only, not an array, with verdict ACCEPTED, REVISE or FAIL and arrays findings, missing_assumptions, counterexamples, limitations, constructive_analysis.
"""
    parts=[h.encode()]
    for p in PATHS:
        parts.extend((f"\nDOCUMENT {p}\n".encode(),gitshow(p),b"\nEND DOCUMENT\n"))
    for n in ("v1713_two_cut_witness.json",):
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
