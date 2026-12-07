"""Review the surviving receiver record and erasure prerequisite."""
import hashlib, json, os, subprocess, sys
from pathlib import Path
from uqcf_preparability_review import MODEL, call_model, parse_response

SCIENCE="879f111f7628fc196d5771bc28f627615646ca60"
D=Path("ResearchHistory/UQCF-GEM/research/physical-bridge/holdings_forced_neighborhood")
OUT=Path("uqcf_m4_prepared_unique_repair_evidence")
ARCHIVE=Path("ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity")
PATHS=[D/"M4_PREPARED_UNIQUE_REPAIR.md",D/"m4_repair_orbit.py",D/"M4_REPAIR_ORBIT.md",D/"m4_intracall_marker_correction.py",D/"M4_INTRACALL_MARKER_CORRECTION.md",D/"m4_trusted_donor_repair.py",D/"M4_TRUSTED_DONOR_REPAIR.md",D/"m1_layers_marker_vacancy_repair.py",D/"M1_LAYERS_MARKER_VACANCY_REPAIR.md",D/"m1_layers_source_selected_write.py",D/"M1_LAYERS_SOURCE_SELECTED_WRITE.md",D/"m1_cover_selector_bound.py",D/"M1_COVER_SELECTOR_BOUND.md",D/"m1_m4_single_record.py",D/"M1_M4_SINGLE_RECORD.md",D/"M1_M4_ORIGINAL_DIRECT_RECEIVE.md",D/"m1_m4_original_direct_receive.py",D/"M1_M4_ORIGINAL_RECEIVE_REPAIR.md",D/"m4_balanced_terminal_shape.py",D/"m4_prepared_unique_repair.py",D/"m4_erased_source_relay.py",D/"m4_exact_one_edit.py",D/"m4_unlabeled_topology.py",D/"M4_UNLABELED_TOPOLOGY.md",*[ARCHIVE/f for f in ("mechanisms.py","model.py","universe.py","verifier.py")]]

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
    raw=subprocess.check_output([sys.executable,"-B",str(D/"m4_prepared_unique_repair.py")])
    (OUT/"m4_prepared_unique_repair.json").write_bytes(raw)
    ret={"m4_prepared_unique_repair.json":digest(raw)}
    write("replay.json",dict(**identity(),sha256={str(p):digest(gitshow(p)) for p in PATHS},
         reproduced=ret))

def packet():
    h="""Independently reconstruct and challenge the stock alternate preparation using both original inputs, exact unordered slot/demand assignments and source-only difference. Verify that the stated one-nontrivial-row, donor-read and donor-preserving class allows exactly the correct clone in arm 2 and none in arm 5, without a named receiver or payload in the criterion. Check original stock realization, rank increase and recovery, geometry null, donor-overwrite control and scope: trusted source and actual complete command list supplied, no automatic stock selector. Return exactly one JSON OBJECT only, not an array, with verdict ACCEPTED, REVISE or FAIL and arrays findings, missing_assumptions, counterexamples, limitations, constructive_analysis.
"""
    parts=[h.encode()]
    for p in PATHS:
        parts.extend((f"\nDOCUMENT {p}\n".encode(),gitshow(p),b"\nEND DOCUMENT\n"))
    for n in ("m4_prepared_unique_repair.json",):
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
