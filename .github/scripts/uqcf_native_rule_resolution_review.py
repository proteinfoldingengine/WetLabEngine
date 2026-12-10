#!/usr/bin/env python3
from __future__ import annotations
import base64, hashlib, json, os, shutil, subprocess, sys, urllib.parse, urllib.request
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
BASE=ROOT/"ResearchHistory/UQCF-GEM/research/physical-bridge/native_rule_resolution"
FROZEN_SHA="09d1c49842f1aafc4be594e04621884b7a181110"
REPO="proteinfoldingengine/WetLabEngine"
CORE=[
 "README.md","NATIVE_RULE_CONTRACT.md","source_expansion/REPORT.md",
 "source_expansion/INDEPENDENT_REVIEW.md","writer_inverse/REPORT.md",
 "axioms/REPORT.md","strictness/REPORT.md","run_results.json","MANIFEST.json"
]

def sha(b): return hashlib.sha256(b).hexdigest()
def writej(p,v): p.write_text(json.dumps(v,indent=2,sort_keys=True)+"\n",encoding="utf-8")
def run(*a,cwd=ROOT): return subprocess.run(a,cwd=cwd,text=True,capture_output=True,check=True)

def manifest(d):
 rows=[]
 for p in sorted(x for x in d.rglob("*") if x.is_file() and x.name!="ARTIFACT_MANIFEST.json"):
  rows.append({"path":str(p.relative_to(d)),"sha256":sha(p.read_bytes()),"bytes":p.stat().st_size})
 writej(d/"ARTIFACT_MANIFEST.json",{"files":rows})

def valid(d):
 j=json.loads((d/"ARTIFACT_MANIFEST.json").read_text())
 for r in j["files"]:
  p=d/r["path"]; b=p.read_bytes()
  assert sha(b)==r["sha256"] and len(b)==r["bytes"]

def packet():
 sections=[]
 for rel in CORE[:7]:
  sections.append(f"\n\n===== {rel} =====\n\n"+(BASE/rel).read_text())
 scope=r"""
Review the whole native-rule-resolution argument. Keep native informational structure, necessary mathematics, observable distinctions, physical identification, and verification separate.

Required checks:
1. Reconstruct the unchanged v16.54 produce -> packet_family -> Path.packet -> Path.toggle execution. Determine whether one active packet really carries retained operand x through the identical intermediate visible table into the different receiver write, with actual successor adoption and all stated endpoint controls.
2. Treat the unchanged primitive toggle as the essential adverse control. It performs the same source gain and reaches the same intermediate table while leaving the receiver unchanged. Decide exactly what follows if the accepted event is (a) packet activation with operands x,y versus (b) only the individual source gain.
3. Check that x predates both writes in the active packet frame. Do not describe it as a record created by the first write. Distinguish a one-bit behaviorally sufficient statistic in the two-arm diagnostic from the richer actual frame state.
4. Audit the bounded caller census. Decide whether any inspected original caller binds an independently occurring event to the packet operand pair without supplied case identity, cover ordering, lexicographic priority, route, or call.
5. Re-derive the one-use quantum instrument
   Lambda_s(Y)=(I-sT)Y(I-sT)+(2s-s^2)TYT.
   Check CP/TP, coherent-S quiet fixation, unchanged T population, and receiver readout (485-12s)/3888, including 479/3888 at s=1/2. Decide whether this is a valid information-sensitive one-use response even though it has zero T-to-S transfer.
6. Keep the joint projector T, physical record/carrier interface, nonzero s, outcome factor and event association explicit. Check the stated all-outcome corank-one compilation and its primitive-type limitations; do not silently call s=1/2 a repeatable atomic primitive.
7. Re-derive the faithful-stationary obstruction: common-domain CPTP, invariant S and a faithful stationary state imply Phi^dagger(S)=S. Check its application to the named omega-preserving conditional-expectation class and all exclusions/limitations.
8. Check the strict-pruning countermodels, including the owner-preserving M6+C^3 -> M6+C I3 reduction, faithful nontracial actual-algebra state, and unchanged Q receiver. Decide whether actual strict pruning or central-owner consistency selects this receiver.
9. Verify whether the packet's six scoped suites and immutable source identities support only the bounded claims. Separate local separate-agent checks and inherited verifier code from new external acceptance.
10. State the strongest defensible source advance and the first unsupported correspondence. Specifically decide whether the remaining gap is now the binding
    (accepted event, current native state) -> (operation type, operand relation, receiver domain),
    rather than absence of a conditional continuation.
11. Do not infer a physical probability law, arbitrary mathematical map/event identity, universal completion, receiver availability, temporal source-before-receiver ordering, or a structural-to-quantum correspondence that is not in the frozen packet.

Return exactly one JSON object with:
- verdict: ACCEPTED, REVISE, or FAIL
- findings: array of strings
- missing_assumptions: array of strings
- counterexamples: array of strings
- limitations: array of strings
Explicitly identify the strongest defensible result and first unsupported correspondence. No markdown outside the JSON.
"""
 return ("You are the independent whole-argument scientific reviewer.\n"+scope+"".join(sections)).encode()

