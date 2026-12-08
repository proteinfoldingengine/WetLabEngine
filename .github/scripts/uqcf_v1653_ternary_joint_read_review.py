"""Review the unmodified v16.53 ternary joint-read construction."""
import hashlib, json, os, subprocess, sys
from pathlib import Path
from uqcf_preparability_review import MODEL, call_model, parse_response

SCIENCE="fe4e6858edc62e3b0a48a34bc7cc6b9c9dc975c7"
D=Path("ResearchHistory/UQCF-GEM/research/physical-bridge/holdings_forced_neighborhood")
OUT=Path("uqcf_v1653_ternary_joint_read_evidence")
ARCHIVE=Path("ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary")
PATHS=[D/"V1653_TERNARY_JOINT_READ.md",D/"v1653_ternary_joint_read.py",*[ARCHIVE/f for f in ("producer.py","cover.py","feasibility.py","verifier.py","coverage.py")]]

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
    raw=subprocess.check_output([sys.executable,"-B",str(D/"v1653_ternary_joint_read.py")])
    (OUT/"v1653_ternary_joint_read.json").write_bytes(raw)
    ret={"v1653_ternary_joint_read.json":digest(raw)}
    write("replay.json",dict(**identity(),sha256={str(p):digest(gitshow(p)) for p in PATHS},
         reproduced=ret))

def packet():
    h="""Reconstruct or refute the frozen v16.53 ternary stock construction. Check both exact input tables and all 6 common label priorities; prove the anchor is the unique existing root overlap and enters the existing nested receiver call before any source write. Verify full receiver starts unchanged, the 2/6 mapped primitive edits, the exact deep rank traces, exact terminal equality, and absence of an inserted handler. Distinguish positional crossing under the supplied deep leaf order from invariance to global label priority; independently address the deep-leaf swapped control and whether it reverses polarity. Do not claim the ancestor reads shallow-leaf overlap directly or that a durable record, externally unscheduled initiation, physical interaction, or quantum coherence has been derived. Return exactly one JSON OBJECT with verdict ACCEPTED, REVISE, or FAIL and arrays findings, missing_assumptions, counterexamples, limitations, constructive_analysis.
"""
    parts=[h.encode()]
    for p in PATHS:
        parts.extend((f"\nDOCUMENT {p}\n".encode(),gitshow(p),b"\nEND DOCUMENT\n"))
    for n in ("v1653_ternary_joint_read.json",):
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
