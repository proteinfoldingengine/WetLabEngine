"""Review stock re-entry with receiver-local edit selection."""
import hashlib, json, os, subprocess, sys
from pathlib import Path
from uqcf_preparability_review import MODEL, call_model, parse_response

SCIENCE="c388d85069269e0c989989b99c3784f5d9b3e9e1"
D=Path("ResearchHistory/UQCF-GEM/research/physical-bridge/holdings_forced_neighborhood")
OUT=Path("uqcf_v1653_reentry_local_dispatch_evidence")
ARCHIVE=Path("ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary")
PATHS=[D/"V1653_REENTRY_LOCAL_DISPATCH.md",D/"v1653_reentry_local_dispatch.py",*[ARCHIVE/f for f in ("producer.py","cover.py","feasibility.py","verifier.py","coverage.py")]]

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
    raw=subprocess.check_output([sys.executable,"-B",str(D/"v1653_reentry_local_dispatch.py")])
    (OUT/"v1653_reentry_local_dispatch.json").write_bytes(raw)
    ret={"v1653_reentry_local_dispatch.json":digest(raw)}
    write("replay.json",dict(**identity(),sha256={str(p):digest(gitshow(p)) for p in PATHS},
         reproduced=ret))

def packet():
    h="""Independently reconstruct or refute this exact v16.53 re-entry proof. Check original outside equality, common ordered receiver palettes and actual normalize signature, local raw masks and current/target singleton roles. Follow real captured child-local replace_role executions (compare 0 vs three, 0 vs ten writes), verify full traces and exact priority positives/negatives. Critically verify whether the computed singleton-pair anchor has any causal influence in this fixture: distinguish the anchor read from the actual stock local role comparison, and distinguish local edit selection from externally scheduled worker invocation. Assess the compact-lift label-equivalence lemma and limits, without promoting label-priority-sensitive behavior to anonymous geometry, durable provenance, quantum coherence, or physical mechanism. Return exactly one JSON OBJECT with verdict ACCEPTED, REVISE, or FAIL and arrays findings, missing_assumptions, counterexamples, limitations, constructive_analysis.
"""
    parts=[h.encode()]
    for p in PATHS:
        parts.extend((f"\nDOCUMENT {p}\n".encode(),gitshow(p),b"\nEND DOCUMENT\n"))
    for n in ("v1653_reentry_local_dispatch.json",):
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
