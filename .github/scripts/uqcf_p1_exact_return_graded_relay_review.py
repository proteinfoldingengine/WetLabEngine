"""Independent review of the stock exact-return graded relay."""
import hashlib, json, os, subprocess, sys
from pathlib import Path
from uqcf_preparability_review import MODEL, call_model, parse_response

SCIENCE="e832c327cd29181da1aae0fc3cacd8eb872045ec"
D=Path("ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge")
OUT=Path("uqcf_p1_exact_return_graded_relay_evidence")
BASE=Path("ResearchHistory/UQCF-GEM/demos")
ARCHIVE=BASE
PATHS=[D/"P1_EXACT_RETURN_GRADED_RELAY.md",D/"p1_exact_return_graded_relay.py",D/"P1_EXACT_RETURN_JOINT_READER.md",ARCHIVE/"v16.23-overlap-descent/engine.py",ARCHIVE/"v16.53-four-child-boundary/producer.py",ARCHIVE/"v16.53-four-child-boundary/verifier.py",ARCHIVE/"v16.53-four-child-boundary/coverage.py",ARCHIVE/"v16.53-four-child-boundary/feasibility.py",ARCHIVE/"v16.53-four-child-boundary/cover.py"]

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
    raw=subprocess.check_output([sys.executable,"-B",str(D/"p1_exact_return_graded_relay.py"),str(ARCHIVE)])
    (OUT/"exact_return_graded_relay.json").write_bytes(raw)
    ret={"exact_return_graded_relay.json":digest(raw)}
    write("replay.json",dict(**identity(),sha256={str(p):digest(gitshow(p)) for p in PATHS},
         reproduced=ret))

def packet():
    h="""Independently challenge the exact-table-return graded relay. Check actual full stock support execution, which frames bound the prefix, the initially indistinguishable receiver and requirement of one unchanged whole chart across each step for coordinates 0 through 4, even though no role owns leaf 4 continuously. Check whether W1/W2 alone fix the receiver bit, and whether positive GLOBAL gluing (not a new stock feedback loop, and not mere local positivity) forces the whole original grade at every frame in both matched preparations. Reconstruct the exterior and signed controls, exact first-gain and final refusal outcomes on empty gains, scope of the proof vs execution, and presence or absence of a stock grade operand. Look for counterexamples, including changes inside the ternary branch and an assumed W3. Return exactly one JSON OBJECT only, not an array, with verdict ACCEPTED, REVISE or FAIL and arrays findings, missing_assumptions, counterexamples, limitations, constructive_analysis.
"""
    parts=[h.encode()]
    for p in PATHS:
        parts.extend((f"\nDOCUMENT {p}\n".encode(),gitshow(p),b"\nEND DOCUMENT\n"))
    for n in ("exact_return_graded_relay.json",):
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
