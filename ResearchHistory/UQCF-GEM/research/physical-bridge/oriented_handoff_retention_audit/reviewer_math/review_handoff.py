"""Independent scoped review of the archived common-transport handoff."""
import argparse
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
import sympy as s

if not __debug__:
    raise RuntimeError("Run without -O; scientific assertion gates must be enabled.")
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--source-dir", type=Path, required=True,
                    help="Directory containing the pinned inherited Python sources")
parser.add_argument("--include-exploratory-random", action="store_true",
                    help="Repeat the 250 exploratory controls (not preregistered)")
parser.add_argument("--output", type=Path)
args = parser.parse_args()
source = args.source_dir.resolve()
expected_blobs = {
    "defect_handoff.py": "c29f3de8ad63371c5e7f3616d2cfabc00993a9ad",
    "closure_descent.py": "b9d4f093c7bf84e2c6f94d9694972adeca1fa070",
    "process_phase.py": "7d5ec2f3a12d03fe5aeb62230a20fb1a2d6bcdcd",
}
for filename, expected in expected_blobs.items():
    data = (source / filename).read_bytes()
    actual = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    if actual != expected:
        raise ValueError(f"Source mismatch: {filename}")
sys.path.insert(0, str(source))
import defect_handoff as h
import closure_descent as c
import process_phase as p

rng = np.random.default_rng(108761)

def unitary(d):
    q, rr = np.linalg.qr(rng.normal(size=(d,d)) + 1j*rng.normal(size=(d,d)))
    phase = np.diag(rr)
    return q @ np.diag(phase/np.abs(phase)).conj()

def full_output(m, rho):
    w = h.handoff_isometry(m)
    return w @ rho @ w.conj().T

def raw_defect_output(m, rho):
    d = h.positive_sqrt(np.eye(len(m)) - m.conj().T@m)
    w = np.vstack((m, d))
    return w@rho@w.conj().T

M = s.Matrix([[s.Rational(1,2),-s.Rational(1,3)],[0,s.Rational(2,3)]])
V = s.Matrix([[7,-2],[2,7]])/s.sqrt(53)
Mp = s.simplify(V*M.T*V.T)
T = M*M.T
assert s.simplify(Mp*Mp.T-T) == s.zeros(2)
assert s.simplify(V.T*V) == s.eye(2)
assert s.simplify(M.T*V - V.T*M) == s.zeros(2)

m = np.array(M, dtype=float)
v = np.array(V, dtype=float)
mp = np.array(Mp, dtype=float)
rho = np.eye(2)/2
out = full_output(m,rho)
outp = full_output(mp,rho)
q = h.record_projector(2)

normals = [np.array([1.,0.,0.]), np.array([1.,1.,0.]), np.array([1.,1.,1.])]
proj = [np.eye(3)-p.projector(n) for n in normals]
u = np.eye(3); u[1:,1:] = v
alt = [proj[0],u@proj[2]@u.T,u@proj[1]@u.T]
b = p.loop_amplitude(*proj)
bp = p.loop_amplitude(*alt)
hol = c.loop_holonomy(proj)
holp = c.loop_holonomy(alt)

errors = []
form_errors = []
equivariance_errors = []
for d in (range(2,7) if args.include_exploratory_random else []):
    for _ in range(50):
        mrand = unitary(d) @ np.diag(rng.uniform(.1,.9,size=d)) @ unitary(d)
        r = unitary(d)
        mright = mrand@r
        a = mrand@mrand.conj().T
        co = h.positive_sqrt(a@ (np.eye(d)-a))
        formula = np.block([[a,co],[co,np.eye(d)-a]])/d
        so = full_output(mrand,np.eye(d)/d)
        errors.append(float(np.linalg.norm(so-full_output(mright,np.eye(d)/d))))
        form_errors.append(float(np.linalg.norm(so-formula)))
        equivariance_errors.append(float(np.linalg.norm(h.handoff_isometry(mright)-h.handoff_isometry(mrand)@r)))

