"""Review nested rank restoration."""
import hashlib, json, os, subprocess, sys
from pathlib import Path
from uqcf_preparability_review import MODEL, call_model, parse_response

SCIENCE="dd73f3482d7324c59ab9094c6171789aef0426a3"
D=Path("ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge")
OUT=Path("uqcf_v1653_nested_rank_restoration_evidence")
ARCHIVE=Path("ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary")
PATHS=[D/"V1653_NESTED_RANK_RESTORATION.md",D/"v1653_nested_rank_restoration.py",*[ARCHIVE/f for f in ("producer.py","verifier.py","cover.py","coverage.py","feasibility.py")]]+[Path("ResearchHistory/UQCF-GEM/demos/v16.25-pruning-refinement-closure/engine.py"),D/"V1653_COMPLEMENT_CLEANUP_SOURCE.md",D/"V1653_COMPLEMENT_CLEANUP_SOURCE_REVIEW.md"]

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
    raw=subprocess.check_output([sys.executable,"-B",str(D/"v1653_nested_rank_restoration.py")])
    (OUT/"v1653_nested_rank_restoration.json").write_bytes(raw)
    ret={"v1653_nested_rank_restoration.json":digest(raw)}
    write("replay.json",dict(**identity(),sha256={str(p):digest(gitshow(p)) for p in PATHS},
         reproduced=ret))

def packet():
    h="""Independently verify the inherited nested exact-rank argument, saturated outer restoration endpoint, and the five-role nonuniqueness control. Re-derive the cover-rank proof from containment during stock copy-first-then-delete and the nonempty complement test. Check replay counts 144/720 and 216/792, actual cross classification, off-leaf preparation versus leaf initial equality, and the common allowed outcome with five roles. Distinguish choice of cross, fixed Q, primitive copy phases, exact restoration, minimal two-edit assumption, and limit to actual local footprint not native provenance. Return exactly one JSON OBJECT only, not an array, with verdict ACCEPTED, REVISE or FAIL and arrays findings, missing_assumptions, counterexamples, limitations, constructive_analysis.
"""
    parts=[h.encode()]
    for p in PATHS:
        parts.extend((f"\nDOCUMENT {p}\n".encode(),gitshow(p),b"\nEND DOCUMENT\n"))
    for n in ("v1653_nested_rank_restoration.json",):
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
