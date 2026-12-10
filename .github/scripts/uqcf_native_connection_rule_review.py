#!/usr/bin/env python3
from __future__ import annotations
import base64, hashlib, json, os, shutil, subprocess, sys, urllib.parse, urllib.request
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
BASE=ROOT/"ResearchHistory/UQCF-GEM/research/physical-bridge/connection_rule_followup"
SUPPLEMENT_REL="ResearchHistory/UQCF-GEM/research/physical-bridge/connection_rule_joint_interaction_supplement/JOINT_INTERACTION_CLAIMS.md"
SUPPLEMENT=ROOT/SUPPLEMENT_REL
SUPPLEMENT2_REL="ResearchHistory/UQCF-GEM/research/physical-bridge/connection_rule_persistence_supplement/PERSISTENCE_AND_STRENGTH_CLAIMS.md"
SUPPLEMENT2=ROOT/SUPPLEMENT2_REL
FROZEN_SHA="9f8e90d45b5b29f037d4da26d9672da710942162"
REPO="proteinfoldingengine/WetLabEngine"
CORE=[
 "README.md","SOURCE.md","orientation_generation/PETZ_REPORT.md",
 "orientation_generation/REPORT.md","covariant_environment/REPORT.md",
 "source_trace/REPORT.md","independent_check/REPORT.md","run_results.json","MANIFEST.json"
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
 sections.append(f"\n\n===== {SUPPLEMENT_REL} =====\n\n"+SUPPLEMENT.read_text())
 sections.append(f"\n\n===== {SUPPLEMENT2_REL} =====\n\n"+SUPPLEMENT2.read_text())
 scope=r"""
Review the whole argument and keep necessary mathematics, physical identification, and verification separate.

Required checks:
1. Re-derive complete positivity, trace preservation, quiet fixation, covariance, population preservation, and the g=3/4 numerical consequences of
   Phi_g(Y)=A_g Y A_g^dagger + g V Tr_R(TYT) V^dagger,
   A_g=S+sqrt(1-g)T+E.
2. Check whether the formula genuinely removes the arbitrary J-to-V phase binding, while still requiring the inherited tensor factorization, the joint projector T, an environment interface, routing, nonzero g, and invocation.
3. Check the stated Petz identity on the T restriction. Separately challenge the inference from that identity to a physical law: the full Petz map attenuates intact logical off-diagonals by 5/6, so the candidate splices identity survival on S to recovery on T.
4. Check the ordinary-pointer representation claim and whether it selects c=-1/2 only under the explicitly stated equivariant-dilation premises. Do not identify Hilbert-space capacity with an inherited accessible resource.
5. Check the source-constructor assembly. A harness that supplies P=S+E, the route, arguments and calls is conditional reuse, not a native caller.
6. Check the countermodel g=0. If g=0 obeys every listed static premise, those premises do not require interaction.
7. Assess the post-publication theorem as an adverse challenge, not frozen evidence unless independently derivable:
   with two stock writers K_i=P_i/sqrt(2) and any carrier-only CPTP map between them that cannot access the first pointer, exact preservation of the first record's exclusion forces every middle Kraus operator diagonal and hence zero final signed-record probability. The claimed bound for the stated positive H is
   p_sign <= [(sqrt(13)+2)/(12(sqrt(13)-2))] p_E.
   Decide whether the zero-leakage theorem and coefficient are correct, and state exact assumptions.
8. Independently review JOINT_INTERACTION_CLAIMS.md as adverse post-publication evidence. Recompute the fixed two-pointer sign overlaps and whether the pulled-back branch is J^dagger/sqrt(6) on the complete Q support. Recompute the antisymmetric pullback T/2.
9. Check the direct-rotation/exchange/unwrite assembly with exact tensor ordering: whether U=D^dagger F D is unitary, has the two stated actions, satisfies U^2=I, and reduces to the g=1 return on Q after tracing the fresh pointer. State behavior outside Q and count the fresh blank, exchange, factor access and record disposal as supplied resources.
10. Re-derive the separable-input entanglement theorem for every g>0. Verify the output matrix element, carrier partial transpose, zero diagonal block, and the 5/864 negative weight at g=3/4. State the exact partition and resource assumptions behind the LOCC/separable-channel consequence.
11. Check whether a pointer-only CPTP channel fixing all three nonorthogonal spanning v_j rays must act as identity on the pointer, including phase and dilation caveats.
12. Check PERSISTENCE_AND_STRENGTH_CLAIMS.md independently. Prove or reject the mutual-orthogonality and finite-record dimension bound; recompute the ordinary-record N<=1 symmetry bound and the fixture weights 29/324 and 29/648.
13. Derive the general equivariant capacity N=b+c and the tensor-power values (3^k-1)/2. Treat the numerical four-embedding/five-use wraparound construction as conditional unless independently reproducible.
14. Prove or reject the fixed-channel theorem: pointwise S fixation, carrier-population preservation and covariance imply a single constant 0<=g<=1 with Tr(TY)-Tr(T Phi(Y))=g Tr(TY) for every Y on Q. Explicitly check Kraus freedom and cross-block cancellation.
15. Check the affine-mixture objection to state-dependent g(t), and verify the bounded historical source conclusions without mapping them to the quantum pair.
16. Keep all supplements separate from the already accepted frozen return packet. Do not infer a receiver, probability of invocation, matching-coordinate event, positive coupling law, durable record disposal, or native bridge from a conditional channel.

Return exactly one JSON object with:
- verdict: ACCEPTED, REVISE, or FAIL
- findings: array of strings
- missing_assumptions: array of strings
- counterexamples: array of strings
- limitations: array of strings
Explicitly identify the strongest defensible result and the first unsupported correspondence. No markdown outside the JSON.
"""
 return ("You are the independent whole-argument scientific reviewer.\n"+scope+"".join(sections)).encode()

def verify(out):
 subprocess.run(["git","cat-file","-e",FROZEN_SHA+"^{commit}"],cwd=ROOT,check=True)
 subprocess.run(["git","diff","--exit-code",FROZEN_SHA,"--",str(BASE.relative_to(ROOT))],cwd=ROOT,check=True)
 m=run(sys.executable,"VERIFY_MANIFEST.py",cwd=BASE)
 a=run(sys.executable,"run_audit.py",cwd=BASE)
 rr=json.loads((BASE/"run_results.json").read_text())
 assert rr["all_passed"] is True
 prompt=packet(); (out/"review_input.md").write_bytes(prompt)
 (out/"verify_manifest.stdout").write_text(m.stdout); (out/"verify_manifest.stderr").write_text(m.stderr)
 (out/"run_audit.stdout").write_text(a.stdout); (out/"run_audit.stderr").write_text(a.stderr)
 writej(out/"integrity.json",{"status":"PASS","frozen_sha":FROZEN_SHA,"workflow_sha":os.getenv("GITHUB_SHA"),
  "core_sha256":({r:sha((BASE/r).read_bytes()) for r in CORE}|{SUPPLEMENT_REL:sha(SUPPLEMENT.read_bytes()),SUPPLEMENT2_REL:sha(SUPPLEMENT2.read_bytes())}),"prompt_sha256":sha(prompt),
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
 raw,blob=gh(SUPPLEMENT_REL,FROZEN_SHA)
 assert raw==SUPPLEMENT.read_bytes()
 reads.append({"path":SUPPLEMENT_REL,"blob":blob,"sha256":sha(raw)})
 raw,blob=gh(SUPPLEMENT2_REL,FROZEN_SHA)
 assert raw==SUPPLEMENT2.read_bytes()
 reads.append({"path":SUPPLEMENT2_REL,"blob":blob,"sha256":sha(raw)})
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
