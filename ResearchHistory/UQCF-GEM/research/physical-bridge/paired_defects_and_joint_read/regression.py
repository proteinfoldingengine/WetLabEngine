"""Compare historical and candidate finite dilations under the prospective contract."""

from __future__ import annotations

import sys
if not __debug__:
    raise SystemExit("Reject optimized Python before scientific execution")

import argparse
import copy
import hashlib
import importlib.util
import itertools
import json
from pathlib import Path
import platform
import subprocess

import mpmath
import numpy as np

if __package__:
    from .candidate import julia_recurrence as new_julia, shift_history as new_shift
    from .candidate.paired_defects import _nonnegative_gap
    from .candidate.structured import declared_exclusion_dilations
else:
    from candidate import julia_recurrence as new_julia, shift_history as new_shift
    from candidate.paired_defects import _nonnegative_gap
    from candidate.structured import declared_exclusion_dilations

ROOT = Path(__file__).resolve().parent
SOURCE_SHA = "33710b92f7d89e6bdc73c31d49f0fe50c6010c38"
CONTRACT_SHA = "2e2bfd2d1498325b8b0ec17c43a41fe25d26f2ef"
BLOBS = {
    "record_dilation.py": "2b722dc944b0c36361265fcdc6e37bc2d841067b",
    "julia_recurrence.py": "77aad0be9d03cfa8e6284a7ded3904852e60922d",
    "shift_history.py": "f18caabac70571a0b8d410c96c0daccccd78b5ae",
}
TOL = 2e-12
PRIOR_OP_TOL = 1e-7
G = {"J:g=0": 0., "J:g=1/4": .25, "J:g=1/2": .5, "J:g=3/4": .75,
     "J:g=1-2^-52": 1. - 2.**-52, "J:g=1": 1.}
LABELS = [*G, "Q", "I", "halfI", "closure"]
METHODS = ["archived", "numpy", "mp80", "structured"]
IDS = [method + "/" + label for method in METHODS
       for label in (G if method == "structured" else LABELS)]
P = tuple(itertools.permutations(range(3)))
OFF = tuple((i, j) for i in range(3) for j in range(3) if i != j)
Q_IDS = [f"quiet/{i}{j}:{k}{l}" for i, j in OFF for k, l in OFF]


def source_identity(name, data):
    digest = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    if digest != BLOBS[name]:
        raise ValueError(f"source identity mismatch for {name}")


def archived_module(path, name):
    source = (path / name).read_bytes()
    source_identity(name, source)
    spec = importlib.util.spec_from_file_location("archived_" + name[:-3], path / name)
    module = importlib.util.module_from_spec(spec)
    exec(compile(source, str(path / name), "exec"), module.__dict__)
    return module


def analytic_reference(label):
    """Build the analytic reference independently of archive and SVD implementations."""
    n = 2 if label == "closure" else 9
    I = np.eye(n)
    if label in G:
        g = G[label]
        M = np.zeros((9, 9))
        T = np.zeros((9, 9))
        E = np.zeros((9, 9))
        for i in range(3):
            idx = [3*i+j for j in range(3) if j != i]
            E[4*i, 4*i] = 1.
            T[np.ix_(idx, idx)] = .5
            M[idx, 4*i] = np.sqrt(g / 2)
        D = (I-E) + np.sqrt(1-g) * E
        Dstar = (I-T) + np.sqrt(1-g) * T
    elif label == "closure":
        M = np.array([[.5, -1/3], [0, 2/3]])
        X = np.array([[3/4, 1/6], [1/6, 4/9]])
        Y = np.array([[23/36, 2/9], [2/9, 5/9]])
        determinant_root = np.sqrt(11)/6
        scale = np.sqrt(43/36 + 2 * determinant_root)
        D = (X + determinant_root * I) / scale
        Dstar = (Y + determinant_root * I) / scale
    elif label == "Q":
        D = Dstar = np.diag([1, 0, 0, 0, 1, 0, 0, 0, 1])
        M = I-D
    elif label == "I":
        M = I
        D = Dstar = np.zeros_like(I)
    elif label == "halfI":
        M = I/2
        D = Dstar = np.sqrt(3)*I/2
    else:
        raise ValueError("unknown reference label")
    U = np.block([[M, Dstar], [D, -M.T]])
    Z = np.zeros_like(I)
    C = np.block([[Z, D, -M.T], [Z, M, Dstar], [I, Z, Z]])
    return U, C


