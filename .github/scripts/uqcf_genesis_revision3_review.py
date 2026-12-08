"""Independent read-only review of frozen Genesis Pin revision 3."""
import hashlib, json, os, re, subprocess, sys
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
from uqcf_preparability_review import MODEL, call_model, parse_response
SCIENCE="9f475e703f2df12ee3fa0bd81c3611f9e149ecf2"
FROZEN=Path(".uqcf-hypothesis-freeze")
DIR=FROZEN/"ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis"
OUT=Path("uqcf_genesis_revision3_evidence")
PATHS=[DIR/"README.md",DIR/"Genesis_Pin_Working_Hypothesis.docx"]
def gitshow(p):
    return subprocess.check_output(["git","show",f"{SCIENCE}:{p.relative_to(FROZEN)}"])
def digest(b):
    return hashlib.sha256(b).hexdigest()

def write(n,o):
    (OUT/n).write_text(json.dumps(o,sort_keys=True,indent=2)+"\n")

def identity():
    return dict(science_sha=SCIENCE,workflow_git_oid=os.environ["GITHUB_WORKFLOW_SHA"],
                workflow_head=os.environ["GITHUB_SHA"],run_id=os.environ["GITHUB_RUN_ID"],
                attempt=os.environ["GITHUB_RUN_ATTEMPT"])

def parity(md,docx):
    q=lambda ns,t:f"{{{ns}}}{t}"
    w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
    r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    norm=lambda s:" ".join(s.split())
    head=md.split("\n[^1]:",1)[0]
    paras=[s for s in head.split("\n\n") if s.strip()]
    body=[norm(re.sub(r"\[\^\d+\]","",re.sub(r"^#+ ","",s,flags=re.M))) for s in paras]
    ids=[re.findall(r"\[\^(\d+)\]",s) for s in paras]
    with ZipFile(docx) as z:
        p=ET.fromstring(z.read("word/document.xml")).find(q(w,"body")).findall(q(w,"p"))
        contents=[norm("".join((e.text or "") if e.tag==q(w,"t") else " " for e in pp.iter() if e.tag in {q(w,"t"),q(w,"br"),q(w,"tab")})) for pp in p]
        assert contents==body,[(x,y) for x,y in zip(contents,body) if x!=y]
        assert [[e.attrib[q(w,"id")] for e in pp.iter(q(w,"footnoteReference"))] for pp in p]==ids
        rel={e.attrib["Id"]:e.attrib["Target"] for e in ET.fromstring(z.read("word/_rels/footnotes.xml.rels"))}
        observed={f.attrib[q(w,"id")]:[rel[e.attrib[q(r,"id")]] for e in f.iter(q(w,"hyperlink"))] for f in ET.fromstring(z.read("word/footnotes.xml"))}
    targets={i:re.findall(r"\]\((https?://[^\s)]+)\)",s) for i,s in re.findall(r"^\[\^(\d+)\]: (.*)$",md,re.M)}
    assert len(targets)==14 and all(observed[i]==v for i,v in targets.items())
    return dict(matched_body_paragraphs=len(body),matched_cited_url_targets=sum(map(len,targets.values())),matched_paragraph_footnote_placement=True)
def replay():
    for p in PATHS:
        assert p.read_bytes()==gitshow(p),p
    cert=parity(PATHS[0].read_text(encoding="utf-8"),PATHS[1])
    write("parity.json",cert)
    write("replay.json",dict(**identity(),sha256={str(p):digest(gitshow(p)) for p in PATHS},verified=cert))
def packet():
    p=b"""Review exact Genesis Pin revision 3 independently as a working hypothesis, not a proven claim. The complete Markdown below was checked against the Word's paragraph text, footnote placement and URL targets. Do not claim to have rerun or verified the linked sources. Assess parsimony: distinguish supplied receiver identity, factorization, traversal/priority, provenance, and event/idle occurrence from what the model derives. Separate dependency order from clock time, classical label constructions from quantum evidence, and conditional October work from the broader hypothesis. Provide exact suggested edits and say which parts you assessed. Output one JSON object with verdict ACCEPTED (endorse as working hypothesis), REVISE (endorse with edits), or FAIL (blocking objection) and arrays findings, missing_assumptions, counterexamples, limitations, constructive_analysis.\n"""
    return p+b"\nPINNED REVISION 3\n"+gitshow(PATHS[0])+b"\nTEXT AND FOOTNOTE PARITY\n"+(OUT/"parity.json").read_bytes()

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
