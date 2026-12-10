"""Complete the contracted source-shift pointer gate identified during review.

Uses only the same six saved contraction matrices and pinned shift builder.
This is not a rerun or repair of the failed unitarity/covariance gates.
"""
import sys
if not __debug__:
    raise SystemExit("Shift pointer verification refuses Python -O")
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np

ROOT=Path(__file__).resolve().parent
EXPECTED_INPUT="bbbf052bad702b34c06c39d1df1cf0c441f34542b99119a4a4c8f4765f2ba610"
EXPECTED_SOURCE="f18caabac70571a0b8d410c96c0daccccd78b5ae"
LABELS=["J:g=0","J:g=1/2","J:g=1","Q","I","halfI"]

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--source-dir",type=Path,default=ROOT.parent/"genesis_covariant_actualization")
    p.add_argument("--input",type=Path,default=ROOT/"results.json")
    p.add_argument("--output",type=Path,default=ROOT/"shift_pointer_results.json")
    args=p.parse_args()
    data=args.input.read_bytes()
    if hashlib.sha256(data).hexdigest()!=EXPECTED_INPUT:raise ValueError("Saved input identity mismatch")
    source=args.source_dir/"shift_history.py"; raw=source.read_bytes()
    if hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()!=EXPECTED_SOURCE:raise ValueError("Shift source identity mismatch")
    spec=importlib.util.spec_from_file_location("contracted_shift_pointer",source)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    certificate=json.loads(data)["julia_certificates"]
    if set(certificate)!=set(LABELS):raise ValueError("Saved contraction universe mismatch")
    rows=[]
    for label in LABELS:
        M=np.array(certificate[label]["first_blocks"][0],dtype=complex)
        U,block=module.finite_cyclic_power_dilation(M,1)
        if block!=1:raise ValueError("Unexpected source block")
        for i in range(3):
            diagonal=np.zeros(3);diagonal[i]=1
            pointer=np.kron(np.diag(diagonal),np.eye(3))
            lifted=np.kron(np.eye(3),pointer)
            residual=float(np.linalg.norm(U@lifted-lifted@U))
            rows.append({"id":f"shift_first/{label}/pointer{i}","residual":residual,"passes":residual<=2e-12})
    expected=[f"shift_first/{x}/pointer{i}" for x in LABELS for i in range(3)]
    if [r["id"] for r in rows]!=expected:raise ValueError("Pointer case identity mismatch")
    ok=all(r["passes"] for r in rows)
    result={"status":"PASS_CONTRACTED_POINTER_SUPPLEMENT" if ok else "FAIL_CONTRACTED_POINTER_SUPPLEMENT","purpose":"Complete the existing source-shift global-pointer gate identified in review; no added contractions or new thresholds","contract_sha":"54c7ba9a2625bd777fab1276873f14114834a2a5","source_sha":"33710b92f7d89e6bdc73c31d49f0fe50c6010c38","source_blob":EXPECTED_SOURCE,"input_sha256":EXPECTED_INPUT,"tolerance":2e-12,"rows":rows,"maximum_residual":max(r["residual"] for r in rows),"overall_source_status":"SOURCE_NUMERIC_GATE_FAILED"}
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(result["status"],"18 named pointer checks; maximum residual",result["maximum_residual"])
    print("Earlier source unitarity/covariance failures remain RED.")
    if not ok:raise SystemExit(1)

if __name__=="__main__":main()
