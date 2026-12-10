#!/usr/bin/env python3
"""Exact supporting controls for the writer-code separable rigidity proof.

This is an unnumbered exploratory audit, not an inherited event dispatcher.
The theorem is proved in theorem.md; finite checks do not prove it universally.
"""
from __future__ import annotations
import ast
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
import sympy as sp

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "source"
CHECKS: list[str] = []
Q3 = sp.eye(3)
I9 = sp.eye(9)
rt2 = sp.sqrt(2)


def check(name, condition):
    assert bool(condition), name
    CHECKS.append(name)


def equal(a, b):
    return all(sp.simplify(x) == 0 for x in a - b)


def tr(x):
    return sp.simplify(sp.trace(x))


def ket(r, c):
    out = sp.zeros(9, 1)
    out[3*r+c, 0] = 1
    return out


def density(v):
    return v * v.H


def partial_trace_record(x):
    return sp.Matrix(3, 3, lambda c, d: sum(x[3*r+c, 3*r+d] for r in range(3)))


def partial_trace_carrier(x):
    return sp.Matrix(3, 3, lambda r, s: sum(x[3*r+c, 3*s+c] for c in range(3)))


def blob_sha(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


manifest = json.loads((ROOT / "SOURCE_MANIFEST.json").read_text())
check("source_commit", manifest["commit"] == "33710b92f7d89e6bdc73c31d49f0fe50c6010c38")
for item in manifest["modules"]:
    check("source_blob:" + item["path"], blob_sha((SOURCE/item["path"]).read_bytes()) == item["blob"])

# Independent exact reconstruction. Actual source implementation is compared below.
record_vectors = [(sp.ones(3, 1) - Q3[:, j]) / rt2 for j in range(3)]
R = sp.Matrix.hstack(*record_vectors)
V = sp.Matrix.hstack(*[sp.kronecker_product(record_vectors[j], Q3[:, j]) for j in range(3)])
S = V * V.H
Q = sp.diag(*[int(r != c) for r in range(3) for c in range(3)])
T = Q - S
E = I9 - Q
check("writer_isometry", equal(V.H*V, Q3))
check("record_vectors_independent", sp.simplify(R.det()) != 0)
check("record_pair_nonorthogonality", all(tr(record_vectors[i].H*record_vectors[j]) == sp.Rational(1,2) for i in range(3) for j in range(3) if i != j))
for name, p in (("S", S), ("T", T), ("E", E), ("Q", Q)):
    check(name+"_projector", equal(p*p, p) and equal(p.H, p))
check("STorthogonal", equal(S*T, sp.zeros(9)))
check("STEcomplete", equal(S+T+E, I9))


def cs(y):
    return sp.simplify(S*y*S + (I9-S)*y*(I9-S))


def ct(y):
    return sp.simplify((I9-T)*y*(I9-T) + T*y*T)


check("candidate_tp", equal(S.H*S+(I9-S).H*(I9-S), I9))
for i in range(3):
    for j in range(3):
        y = V[:,i] * V[:,j].H
        check(f"quiet_matrix_unit_{i}_{j}", equal(cs(y), y))
q_indices = [3*r+c for r in range(3) for c in range(3) if r != c]
for i in q_indices:
    for j in q_indices:
        y = sp.zeros(9)
        y[i,j] = 1
        check(f"Q_equivalence_{i}_{j}", equal(cs(y), ct(y)))
# On E-S cross operators, the two channels differ: full-domain equivalence is false.
outside_cross = ket(0,0) * V[:,0].H
check("full_domain_difference_control", not equal(cs(outside_cross), ct(outside_cross)))

plus = (ket(1,0)+ket(0,1))/rt2
minus = (ket(1,0)-ket(0,1))/rt2
rho_plus, rho_minus = density(plus), density(minus)
check("matched_carrier_marginals", equal(partial_trace_record(rho_plus), partial_trace_record(rho_minus)))
check("matched_record_marginals", equal(partial_trace_carrier(rho_plus), partial_trace_carrier(rho_minus)))
read = density((Q3[:,0]+Q3[:,1])/rt2)
reads = []
for tag, rho in (("plus", rho_plus), ("minus", rho_minus)):
    out = cs(rho)
    reads.append(tr(read * partial_trace_record(out)))
    check("T_population_preserved_"+tag, tr(T*out) == tr(T*rho))
    check("exclusion_preserved_"+tag, tr(E*out) == 0)
    check("nonidentity_"+tag, not equal(out, rho))
check("matched_reads", reads == [sp.Rational(3,4), sp.Rational(1,4)])

# Direct source constructors, unchanged and hash checked; numeric comparison only.
def module(name):
    spec = importlib.util.spec_from_file_location(name, SOURCE/(name+".py"))
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


rd = module("record_dilation")
aa = module("atomic_actualization")
pc = module("predictive_consumer")
v_source = rd.isometry_from_kraus(rd.coordinate_plane_instrument())
v_exact = np.array(V.evalf(), dtype=complex)
check("original_writer_comparison", np.linalg.norm(v_source-v_exact) < 1e-12)
s_source = v_source @ v_source.conj().T
source_kraus = aa.minimal_face_path(s_source, 1.0)
check("original_face_outcome_S", np.linalg.norm(source_kraus[0]-np.array(S,dtype=complex)) < 1e-12)
check("original_face_outcome_complement", np.linalg.norm(source_kraus[1]-np.array(I9-S,dtype=complex)) < 1e-12)
for tag, rho in (("plus",rho_plus),("minus",rho_minus)):
    x = np.array(rho.evalf(),dtype=complex)
    actual = sum(k@x@k.conj().T for k in source_kraus)
    check("original_complete_channel_"+tag, np.linalg.norm(actual-np.array(cs(rho).evalf(),dtype=complex)) < 1e-12)

# Latest original P0/P2 route: all outcomes, intact v1.
p0 = Q3-density(Q3[:,0])
p1 = Q3-density((Q3[:,0]+Q3[:,1])/rt2)
p2 = Q3-density(sp.ones(3,1)/sp.sqrt(3))
for i,p in enumerate((p0,p1,p2)):
    check("original_active_projector_"+str(i), np.linalg.norm(pc.active_event_projectors()[i]-np.array(p.evalf(),dtype=complex)) < 1e-12)
intact = density(V[:,1])
retained = sp.kronecker_product(Q3,p0)*intact*sp.kronecker_product(Q3,p0)
check("P0_intact_retention_certain", equal(retained,intact))
branches = [sp.kronecker_product(Q3,p2), sp.kronecker_product(Q3,Q3-p2)]
outcomes = [k*retained*k.H for k in branches]
total = sum(outcomes,sp.zeros(9))
leakage = {name:tr(p*total) for name,p in (("S",S),("T",T),("E",E))}
check("P0P2_all_outcome_leakage", leakage == {"S":sp.Rational(2,3),"T":sp.Rational(1,9),"E":sp.Rational(2,9)})
check("P0P2_positive_E_each_outcome", all(tr(E*x)==sp.Rational(1,9) for x in outcomes))

# A nonunitary product stabilizer: permissible only as an incomplete filter.
B = sp.diag(1,2,3)
A = sp.simplify(R*B.inv()*R.inv())
K = sp.kronecker_product(A,B)
check("product_filter_stabilizes_code", equal(K*V,V))
check("product_filter_determinant", sp.simplify(K.det()) == 1)
hs2 = tr(K.H*K)
check("product_filter_strict_AMGM", hs2 > 9)
check("product_filter_not_TP", not equal(K.H*K,I9))
K0 = K/10
complement_effect = I9-K0.H*K0
check("scaled_filter_is_valid_branch", all(complement_effect[:i,:i].det()>0 for i in range(1,10)))
check("scaled_filter_subnormalized_code", equal(K0*V,V/10))
check("scaled_filter_code_success_probability", tr(K0*intact*K0.H)==sp.Rational(1,100))

# Reject weakening quiet pointwise fixation to support alone.
local_dephasing = [sp.kronecker_product(Q3,density(Q3[:,j])) for j in range(3)]
quiet_superposition = density((V[:,0]+V[:,1])/rt2)
dephased = sum((k*quiet_superposition*k.H for k in local_dephasing),sp.zeros(9))
check("support_only_local_control_TP", equal(sum((k.H*k for k in local_dephasing),sp.zeros(9)),I9))
check("support_only_local_control_stays_S", tr(S*dephased)==1)
check("support_only_local_control_changes_quiet_state", not equal(dephased,quiet_superposition))

# Reject generalization to arbitrary writer codes: orthogonal copy records.
Vcopy = sp.Matrix.hstack(*[ket(j,j) for j in range(3)])
Z = sp.diag(1,-1,1)
Ucopy = sp.kronecker_product(Z,Z)
check("orthogonal_record_control_fixes_copy_code", equal(Ucopy*Vcopy,Vcopy))
copy_probe = density((ket(0,0)+ket(0,1))/rt2)
check("orthogonal_record_control_nonidentity", not equal(Ucopy*copy_probe*Ucopy.H,copy_probe))

# Direct syntactic call-site census of this exact 27-module production subtree.
targets={"minimal_face_path","isometry_from_kraus","active_event_projectors","global_writer"}
calls={name:[] for name in sorted(targets)}
for file in sorted(SOURCE.glob("*.py")):
    parsed=ast.parse(file.read_text())
    for node in ast.walk(parsed):
        if isinstance(node,ast.Call):
            name = node.func.id if isinstance(node.func,ast.Name) else node.func.attr if isinstance(node.func,ast.Attribute) else None
            if name in targets:
                calls[name].append({"file":file.name,"line":node.lineno,"call":ast.unparse(node)})
check("no_direct_face_caller_in_27_modules", calls["minimal_face_path"] == [])
check("no_direct_stack_caller_in_27_modules", calls["isometry_from_kraus"] == [])
result={
 "status":"PASS",
 "scope":"unnumbered exploratory audit; theorem proved in theorem.md, finite supporting controls only",
 "native_binding":"NOT_DERIVED",
 "source_commit":manifest["commit"],
 "source_modules_verified":len(manifest["modules"]),
 "checks_passed":len(CHECKS),
 "quiet_matrix_units":9,
 "Q_matrix_units":36,
 "candidate":"minimal_face_path(V@V.conj().T,1) with both outcomes",
 "matched_readouts":[str(x) for x in reads],
 "P0P2_all_outcome_populations":{k:str(v) for k,v in leakage.items()},
 "product_stabilizer_hilbert_schmidt_squared":str(hs2),
 "direct_calls":calls,
 "limitations":["Candidate caller is new audit code, not inherited.", "Quiet family is the whole coherent image of V.", "Separable theorem has the same full 9D input/output domain.", "No shared entangled resource, quantum communication or postselection is included in SEP scope.", "No physical occurrence, factor binding or receiver availability derived."]
}
(ROOT/"RESULT.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
print(json.dumps(result,indent=2,sort_keys=True))

