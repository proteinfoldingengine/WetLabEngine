"""Review post-reset M9 conditional repair at matched cut."""
import hashlib, json, os, subprocess, sys
from pathlib import Path
from uqcf_preparability_review import MODEL, call_model, parse_response

SCIENCE="1e39aa8db25b15f2286d02e79cff8f746d79cc2c"
D=Path("ResearchHistory/UQCF-GEM/research/physical-bridge/holdings_forced_neighborhood")
OUT=Path("uqcf_m9_shadow_orientation_evidence")
ARCHIVE=Path("ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity")
PATHS=[D/"M9_SHADOW_ORIENTATION.md",D/"m9_shadow_orientation.py",D/"M9_MATCHED_CUT_LOCAL_GATE.md",D/"m9_matched_cut_local_gate.py",*[ARCHIVE/f for f in ("mechanisms.py","model.py","universe.py","verifier.py","inherited_binding.py")],*[ARCHIVE.parent/"v16.53-four-child-boundary"/f for f in ("producer.py","feasibility.py")]]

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
    raw=subprocess.check_output([sys.executable,"-B",str(D/"m9_shadow_orientation.py")])
    (OUT/"m9_shadow_orientation.json").write_bytes(raw)
    ret={"m9_shadow_orientation.json":digest(raw)}
    write("replay.json",dict(**identity(),sha256={str(p):digest(gitshow(p)) for p in PATHS},
         reproduced=ret))

def packet():
    h="""Adversarially derive the exact transition properties of stock model.shadow at a fixed peak, then try to refute the frozen M6/M9 comparison. Check realizable ordered pairs from minimum covers, each pair's actual changed rows, rank drop of exactly one, and whether varying priority can always suppress acquisition at a given row (versus a single priority for an entire path). Check that the 0/1 relabeling changes actual priority while preserving the entire ordered decoded raw path, target order and receiver prior within each source arm, and evaluate both arms and the 6/7 specificity control. Check that only receiver agreement is claimed under reversal, not full-state agreement. Does this derive the first unsupported direction-of-delivery step, or show precisely what an alternative must supply? Distinguish classical conditional results from physical or quantum assertions. Return exactly one JSON OBJECT only with verdict ACCEPTED, REVISE or FAIL and arrays findings, missing_assumptions, counterexamples, limitations, constructive_analysis.
"""
    parts=[h.encode()]
    for p in PATHS:
        parts.extend((f"\nDOCUMENT {p}\n".encode(),gitshow(p),b"\nEND DOCUMENT\n"))
    for n in ("m9_shadow_orientation.json",):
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