def real_entries(matrix):
    if np.any(np.imag(matrix) != 0) or not np.isfinite(matrix).all():
        raise ValueError("unexpected complex or nonfinite entry in real fixture")
    return np.real(matrix).tolist()


def frobenius(x):
    return float(np.linalg.norm(x))


def trace(x):
    return float(np.trace(x).real)


def check_case(method, label, M, U, C):
    n = M.shape[0]
    assert U.shape == (2*n, 2*n) and C.shape == (3*n, 3*n)
    D = U[n:, :n]
    Dstar = U[:n, n:]
    I = np.eye(n)
    Z = np.zeros_like(I)
    ideal_j, ideal_s = analytic_reference(label)
    row = {"id": method + "/" + label, "M": real_entries(M),
           "D_in": real_entries(D), "D_out": real_entries(Dstar),
           "julia": real_entries(U), "shift": real_entries(C)}
    gate = row["gates"] = {}

    def record(key, difference):
        value = frobenius(difference)
        if not np.isfinite(value) or key in gate:
            raise ValueError("invalid gate " + key)
        gate[key] = value

    for name, matrix in [("julia", U), ("shift", C)]:
        record(name + "/unitarity", matrix.conj().T @ matrix - np.eye(len(matrix)))
        record(name + "/left_unitarity", matrix @ matrix.conj().T - np.eye(len(matrix)))

    record("julia/input_identity", U[:n, :n]-M)
    record("julia/adjoint", U[n:, n:] + M.conj().T)
    record("shift/first_main", C[n:2*n, n:2*n] - U[:n, :n])
    record("shift/first_exit", C[:n, n:2*n] - D)
    record("shift/unused", C[2*n:, n:2*n])
    record("shift/all_blocks", C-np.block([[Z, D, -M.conj().T],
                                             [Z, M, Dstar], [I, Z, Z]]))
    for tag, d_in, d_out in [("julia", D, Dstar),
                              ("shift", C[:n, n:2*n], C[n:2*n, 2*n:])]:
        record(tag + "/defect_input", d_in @ d_in - (I-M.conj().T @ M))
        record(tag + "/defect_output", d_out @ d_out - (I-M @ M.conj().T))
        record(tag + "/intertwining", d_out @ M - M @ d_in)
        for suffix, root in [("in", d_in), ("out", d_out)]:
            record(tag + "/hermitian_" + suffix, root-root.conj().T)
            record(tag + "/positive_" + suffix, min(0., np.linalg.eigvalsh(root).min()))

    if n == 9:
        row["rates"] = {}
        E = np.diag([1,0,0,0,1,0,0,0,1])
        Q = I-E
        for name, op, l0, l1, blocks in [
            ("julia", U, U[:9, :9], D, 2),
            ("shift", C, C[9:18, 9:18], C[:9, 9:18], 3),
        ]:
            def channel(X):
                return l0 @ X @ l0.conj().T + l1 @ X @ l1.conj().T

            for i in range(3):
                R = np.kron(np.eye(blocks), np.diag(np.repeat(np.eye(3)[i], 3)))
                record(f"{name}/pointer/{i}", R@op - op@R)
            for perm in P:
                p = np.eye(3)[:, list(perm)]
                lifted = np.kron(np.eye(blocks), np.kron(p,p))
                record(name + "/perm/" + "".join(map(str, perm)), lifted@op - op@lifted)
            for i,j in OFF:
                for k,l in OFF:
                    X = np.zeros_like(I)
                    X[3*i+j, 3*k+l] = 1.
                    record(f"{name}/quiet/{i}{j}:{k}{l}", channel(X)-X)
            r = trace(Q @ channel(E/3))
            a = trace(E @ channel(Q/6))
            b = trace(l1 @ (Q/6) @ l1.conj().T)
            expected_r = G.get(label, 0.)
            expected_b = 1. if label in G else (.75 if label == "halfI" else 0.)
            record(name + "/r", r-expected_r)
            record(name + "/a", a)
            record(name + "/b", b-expected_b)
            matched_r = []
            for i in range(3):
                m = I[:, 4*i]
                ri = trace(Q @ channel(np.outer(m, m)))
                record(f"{name}/matched/{i}", ri-expected_r)
                matched_r.append(ri)
            row["rates"][name] = {"r":r, "a":a, "b":b, "matched_r":matched_r}
        if label in G:
            initial = np.kron(np.diag([1.,0.]), Q/6)
            twice = U @ U
            match = trace(np.kron(np.eye(2), E) @ twice @ initial @ twice.conj().T)
            row["rates"]["julia"]["second_use_match"] = match
            record("julia/second_use_match", match - G[label]/2)

    row["strict"] = {"julia": frobenius(U-ideal_j), "shift": frobenius(C-ideal_s)}
    row["failed_gates"] = sorted(name for name, value in gate.items() if value > TOL)
    row["passes_gates"] = not row["failed_gates"]
    row["passes_strict"] = max(row["strict"].values()) <= TOL
    row["passes_original"] = max(row["strict"].values()) <= PRIOR_OP_TOL
    return row