# Rejection control: equal active outputs for a non-isotropic input alone
# does not imply the general theorem's right-unitary condition.
noniso_exact = s.diag(s.Rational(4,5), s.Rational(1,5))
m1_exact = s.eye(2)/3
m2_exact = s.Matrix([[0,-s.Rational(2,3)],[s.Rational(1,6),0]])
assert m1_exact*noniso_exact*m1_exact.T == m2_exact*noniso_exact*m2_exact.T
n1_exact = s.sqrt(8)/3*s.eye(2)
n2_exact = s.Matrix([[0,-s.sqrt(5)/3],[s.sqrt(35)/6,0]])
w1_exact = m1_exact.col_join(n1_exact)
w2_exact = m2_exact.col_join(n2_exact)
noniso_diff = s.simplify(w1_exact*noniso_exact*w1_exact.T - w2_exact*noniso_exact*w2_exact.T)
noniso_gap2 = s.simplify(s.trace(noniso_diff.T*noniso_diff))
noniso = np.array(noniso_exact,dtype=float)
m1 = np.array(m1_exact,dtype=float)
m2 = np.array(m2_exact,dtype=float)
sigma3 = b@b.conj().T / np.trace(b@b.conj().T)
penultimate1 = float(np.trace(proj[2]@sigma3).real)
penultimate2 = float(np.trace(alt[2]@sigma3).real)
assert abs(penultimate1-74/87)<1e-12
assert abs(penultimate2-49/58)<1e-12

result = {
    "review_scope":"Independent symbolic and imported-source checks; not external peer review or a new native mechanism",
    "source_commit":"33710b92f7d89e6bdc73c31d49f0fe50c6010c38",
    "source_git_blobs":expected_blobs,
    "registration_status":"REVIEW/EXPLORATORY: separate from the root's prospectively registered 128-case domain",
    "exact":{
        "alternate_M":str(Mp),
        "shared_T":str(T),
        "product_difference_squared":str(s.simplify(s.trace((Mp-M).T*(Mp-M)))),
        "input_effect_difference_squared":str(s.simplify(s.trace((Mp.T*Mp-M.T*M)**2))),
        "record_weight":"29/72",
        "successor_weight":"43/72",
        "full_state_sector_commutator_squared":"491/2592",
    },
    "source_witness":{
        "native_loop_M_error":float(np.linalg.norm(b[1:,1:]-m)),
        "native_loop_Mprime_error":float(np.linalg.norm(bp[1:,1:]-mp)),
        "full_handoff_output_difference":float(np.linalg.norm(out-outp)),
        "full_state_sector_commutator_squared":float(np.linalg.norm(out@q-q@out)**2),
        "geometric_holonomy_reverse_error":float(np.linalg.norm(holp-hol.conj().T)),
        "raw_positive_defect_writer_difference":float(np.linalg.norm(raw_defect_output(m,rho)-raw_defect_output(mp,rho))),
        "penultimate_retained_overlap_1":penultimate1,
        "penultimate_retained_overlap_2":penultimate2,
        "penultimate_retained_overlap_gap":"1/174 (exploratory; final anchor is identical)",
    },
    "random_controls":{
        "seed":108761,
        "cases":len(errors),
        "dimensions":[2,3,4,5,6],
        "status":"EXPLORATORY_REPLAY" if errors else "NOT_RERUN: original 250 checks were exploratory",
        "maximum_common_handoff_difference":max(errors,default=None),
        "maximum_formula_error":max(form_errors,default=None),
        "maximum_right_unitary_equivariance_error":max(equivariance_errors,default=None),
    },
    "nonisotropic_rejection_control":{
        "rho":str(noniso_exact),
        "M1":str(m1_exact),
        "M2":str(m2_exact),
        "exact_active_output_equal":True,
        "full_difference_squared_exact":str(noniso_gap2),
        "active_output_difference":float(np.linalg.norm(m1@noniso@m1.conj().T-m2@noniso@m2.conj().T)),
        "common_handoff_difference":float(np.linalg.norm(full_output(m1,noniso)-full_output(m2,noniso))),
    },
}
assert result["source_witness"]["full_handoff_output_difference"] < 1e-12
assert result["source_witness"]["raw_positive_defect_writer_difference"] > .01
assert max(errors+form_errors+equivariance_errors,default=0) < 1e-12
assert result["nonisotropic_rejection_control"]["active_output_difference"] < 1e-12
assert result["nonisotropic_rejection_control"]["common_handoff_difference"] > .01
assert abs(result["nonisotropic_rejection_control"]["common_handoff_difference"]**2-float(noniso_gap2))<1e-12
encoded = json.dumps(result,indent=2)+"\n"
if args.output:
    args.output.write_text(encoded)
print(encoded,end="")
