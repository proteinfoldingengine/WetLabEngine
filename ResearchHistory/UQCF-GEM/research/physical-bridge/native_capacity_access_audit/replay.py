"""Pinned-source native-capacity audit. See CONTRACT.md for the frozen domain."""
from __future__ import annotations
import sys
if not __debug__:
    raise SystemExit("Scientific replay refuses Python -O: assertions must remain enabled.")
import argparse
import copy
import hashlib
import importlib.util
import itertools
import json
import platform
import subprocess
from pathlib import Path
import numpy as np

SOURCE_SHA = "33710b92f7d89e6bdc73c31d49f0fe50c6010c38"
CONTRACT_SHA = "54c7ba9a2625bd777fab1276873f14114834a2a5"
BLOBS = {
    "record_dilation.py": "2b722dc944b0c36361265fcdc6e37bc2d841067b",
    "julia_recurrence.py": "77aad0be9d03cfa8e6284a7ded3904852e60922d",
    "shift_history.py": "f18caabac70571a0b8d410c96c0daccccd78b5ae",
    "defect_handoff.py": "c29f3de8ad63371c5e7f3616d2cfabc00993a9ad",
}
TOL, OP_TOL = 2e-12, 1e-7
GS = [("0", 0.0), ("1/2", 0.5), ("1", 1.0)]
LABELS = ["J:g=" + s for s, _ in GS] + ["Q", "I", "halfI"]
PERMS = list(itertools.permutations(range(3)))
QUIET_PAIRS = [(i, j) for i in range(3) for j in range(3) if i != j]
QUIET_IDS = [f"quiet/{i}{j}:{k}{l}" for i,j in QUIET_PAIRS for k,l in QUIET_PAIRS]
RESIDUALS, OP_RESIDUALS = {}, {}
NUMERIC_FAILURES = {}
CONTINUE_AFTER_NUMERIC_FAILURE = False

def blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

def verify_bytes(name, data):
    if blob(data) != BLOBS[name]:
        raise ValueError("Pinned source identity mismatch: " + name)

def load_source(path, name):
    data = (path / name).read_bytes()
    verify_bytes(name, data)
    spec = importlib.util.spec_from_file_location("native_capacity_" + name[:-3], path / name)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def near(name, actual, expected=0, operator=False):
    error = float(np.linalg.norm(np.asarray(actual) - np.asarray(expected)))
    (OP_RESIDUALS if operator else RESIDUALS)[name] = error
    if error > (OP_TOL if operator else TOL):
        NUMERIC_FAILURES[name] = {"residual":error,"threshold":OP_TOL if operator else TOL}
        if not CONTINUE_AFTER_NUMERIC_FAILURE:
            raise AssertionError(f"{name}: residual {error}")
    return error

def projector(v):
    return np.outer(v, v.conj())

def tr(a):
    return float(np.trace(a).real)

def apply(blocks, rho):
    return sum(k @ rho @ k.conj().T for k in blocks)

def quiet_fixed(blocks, prefix, eye):
    ids = []
    for i,j in QUIET_PAIRS:
        for k,l in QUIET_PAIRS:
            ident = f"quiet/{i}{j}:{k}{l}"
            unit = np.outer(eye[:,3*i+j], eye[:,3*k+l])
            near(prefix + "/" + ident, apply(blocks,unit), unit)
            ids.append(ident)
    if ids != QUIET_IDS:
        raise AssertionError("Quiet universe identity mismatch")
    return ids

def base_rates(label):
    if label.startswith("J:g="):
        g = dict(GS)[label[4:]]
        return g, 0.0, 1.0
    return 0.0, 0.0, 0.75 if label == "halfI" else 0.0

def expected_ids():
    ids = [f"{fam}/{label}" for fam in ["julia","shift_first","common_transport"] for label in LABELS]
    ids += [f"{fam}/g={s}" for fam in ["retained_copy","product_copy","output_swap"] for s,_ in GS]
    ids += [f"symmetry/{fam}/g={s}/" + "".join(map(str,p)) for fam in ["julia","retained_copy"] for s,_ in GS for p in PERMS]
    return ids

