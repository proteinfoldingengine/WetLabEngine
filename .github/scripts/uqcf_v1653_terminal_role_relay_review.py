"""Review stock terminal-relay and source-cut precedence witness."""
import hashlib, json, os, subprocess, sys
from pathlib import Path
from uqcf_preparability_review import MODEL, call_model, parse_response

SCIENCE="17e0c551d3a79a302853c2143f52908c35cf2c74"
D=Path("ResearchHistory/UQCF-GEM/research/physical-bridge/holdings_forced_neighborhood")
OUT=Path("uqcf_v1653_terminal_role_relay_evidence")
ARCHIVE=Path("ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity")
PATHS=[D/"V1653_TERMINAL_ROLE_RELAY.md",D/"v1653_terminal_role_relay.py",D/"v1653_anonymous_retained_bit.py",D/"V1653_ANONYMOUS_RETAINED_BIT.md",*[ARCHIVE.parent/"v16.53-four-child-boundary"/f for f in ("producer.py","feasibility.py","cover.py","verifier.py","coverage.py")]]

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
    raw=subprocess.check_output([sys.executable,"-B",str(D/"v1653_terminal_role_relay.py")])
    (OUT/"v1653_terminal_role_relay.json").write_bytes(raw)
    ret={"v1653_terminal_role_relay.json":digest(raw)}
    write("replay.json",dict(**identity(),sha256={str(p):digest(gitshow(p)) for p in PATHS},
         reproduced=ret))

def packet():
    h="""Independently challenge the original v16.53 terminal-role relay and the mathematically necessary precedence at its matched boundary. Check tree/ranks, exact start, source-only terminal role vs other root co-holders, complement occupancy 5 to 6 to 5 with one relocated label and projection equality, stock exact source leaf clearance and root cut before the next paired gain, and then the actual later stock lift clearance writes exactly that label to receiver leaf 10 with continuous retention to endpoint. Check the 120 common priorities and four scoped positives. Challenge reverse-early acquisition both guard rejections, primitive-drop rejection, and whether the guard proves only a prior contraction and not a unique source in all preparations. Read evidence critically: not original conserved-information custody, physical time, autonomous triggering, quantum, or mechanically independent of supplied palette and launch. Return exactly one JSON object with verdict ACCEPTED, REVISE or FAIL and arrays findings, missing_assumptions, counterexamples, limitations, constructive_analysis.\n"""
    parts=[h.encode()]
    for p in PATHS:
        parts.extend((f"\nDOCUMENT {p}\n".encode(),gitshow(p),b"\nEND DOCUMENT\n"))
    for n in ("v1653_terminal_role_relay.json",):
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
