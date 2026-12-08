"""Review post-reset M9 conditional repair at matched cut."""
import hashlib, json, os, subprocess, sys
from pathlib import Path
from uqcf_preparability_review import MODEL, call_model, parse_response

SCIENCE="73f5f6c92eff64d74f09d5b38f114d03b2d0bd81"
D=Path("ResearchHistory/UQCF-GEM/research/physical-bridge/holdings_forced_neighborhood")
OUT=Path("uqcf_m9_matched_cut_local_gate_evidence")
ARCHIVE=Path("ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity")
PATHS=[D/"M9_MATCHED_CUT_LOCAL_GATE.md",D/"m9_matched_cut_local_gate.py",D/"M9_NATIVE_SHADOW_CONSUMER.md",*[ARCHIVE/f for f in ("mechanisms.py","model.py","universe.py","verifier.py","inherited_binding.py")],*[ARCHIVE.parent/"v16.53-four-child-boundary"/f for f in ("producer.py","feasibility.py")]]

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
    raw=subprocess.check_output([sys.executable,"-B",str(D/"m9_matched_cut_local_gate.py")])
    (OUT/"m9_matched_cut_local_gate.json").write_bytes(raw)
    ret={"m9_matched_cut_local_gate.json":digest(raw)}
    write("replay.json",dict(**identity(),sha256={str(p):digest(gitshow(p)) for p in PATHS},
         reproduced=ret))

def packet():
    h="""Reconstruct or refute the original pinned M9/M6/clearance matched-cut witness. Verify full M6 guarded paths and maximum-layer inputs, source optional 4 and exact peak intervals, first arrival of shadow 0 relative to active deletions. Verify the actual final derived parent cut is absent from raw receiver paths, entire parent tables and all outside nested holdings agree after source reset, and at the matched cut the actual active test selects no clearance vs one uniquely determined spare 8 without label order at that decision. Verify the anonymous pre-cut histogram obstruction while keeping it diagnostic, not an actual read; check terminal sibling isomorphism and forged receipt rejection. Distinguish the externally supplied launch, target and earlier clip priority from the actual local branch. No physical or quantum claim. Return exactly one JSON OBJECT only with verdict ACCEPTED, REVISE or FAIL and arrays findings, missing_assumptions, counterexamples, limitations, constructive_analysis.
"""
    parts=[h.encode()]
    for p in PATHS:
        parts.extend((f"\nDOCUMENT {p}\n".encode(),gitshow(p),b"\nEND DOCUMENT\n"))
    for n in ("m9_matched_cut_local_gate.json",):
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