def validate_rows(rows):
    ids = [r["id"] for r in rows]
    if len(ids) != len(set(ids)) or sorted(ids) != sorted(expected_ids()):
        raise ValueError("Missing, duplicated, or substituted canonical case")
    for row in rows:
        fam,label = row["id"].split("/",1)
        if fam in ["julia","shift_first","common_transport"]:
            rejected = fam == "common_transport" and label not in ["I","halfI"]
            if rejected:
                if row["status"] != "REJECTED_SINGULAR":
                    raise ValueError("False source-domain acceptance")
                continue
            er,ea,eb = base_rates(label)
        elif fam in ["retained_copy","product_copy","output_swap"]:
            g=dict(GS)[label[2:]]
            er,ea,eb = (g/3,g/6,None) if fam=="product_copy" else (g,0.0,0.0 if fam=="output_swap" else None)
        elif fam=="symmetry":
            if row["residual"] > TOL:
                raise ValueError("False covariance")
            continue
        else:
            raise ValueError("Unknown family")
        for key,want in [("r",er),("a",ea),("b",eb)]:
            if want is not None and abs(row[key]-want)>TOL:
                raise ValueError("Wrong value: "+row["id"]+"/"+key)
        if fam in ["julia","shift_first"] and row["quiet_matrix_unit_ids"] != QUIET_IDS:
            raise ValueError("Wrong quiet matrix-unit universe")

def expect_rejection(fn):
    try:
        fn()
    except (ValueError,AssertionError):
        return True
    raise AssertionError("Rejecting control was accepted")

