"""Review complete legal paths with identical receiver history and different donor precedence."""
import hashlib, json, os, subprocess, sys
from pathlib import Path
from uqcf_preparability_review import MODEL, call_model, parse_response

SCIENCE="1956dee25c45b19489eca306b1c14084ae0968a0"
D=Path("ResearchHistory/UQCF-GEM/research/physical-bridge/holdings_forced_neighborhood")
OUT=Path("uqcf_v1653_donor_schedule_collision_evidence")
ARCHIVE=Path("ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity")
PATHS=[D/"V1653_DONOR_SCHEDULE_COLLISION.md",D/"v1653_donor_schedule_collision.py",D/"v1653_terminal_role_relay.py",D/"V1653_TERMINAL_ROLE_RELAY.md",D/"v1653_anonymous_retained_bit.py",D/"V1653_ANONYMOUS_RETAINED_BIT.md",*[ARCHIVE.parent/"v16.53-four-child-boundary"/f for f in ("producer.py","feasibility.py","cover.py","verifier.py","coverage.py")]]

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
    raw=subprocess.check_output([sys.executable,"-B",str(D/"v1653_donor_schedule_collision.py")])
    (OUT/"v1653_donor_schedule_collision.json").write_bytes(raw)
    ret={"v1653_donor_schedule_collision.json":digest(raw)}
    write("replay.json",dict(**identity(),sha256={str(p):digest(gitshow(p)) for p in PATHS},
         reproduced=ret))

def packet():
    h="""Falsify the scoped v16.53 theorem and complete counterfactual paths if possible. Check rank2 proof after an eligible prior co-holder cuts; check compact proper union and width assumptions and the flat-child qualifier. Audit read-only identification of the actual cover.py line-30 goal branch and equality with unprofiled replay. For all eight donor/priority combinations check supplied reorders (not stock outputs), 40 within the specified insertion family, unchanged root edit multiset, stock recursive child calls, full legal primitive paths, canonical endpoint equality and equal raw path lengths (not universal minimality), full stutter-free receiver trace, and actual leaf10 write while all original source leaves still hold the label. Distinguish equal total operation counts from access to a per-frame global clock; this does not derive a new producer or physical transport. Return exactly one JSON object with verdict ACCEPTED, REVISE or FAIL and arrays findings, missing_assumptions, counterexamples, limitations, constructive_analysis.\n"""
    parts=[h.encode()]
    for p in PATHS:
        parts.extend((f"\nDOCUMENT {p}\n".encode(),gitshow(p),b"\nEND DOCUMENT\n"))
    for n in ("v1653_donor_schedule_collision.json",):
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
