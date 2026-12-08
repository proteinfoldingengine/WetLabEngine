"""Review the frozen Genesis Pin hypothesis and occurrence scope separation."""
import hashlib, json, os, subprocess, sys
from pathlib import Path
from uqcf_preparability_review import MODEL, call_model, parse_response

SCIENCE="bc04dc88cfda674b0843a3adb90d9f170d9483af"
D=Path("ResearchHistory/UQCF-GEM/research/physical-bridge/holdings_forced_neighborhood")
OUT=Path("uqcf_genesis_occurrence_separation_evidence")
FROZEN=Path(".uqcf-hypothesis-freeze")
FOLDER=FROZEN/"ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis"
HYPOTHESIS="3e135a79438d90dc71a8d43c02028217133e4097"
WORD=FOLDER/"Genesis_Pin_Working_Hypothesis.docx"
PATHS=[D/"GENESIS_OCCURRENCE_SEPARATION.md",D/"genesis_occurrence_separation.py",FOLDER/"README.md"]

def gitshow(p):
    if FROZEN in p.parents:
        return subprocess.check_output(["git","show", f"{HYPOTHESIS}:{p.relative_to(FROZEN)}"])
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
    for p in PATHS+[WORD]:
        assert p.read_bytes()==gitshow(p),p
    raw=subprocess.check_output([sys.executable,"-B",str(D/"genesis_occurrence_separation.py")])
    (OUT/"genesis_occurrence_separation.json").write_bytes(raw)
    ret={"genesis_occurrence_separation.json":digest(raw)}
    write("replay.json",dict(**identity(),sha256={str(p):digest(gitshow(p)) for p in PATHS+[WORD]},
         reproduced=ret))

def packet():
    h="""Review the exact December 7 frozen Genesis Pin working hypothesis (README is the matched Word body/footnote mirror), and independently try to break the two mathematical scope controls. Evaluate whether the conditional response and generative occurrence must be separated, the complete positivity and normalization of the idle extension, its support boundaries, the permutation stabilizer/orbit argument, and the 12 state x 3 exact checks. Distinguish supplied mathematical instrument, state and candidate outcomes from a physical producer. Suggest specific wording for the frozen hypothesis when needed, including finite model, clock, physical curvature and empirical scope. In constructive_analysis give your OWN version-specific view of the working hypothesis as written: endorse as hypothesis, endorse with specific edits, or object; neither acceptance of this supplement nor your verdict represents consensus. Output exactly one JSON object with verdict ACCEPTED, REVISE, or FAIL for the correctness and scope of the supplement, and arrays findings, missing_assumptions, counterexamples, limitations, constructive_analysis.\n"""
    parts=[h.encode()]
    for p in PATHS:
        parts.extend((f"\nDOCUMENT {p}\n".encode(),gitshow(p),b"\nEND DOCUMENT\n"))
    for n in ("genesis_occurrence_separation.json",):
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