def verify(out):
 subprocess.run(["git","cat-file","-e",FROZEN_SHA+"^{commit}"],cwd=ROOT,check=True)
 subprocess.run(["git","diff","--exit-code",FROZEN_SHA,"--",str(BASE.relative_to(ROOT))],cwd=ROOT,check=True)
 m=run(sys.executable,"VERIFY_MANIFEST.py",cwd=BASE)
 a=run(sys.executable,"run_audit.py","--portable",cwd=BASE)
 rr=json.loads((BASE/"run_results.json").read_text())
 assert rr["all_passed"] is True
 prompt=packet(); (out/"review_input.md").write_bytes(prompt)
 (out/"verify_manifest.stdout").write_text(m.stdout); (out/"verify_manifest.stderr").write_text(m.stderr)
 (out/"run_audit.stdout").write_text(a.stdout); (out/"run_audit.stderr").write_text(a.stderr)
 writej(out/"integrity.json",{"status":"PASS","frozen_sha":FROZEN_SHA,"workflow_sha":os.getenv("GITHUB_SHA"),
  "core_sha256":{r:sha((BASE/r).read_bytes()) for r in CORE},"prompt_sha256":sha(prompt),
  "native_bridge_status":"NOT_DERIVED","external_review_completed":False})
 manifest(out)

def review(out,prev):
 valid(prev); integ=json.loads((prev/"integrity.json").read_text())
 prompt=(prev/"review_input.md").read_bytes()
 assert integ["frozen_sha"]==FROZEN_SHA and sha(prompt)==integ["prompt_sha256"]
 sys.path.insert(0,str(ROOT/".github/scripts"))
 from uqcf_preparability_review import call_model,parse_response
 (out/"prompt.txt").write_bytes(prompt)
 raw=call_model(out,os.environ["GEMINI_API_KEY"],prompt)
 answer,v,model=parse_response(raw)
 (out/"review.txt").write_bytes(answer); writej(out/"verdict.json",v)
 writej(out/"review_identity.json",{"frozen_sha":FROZEN_SHA,"workflow_sha":os.getenv("GITHUB_SHA"),
  "model":model,"verdict":v["verdict"],"response_sha256":sha(raw),"prompt_sha256":sha(prompt),
  "request_sha256":sha((out/"request.json").read_bytes()),"model_metadata_sha256":sha((out/"model_metadata.json").read_bytes()),
  "native_bridge_status":"NOT_DERIVED"})
 manifest(out)

def gh(path,ref):
 url="https://api.github.com/repos/"+REPO+"/contents/"+urllib.parse.quote(path,safe="/")+"?ref="+ref
 req=urllib.request.Request(url,headers={"Authorization":"Bearer "+os.environ["GH_READ_TOKEN"],"Accept":"application/vnd.github+json"})
 with urllib.request.urlopen(req,timeout=60) as r: d=json.load(r)
 return base64.b64decode(d["content"]),d["sha"]

def publication(out,prev,rev):
 valid(prev); valid(rev)
 ident=json.loads((rev/"review_identity.json").read_text())
 assert ident["frozen_sha"]==FROZEN_SHA
 assert ident["response_sha256"]==sha((rev/"response.json").read_bytes())
 assert (rev/"prompt.txt").read_bytes()==(prev/"review_input.md").read_bytes()
 sys.path.insert(0,str(ROOT/".github/scripts"))
 from uqcf_preparability_review import parse_response
 answer,v,model=parse_response((rev/"response.json").read_bytes())
 assert answer==(rev/"review.txt").read_bytes() and v==json.loads((rev/"verdict.json").read_text()) and model==ident["model"]
 reads=[]
 for rel in CORE:
  rp=str((BASE/rel).relative_to(ROOT)); raw,blob=gh(rp,FROZEN_SHA)
  assert raw==(BASE/rel).read_bytes()
  reads.append({"path":rp,"blob":blob,"sha256":sha(raw)})
 writej(out/"publication_audit.json",{"status":"PASS","frozen_sha":FROZEN_SHA,"workflow_sha":os.getenv("GITHUB_SHA"),
  "review_verdict":v["verdict"],"model":model,"response_sha256":sha((rev/"response.json").read_bytes()),
  "immutable_readback":reads,"adverse_evidence_preserved":True,"native_bridge_status":"NOT_DERIVED","physical_result_claimed":False})
 for name,target in [("response.json","response.raw.json"),("review.txt","review.txt"),("verdict.json","verdict.json")]:
  shutil.copy2(rev/name,out/target)
 manifest(out)

def archive(out,prev,rev,pub):
 for d in (prev,rev,pub): valid(d)
 shutil.copytree(prev,out/"verification"); shutil.copytree(rev,out/"review"); shutil.copytree(pub,out/"publication")
 writej(out/"ARCHIVE_RECEIPT.json",{"status":"PASS","frozen_sha":FROZEN_SHA,"workflow_sha":os.getenv("GITHUB_SHA"),
  "run_id":os.getenv("GITHUB_RUN_ID"),"native_bridge_status":"NOT_DERIVED"})
 manifest(out)

def main():
 mode=sys.argv[1]; out=Path(sys.argv[2]).resolve(); out.mkdir(parents=True,exist_ok=True)
 try:
  if mode=="verify": verify(out)
  elif mode=="review": review(out,Path(sys.argv[3]).resolve())
  elif mode=="publication": publication(out,Path(sys.argv[3]).resolve(),Path(sys.argv[4]).resolve())
  elif mode=="archive": archive(out,Path(sys.argv[3]).resolve(),Path(sys.argv[4]).resolve(),Path(sys.argv[5]).resolve())
  else: raise ValueError("mode")
 except Exception as e:
  failure={"status":"INCOMPLETE","error_type":type(e).__name__,"error":str(e),
   "http_status":getattr(e,"code",None),"mode":mode}
  if isinstance(e,subprocess.CalledProcessError):
   failure.update({"cmd":e.cmd,"returncode":e.returncode,"stdout":e.stdout,"stderr":e.stderr})
  writej(out/"failure.json",failure)
  manifest(out); raise
if __name__=="__main__": main()
