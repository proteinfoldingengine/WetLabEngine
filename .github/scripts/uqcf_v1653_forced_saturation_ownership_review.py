"""Review the stock v16.53 forced-saturation pair."""
import hashlib, json, os, subprocess, sys
from pathlib import Path
from uqcf_preparability_review import MODEL, call_model, parse_response

SCIENCE="473b0e66c9d2046db3186192ee89bea1b1a51643"
D=Path("ResearchHistory/UQCF-GEM/research/physical-bridge/holdings_forced_neighborhood")
OUT=Path("uqcf_v1653_forced_saturation_ownership_evidence")
ARCHIVE=Path("ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary")
PATHS=[D/"V1653_FORCED_SATURATION.md",D/"v1653_anchor_overlap.py",D/"v1653_forced_saturation.py",*[ARCHIVE/f for f in ("producer.py","cover.py","feasibility.py","verifier.py","coverage.py")]]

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
    raw=subprocess.check_output([sys.executable,"-B",str(D/"v1653_forced_saturation.py")])
    (OUT/"v1653_forced_saturation.json").write_bytes(raw)
    ret={"v1653_forced_saturation.json":digest(raw)}
    write("replay.json",dict(**identity(),sha256={str(p):digest(gitshow(p)) for p in PATHS},
         reproduced=ret))

def packet():
    h="""First review run 47849475971 accepted the mathematics, but its constructive analysis called root complement duplicate removal "an existing receiver-owned use of the data." Its findings also grouped 2-vs-2 with asymmetric counts. Independently resolve these statements from the frozen stock files. Inspect the actual call sites; identify which routine owns the tables, what is observed versus acted upon, and whether the unmodified receiver actually reads the cardinality distinction across all 24 orders. Confirm or correct all four frequencies and check any other theorem premise independently. A review stating a true peak and an unearned reader must distinguish them explicitly. Adversarially reconstruct this exact v16.53 source contrast using original stock. Verify the two start and canonical target tables for every order, exact root rank, ownership/duplicate removal, the first mismatched label in A, the non-eviction claim, and whether the lift follows the same root supports. Verify peak cardinality 3 vs 4 is label-priority robust in the claimed scope, while clearance count is not; inspect natural-priority reuse and four zero-clearance orders. Seek a counterexample and distinguish a stock read/write of the changed receiver data from a durable provenance-bound outcome, and explain whether the source-to-ancestor-to-receiver structure is still scheduled. Do not promote this to a quantum or physical result. Return exactly one JSON OBJECT with verdict ACCEPTED, REVISE, or FAIL and arrays findings, missing_assumptions, counterexamples, limitations, constructive_analysis.
"""
    parts=[h.encode()]
    for p in PATHS:
        parts.extend((f"\nDOCUMENT {p}\n".encode(),gitshow(p),b"\nEND DOCUMENT\n"))
    for n in ("v1653_forced_saturation.json",):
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
