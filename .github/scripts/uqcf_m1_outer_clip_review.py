"""Host a whole-argument independent review of one exploratory M1 witness."""
import hashlib, json, os, subprocess, sys
from pathlib import Path
from uqcf_preparability_review import MODEL, call_model, parse_response
SCIENCE="5e82599a733a9014f4785dc662ab1516454e1975"
ARCHIVE="63bdb1e6c38b13385213e3003b1415374914afb4"
D=Path("ResearchHistory/UQCF-GEM/research/physical-bridge/holdings_forced_neighborhood")
OUT=Path("uqcf_m1_outer_clip_evidence")
FROZEN=Path(".uqcf-m1-archive")
FOLDER=FROZEN/"ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity"
ARCHIVE_PATHS=[FOLDER/n for n in ("model.py","mechanisms.py","verifier.py")]
PATHS=[D/"M1_OUTER_CLIP_CROSSING.md",D/"m1_outer_clip_crossing.py"]+ARCHIVE_PATHS
def gitshow(p):
    ref, path=(ARCHIVE,p.relative_to(FROZEN)) if FROZEN in p.parents else (SCIENCE,p)
    return subprocess.check_output(["git","show",f"{ref}:{path}"])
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
    raw=subprocess.check_output([sys.executable,"-B",str(D/"m1_outer_clip_crossing.py"),str(FOLDER)])
    (OUT/"clip_replay.json").write_bytes(raw)
    write("replay.json",dict(**identity(),archive_sha=ARCHIVE,
          sha256={str(p):digest(gitshow(p)) for p in PATHS}, reproduced={"clip_replay.json":digest(raw)}))
def packet():
    p=b"""Independently adversarially review this exact single M1 example. Reconstruct the raw and returned path, compare canonical cover choices, and distinguish raw input-mask counterfactual from a stock trace. Try to falsify that stock code within one invocation chooses a follow-up whose shadow uses the just-written membership; check that the effect survives stitching into the full return. Examine whether this claim is merely global planning/clip, and whether the return begins after the internal write. Do not infer physical or quantum discovery, autonomy, removal of target/priority, or authenticated source custody. State whether the narrow software result is ACCEPTED, REVISE, or FAIL. Output exactly one JSON object with verdict and arrays findings, missing_assumptions, counterexamples, limitations, constructive_analysis. Explain the strongest surviving test for a receiver-owned rule.\n"""
    docs=[(str(f),gitshow(f)) for f in PATHS[:2]]
    docs += [("archived model",gitshow(ARCHIVE_PATHS[0])),
             ("archived packet family excerpt",gitshow(ARCHIVE_PATHS[1]).split(b"def transfer(",1)[0]),
             ("archived replay result",(OUT/"clip_replay.json").read_bytes())]
    return p+b"".join(f"\nBEGIN {n}\n".encode()+data+b"\nEND\n" for n,data in docs)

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