def validate(rows):
    ids = [row["id"] for row in rows]
    if sorted(ids) != sorted(IDS) or len(set(ids)) != len(IDS):
        raise ValueError("canonical identity mismatch")
    for row in rows:
        method, label = row["id"].split("/", 1)
        if label != "closure":
            for family in ("julia", "shift"):
                needed = {family + "/" + k for k in Q_IDS}
                actual = {k for k in row["gates"] if k.startswith(family+"/quiet/")}
                if actual != needed:
                    raise ValueError("quiet identities mismatch")
                rate = row["rates"][family]["r"]
                if not np.isfinite(rate) or abs(rate-G.get(label,0.)) > TOL:
                    raise ValueError("wrong rate")
        if row["passes_gates"] != all(v <= TOL for v in row["gates"].values()):
            raise ValueError("inconsistent gate summary")
        if method == "structured" and label not in G:
            raise ValueError("structured comparison used outside its family")


def must_reject(fn, contains=None):
    try:
        fn()
    except (ValueError, TypeError) as exc:
        if contains is not None and contains not in str(exc):
            raise AssertionError(str(exc)) from exc
        return True
    raise AssertionError("negative control unexpectedly accepted")


def summarize(rows):
    summary = {}
    for method in METHODS:
        selected = [r for r in rows if r["id"].startswith(method + "/")]
        summary[method] = {
            "count": len(selected),
            "gate_failures": [r["id"] for r in selected if not r["passes_gates"]],
            "strict_failures": [r["id"] for r in selected if not r["passes_strict"]],
            "prior_operator_failures": [r["id"] for r in selected if not r["passes_original"]],
            "maximum_gate_residual": max(max(r["gates"].values()) for r in selected),
            "maximum_unitarity": max(r["gates"][family+"/unitarity"] for r in selected
                                      for family in ["julia", "shift"]),
            "maximum_model_error": max(max(r["strict"].values()) for r in selected),
        }
    return summary


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-dir", type=Path, default=ROOT.parent/"genesis_covariant_actualization")
    parser.add_argument("--output", type=Path, default=ROOT/"regression.json")
    args = parser.parse_args()
    record, old_julia, old_shift = [archived_module(args.source_dir, name) for name in BLOBS]
    V = record.isometry_from_kraus(record.coordinate_plane_instrument())
    B = np.eye(9)[:, [0,4,8]]
    swap = np.eye(9).reshape(3,3,9).transpose(1,0,2).reshape(9,9)
    J = swap @ V @ B.T
    cases = {label:np.sqrt(g)*J for label,g in G.items()}
    cases.update(Q=np.eye(9) - B@B.T, I=np.eye(9), halfI=np.eye(9)/2,
                 closure=old_julia.closure_contraction())
    assert np.array_equal(cases["closure"], old_shift.closure_contraction())
    assert np.array_equal(cases["closure"], new_julia.closure_contraction())
    assert np.array_equal(cases["closure"], new_shift.closure_contraction())
    rows = []
    for method in METHODS:
        for label,M in cases.items():
            if method == "structured":
                if label not in G:
                    continue
                U,C = declared_exclusion_dilations(G[label])
            else:
                julia, shift = ((old_julia, old_shift) if method=="archived" else (new_julia, new_shift))
                kwargs = {} if method=="archived" else {"backend":method}
                U = julia.julia_unitary(M, **kwargs)
                C,carrier = shift.finite_cyclic_power_dilation(M, 1, **kwargs)
                assert carrier == 1
            row = check_case(method, label, M, U, C)
            rows.append(row)
            print(row["id"], "worst gate", max(row["gates"].values()),
                  "strict model", max(row["strict"].values()),
                  "failed gates", row["failed_gates"], flush=True)
    validate(rows)
    rejected = {}
    for method in ("archived","numpy","mp80"):
        julia, shift = ((old_julia,old_shift) if method=="archived" else (new_julia,new_shift))
        kwargs = {} if method=="archived" else {"backend":method}
        rejected[method+"/noncontractive_julia"] = must_reject(
            lambda:julia.julia_unitary(2*np.eye(9),**kwargs))
        rejected[method+"/noncontractive_shift"] = must_reject(
            lambda:shift.finite_cyclic_power_dilation(2*np.eye(9),1,**kwargs))
        rejected[method+"/nonsquare_julia"] = must_reject(
            lambda:julia.julia_unitary(np.ones((2,3)),**kwargs),"square")
        rejected[method+"/zero_tail"] = must_reject(
            lambda:shift.finite_cyclic_power_dilation(np.eye(9),0,**kwargs),"tail_slots")
    rejected["source_substitution"] = must_reject(
        lambda:source_identity("record_dilation.py",(args.source_dir/"record_dilation.py").read_bytes()+b" "))
    rejected["structured_requires_explicit_strength"] = must_reject(
        lambda:declared_exclusion_dilations(cases["closure"]))
    rejected["missing_id"] = must_reject(lambda:validate(rows[:-1]))
    rejected["duplicate_id"] = must_reject(lambda:validate(rows+[rows[0]]))
    substituted = copy.deepcopy(rows)
    substituted[-1]["id"] = "structured/closure"
    rejected["substituted_id"] = must_reject(lambda:validate(substituted))
    wrong = copy.deepcopy(rows)
    wrong[0]["rates"]["julia"]["r"] += .5
    rejected["wrong_rate"] = must_reject(lambda:validate(wrong))
    wrong = copy.deepcopy(rows)
    del wrong[0]["gates"]["julia/quiet/01:01"]
    rejected["missing_quiet_id"] = must_reject(lambda:validate(wrong))
    # The endpoint and the representable interior case are different models.
    # A tolerance of 1e-7 alone could fail to catch conflating them.
    before = 1-G["J:g=1-2^-52"]
    assert _nonnegative_gap(before) == before
    def gap_check(x):
        if x != before:
            raise ValueError("positive gap was altered")
    rejected["positive_gap_snapped"] = must_reject(lambda:gap_check(0.))
    near = next(r for r in rows if r["id"]=="structured/J:g=1-2^-52")
    end = next(r for r in rows if r["id"]=="structured/J:g=1")
    def verify_near(matrix):
        if frobenius(np.array(matrix)-analytic_reference("J:g=1-2^-52")[0]) > TOL:
            raise ValueError("declared interior became an endpoint")
    verify_near(near["julia"])
    rejected["interior_replaced_with_endpoint"] = must_reject(lambda:verify_near(end["julia"]))
    negative = subprocess.run([sys.executable,"-O",str(Path(__file__).resolve())],
                              capture_output=True,text=True)
    assert negative.returncode and "Reject optimized" in negative.stderr
    rejected["optimized_python"] = True
    summary = summarize(rows)
    result = {
        "contract_sha":CONTRACT_SHA, "archived_sha":SOURCE_SHA, "archived_blobs":BLOBS,
        "candidate_sha256":{p.name:hashlib.sha256(p.read_bytes()).hexdigest()
                            for p in sorted((ROOT/"candidate").glob("*.py"))},
        "versions":{"python":platform.python_version(),"numpy":np.__version__,
                    "mpmath":mpmath.__version__},
        "thresholds":{"gates":TOL,"strict_matrix":TOL,"prior_matrix":PRIOR_OP_TOL},
        "g_values":G, "canonical_ids":IDS, "rows":rows,
        "summary":summary, "rejections":rejected,
        "status":"COMPARISON_COMPLETE",
        "scope":"Every row carries its own pass or failure. No substitution of model agreement for operator gates.",
    }
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False)+"\n")
    print(json.dumps(summary,indent=2))
    print("All 36 named comparisons collected. Failures retained by individual gate and method.")


if __name__ == "__main__":
    main()