def main():
    global CONTINUE_AFTER_NUMERIC_FAILURE
    parser=argparse.ArgumentParser()
    parser.add_argument("--source-dir",type=Path,default=Path(__file__).resolve().parent.parent/"genesis_covariant_actualization")
    parser.add_argument("--output",type=Path,default=Path(__file__).with_name("results.json"))
    parser.add_argument("--continue-after-numeric-failure",action="store_true",help="Collect the frozen domain after a numerical gate fails; final exit remains nonzero.")
    args=parser.parse_args()
    CONTINUE_AFTER_NUMERIC_FAILURE = args.continue_after_numeric_failure
    modules={n:load_source(args.source_dir,n) for n in BLOBS}
    record,julia,shift,handoff=(modules[n] for n in BLOBS)
    eye=np.eye(9); small=np.eye(3)
    matches=[eye[:,3*i+i] for i in range(3)]
    embedding=np.column_stack(matches)
    E=embedding@embedding.T; Q=eye-E
    V=record.isometry_from_kraus(record.coordinate_plane_instrument())
    swap=np.zeros((9,9))
    for i in range(3):
        for j in range(3): swap[3*j+i,3*i+j]=1
    J=swap@V@embedding.T; F=J@J.conj().T
    near("source/isometry",V.conj().T@V,small)
    near("source/J_effect",J.conj().T@J,E)
    near("source/J_quiet_domain",J@Q)
    Rs=[np.kron(projector(small[:,i]),small) for i in range(3)]
    contractions={"J:g="+s:np.sqrt(g)*J for s,g in GS}
    contractions.update({"Q":Q,"I":eye,"halfI":eye/2})
    rows=[]; julias={}; julia_certificates={}
    fullE=np.kron(np.eye(2),E); fullQ=np.kron(np.eye(2),Q)
    quiet_initial=np.block([[Q/6,np.zeros((9,9))],[np.zeros((9,9)),np.zeros((9,9))]])
    sector_swap=np.block([[np.zeros((9,9)),eye],[eye,np.zeros((9,9))]])
    for label in LABELS:
        M=contractions[label]; U=julia.julia_unitary(M); julias[label]=U
        near("julia/"+label+"/unitary",U.conj().T@U,np.eye(18))
        L0,L1=U[:9,:9],U[9:,:9]
        blocks=[L0,L1]
        ids=quiet_fixed(blocks,"julia/"+label,eye)
        r=tr(Q@apply(blocks,E/3)); a=tr(E@apply(blocks,Q/6)); b=tr(L1@(Q/6)@L1.conj().T)
        mr=[tr(Q@apply(blocks,projector(m))) for m in matches]
        for i,R in enumerate(Rs): near(f"julia/{label}/pointer{i}",U@np.kron(np.eye(2),R)-np.kron(np.eye(2),R)@U)
        row={"id":"julia/"+label,"status":"PASS","r":r,"a":a,"b":b,"matched_r":mr,"quiet_matrix_unit_ids":ids}
        if label.startswith("J:g="):
            g=dict(GS)[label[4:]]; c=np.sqrt(1-g)
            D=Q+c*E; Ds=eye+(c-1)*F
            ideal=np.block([[np.sqrt(g)*J,Ds],[D,-np.sqrt(g)*J.conj().T]])
            near("julia/"+label+"/source_square_root_operator",U,ideal,operator=True)
            second=U@U@quiet_initial@(U.conj().T)@(U.conj().T)
            second_match=tr(fullE@second); near("julia/"+label+"/second_match",second_match,g/2)
            row["second_use_match"]=second_match
        rows.append(row)
        julia_certificates[label]={"unitary":U.real.tolist(),"first_blocks":[L0.real.tolist(),L1.real.tolist()]}
        shiftU,carrier=shift.finite_cyclic_power_dilation(M,1)
        near("shift/"+label+"/unitary",shiftU.conj().T@shiftU,np.eye(27))
        if carrier!=1: raise AssertionError("Unexpected inherited shift block")
        S0,S1=shiftU[9:18,9:18],shiftU[:9,9:18]
        near("shift/"+label+"/main_column",S0,L0)
        near("shift/"+label+"/exit_column",S1,L1)
        near("shift/"+label+"/unused_column",shiftU[18:,9:18])
        sblocks=[S0,S1]
        rows.append({"id":"shift_first/"+label,"status":"PASS","r":tr(Q@apply(sblocks,E/3)),"a":tr(E@apply(sblocks,Q/6)),"b":tr(S1@(Q/6)@S1.conj().T),"matched_r":[tr(Q@apply(sblocks,projector(m))) for m in matches],"quiet_matrix_unit_ids":quiet_fixed(sblocks,"shift/"+label,eye)})
        if label not in ["I","halfI"]:
            try: handoff.handoff_unitary(M)
            except ValueError as exc:
                if "invertible" not in str(exc): raise
                rows.append({"id":"common_transport/"+label,"status":"REJECTED_SINGULAR","reason":str(exc)})
            else: raise AssertionError("Unchanged polar helper accepted singular contraction")
        else:
            H=handoff.handoff_unitary(M); H0,H1=H[:9,:9],H[9:,:9]
            near("common/"+label+"/unitary",H.conj().T@H,np.eye(18))
            rows.append({"id":"common_transport/"+label,"status":"PASS","r":tr(Q@apply([H0,H1],E/3)),"a":tr(E@apply([H0,H1],Q/6)),"b":tr(H1@(Q/6)@H1.conj().T)})
    swap_metrics=[]
    for s,g in GS:
        fixed=sector_swap@julias["J:g="+s]
        near("output_swap/"+s+"/full_quiet_fixed",fixed@quiet_initial@fixed.conj().T,quiet_initial)
        near("output_swap/"+s+"/quiet_vectors_fixed",fixed[:,:9]@Q,np.vstack([Q,np.zeros((9,9))]))
        L0,L1=fixed[:9,:9],fixed[9:,:9]
        rows.append({"id":"output_swap/g="+s,"r":tr(Q@apply([L0,L1],E/3)),"a":tr(E@apply([L0,L1],Q/6)),"b":tr(L1@(Q/6)@L1.conj().T),"status":"SUPPLIED_COMPARISON"})
        swap_metrics.append({"g":g,"left_multiplication_changes_operator_norm":float(np.linalg.norm(fixed-julias["J:g="+s]))})
    e27=np.eye(27); Avec=[e27[:,9*i+3*i+i] for i in range(3)]
    A=sum(projector(a) for a in Avec)
    K=sum(projector(e27[:,9*i+3*j+i]) for i,j in QUIET_PAIRS)
    vs=[sum((small[:,j] for j in range(3) if j!=i))/np.sqrt(2) for i in range(3)]
    fvec=[np.kron(np.kron(small[:,i],vs[i]),vs[i]) for i in range(3)]
    L=sum(np.outer(f,a) for f,a in zip(fvec,Avec)); FD=L@L.T
    W=np.zeros((27,9))
    for i in range(3):
        for j in range(3): W[9*i+3*j+i,3*i+j]=1
    def traceD(rho): return np.trace(rho.reshape(9,3,9,3),axis1=1,axis2=3)
    def marginalD(rho): return np.trace(rho.reshape(9,3,9,3),axis1=0,axis2=2)
    near("copy/W_isometry",W.T@W,eye)
    near("copy/source_resolution",traceD(W@(V@V.conj().T/3)@W.T),Q/6)
    near("copy/match_pair",traceD(A/3),E/3); near("copy/quiet_pair",traceD(K/6),Q/6)
    near("copy/match_D",marginalD(A/3),small/3); near("copy/quiet_D",marginalD(K/6),small/3)
    product_match=np.kron(E/3,small/3); product_quiet=np.kron(Q/6,small/3)
    Ebig=np.kron(E,small); Qbig=np.kron(Q,small)
    copies={}; copy_certificates={}; repeat=[]
    for s,g in GS:
        U=e27+(np.sqrt(1-g)-1)*(A+FD)+np.sqrt(g)*(L-L.T); copies[s]=U
        near("copy/"+s+"/unitary",U.T@U,e27)
        near("copy/"+s+"/quiet_fixed",U@K,K)
        mrs=[]; dl=[]; rl=[]
        for i,a0 in enumerate(Avec):
            out=U@a0; R=np.kron(Rs[i],small); D=np.kron(eye,projector(small[:,i]))
            ri=float(np.vdot(out,Qbig@out).real); di=1-float(np.vdot(out,D@out).real); ri_loss=1-float(np.vdot(out,R@out).real)
            near(f"copy/{s}/match{i}/repair",ri,g); near(f"copy/{s}/match{i}/copy_loss",di,g); near(f"copy/{s}/match{i}/R_loss",ri_loss)
            near(f"copy/{s}/pointer{i}",U@R-R@U)
            mrs.append(ri); dl.append(di); rl.append(ri_loss)
            if g==1:
                near(f"copy/reuse{i}/first",out,fvec[i]); near(f"copy/reuse{i}/second",U@out,-a0)
                repeat.append({"label":i,"repair_undone":True,"copy_restored":True})
        rows.append({"id":"retained_copy/g="+s,"status":"CONDITIONAL_RESOURCE","r":tr(Qbig@U@(A/3)@U.T),"a":tr(Ebig@U@(K/6)@U.T),"matched_r":mrs,"D_label_loss":dl,"R_label_loss":rl})
        rows.append({"id":"product_copy/g="+s,"status":"REJECTING_BASELINE","r":tr(Qbig@U@product_match@U.T),"a":tr(Ebig@U@product_quiet@U.T)})
        copy_certificates[s]=U.real.tolist()
    for fam in ["julia","retained_copy"]:
        for s,g in GS:
            for p in PERMS:
                P=np.zeros((3,3))
                for i in range(3): P[p[i],i]=1
                pairP=np.kron(P,P)
                bigP=np.kron(np.eye(2),pairP) if fam=="julia" else np.kron(pairP,P)
                U=julias["J:g="+s] if fam=="julia" else copies[s]
                ident=f"symmetry/{fam}/g={s}/"+"".join(map(str,p))
                error=near(ident,U@bigP-bigP@U)
                rows.append({"id":ident,"status":"PASS","residual":error})
    validation_failure = None
    try:
        validate_rows(rows)
    except ValueError as exc:
        validation_failure = str(exc)
        if not CONTINUE_AFTER_NUMERIC_FAILURE:
            raise
    rejected={}
    rejected["missing_case"]=expect_rejection(lambda:validate_rows(rows[:-1]))
    rejected["duplicated_case"]=expect_rejection(lambda:validate_rows(rows+[rows[0]]))
    altered=copy.deepcopy(rows); altered[0]["id"]="julia/substitution"
    rejected["substituted_case"]=expect_rejection(lambda:validate_rows(altered))
    altered=copy.deepcopy(rows); altered[0]["r"]+=0.25
    rejected["wrong_value"]=expect_rejection(lambda:validate_rows(altered))
    altered=copy.deepcopy(rows); altered[0]["quiet_matrix_unit_ids"][-1]=altered[0]["quiet_matrix_unit_ids"][0]
    rejected["quiet_universe_substitution"]=expect_rejection(lambda:validate_rows(altered))
    rejected["corrupted_source"]=expect_rejection(lambda:verify_bytes("record_dilation.py",(args.source_dir/"record_dilation.py").read_bytes()+b" "))
    byid={r["id"]:r for r in rows}
    rejected["zero_g_is_full_julia_idleness"]=float(np.linalg.norm(julias["J:g=0"]@quiet_initial@julias["J:g=0"].T-quiet_initial))>0.1
    rejected["flagging_is_repair"]=abs(byid["julia/Q"]["r"])<TOL
    rejected["product_equals_correlated"]=float(np.linalg.norm(A/3-product_match))>0.1 and abs(byid["product_copy/g=1"]["a"]-1/6)<TOL
    rejected["copy_label_is_preserved"]=min(byid["retained_copy/g=1"]["D_label_loss"])>0.99
    rejected["output_swap_is_unchanged_source"]=min(x["left_multiplication_changes_operator_norm"] for x in swap_metrics)>0.1
    optimized=subprocess.run([sys.executable,"-O",str(Path(__file__).resolve())],capture_output=True,text=True)
    rejected["python_optimized"]=optimized.returncode!=0 and "refuses Python -O" in optimized.stderr
    if not all(rejected.values()): raise AssertionError("Rejecting control failed")
    for row in rows:
        prefix=row["id"].replace("shift_first/","shift/")
        failed=[k for k in NUMERIC_FAILURES if k==prefix or k.startswith(prefix+"/")]
        if failed:
            row["status"]="NUMERIC_GATE_FAILED"
            row["failed_gates"]=failed
    status="SOURCE_NUMERIC_GATE_FAILED" if NUMERIC_FAILURES or validation_failure else "SCOPED_PASS"
    packet={"status":status,"scientific_source_sha":SOURCE_SHA,"contract_sha":CONTRACT_SHA,"source_blobs":BLOBS,"native_resource_access":"NOT_DERIVED","native_initiation":"NOT_DERIVED","environment":{"python":platform.python_version(),"numpy":np.__version__},"tolerances":{"probability_unitarity_covariance":TOL,"singular_square_root_operator":OP_TOL},"canonical_ids":expected_ids(),"rows":sorted(rows,key=lambda r:r["id"]),"quiet_matrix_unit_ids":QUIET_IDS,"maximum_residual":max(RESIDUALS.values()),"maximum_source_operator_residual":max(OP_RESIDUALS.values()),"residuals":RESIDUALS,"source_operator_residuals":OP_RESIDUALS,"numeric_failures":NUMERIC_FAILURES,"canonical_value_validation_failure":validation_failure,"diagnostic_collection":CONTINUE_AFTER_NUMERIC_FAILURE,"rejecting_controls":rejected,"optimized_rejection":{"returncode":optimized.returncode,"stderr":optimized.stderr},"julia_certificates":julia_certificates,"retained_copy_unitaries":copy_certificates,"objects":{"V":V.real.tolist(),"J":J.real.tolist(),"E":E.tolist(),"Q":Q.tolist(),"W":W.tolist(),"A":A.tolist(),"K":K.tolist(),"L":L.tolist()},"retained_copy_reuse":repeat,"output_swap_comparison":swap_metrics}
    args.output.write_text(json.dumps(packet,indent=2,sort_keys=True)+"\n")
    print("Pinned source builders:4; canonical cases:",len(rows),"; quiet matrix units per case:",len(QUIET_IDS))
    for r in rows:
        if not r["id"].startswith("symmetry/"):
            print(r["id"],r["status"],{k:r[k] for k in ["r","a","b","second_use_match"] if k in r})
    print("Maximum residual",packet["maximum_residual"],"; source square-root operator residual",packet["maximum_source_operator_residual"])
    print("Rejecting controls",rejected)
    print("Numerical failures",NUMERIC_FAILURES)
    print(status+"; native resource access and initiation NOT_DERIVED")
    if status!="SCOPED_PASS": raise SystemExit(1)

if __name__=="__main__": main()
