"""Review the archived retained Green response's exact source visibility."""
import hashlib, json, os, subprocess, sys
from pathlib import Path
from uqcf_preparability_review import MODEL, call_model, parse_response

SCIENCE="a3904c27d8e37b1d77d67d52f7b1cd809a865ef2"
D=Path("ResearchHistory/UQCF-GEM/research/physical-bridge/holdings_forced_neighborhood")
OUT=Path("uqcf_v1622_v1653_source_visibility_evidence")
ARCHIVE=Path("ResearchHistory/UQCF-GEM/demos")
GREEN=ARCHIVE/"v16.22-response-selection-closure"
BIND=ARCHIVE/"v15.56-response-selector-obstruction"
PATHS=[D/"V1622_V1653_SOURCE_VISIBILITY.md",D/"v1622_v1653_source_visibility.py",D/"v1653_terminal_role_relay.py",D/"V1653_TERMINAL_ROLE_RELAY.md",GREEN/"engine.py",GREEN/"TYPE_LEDGER.md",GREEN/"RESULTS.md",BIND/"source_binding.py",BIND/"native_source_bridge.py"]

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
    raw=subprocess.check_output([sys.executable,"-B",str(D/"v1622_v1653_source_visibility.py")])
    (OUT/"v1622_v1653_source_visibility.json").write_bytes(raw)
    ret={"v1622_v1653_source_visibility.json":digest(raw)}
    write("replay.json",dict(**identity(),sha256={str(p):digest(gitshow(p)) for p in PATHS},
         reproduced=ret))

def packet():
    h="""Challenge the exact cross-archive visibility result rather than assume an operational bridge. Check that the unchanged v16.22 exact engine and typed diagrams imply equality of retained potential iff the ancestral pushforward agrees under the fixed inverse, and the kernel dimension. Verify matched v16.53 14-site topology, all three supplied unit source contrasts with fixed sink, distinct fine fields/coincident nonzero coarse potentials, 225 retained extensions, min extensions [1] and any two of [1,5,11], and the independent path-sum and pair controls. Distinguish old binding schema from an existing event producer, and this diagnostic read from an actual receiver-owned operand or any physical source. Check the narrower depth-weighted sanity test versus the general diagram statement. Return exactly one JSON object with verdict ACCEPTED, REVISE or FAIL and arrays findings, missing_assumptions, counterexamples, limitations, constructive_analysis.\n"""
    parts=[h.encode()]
    for p in PATHS:
        parts.extend((f"\nDOCUMENT {p}\n".encode(),gitshow(p),b"\nEND DOCUMENT\n"))
    for n in ("v1622_v1653_source_visibility.json",):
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
