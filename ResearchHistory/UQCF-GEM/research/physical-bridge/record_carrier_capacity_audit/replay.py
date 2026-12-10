#!/usr/bin/env python3
"""Source-pinned, finite carrier-record capacity audit. No initiation claim."""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import itertools
import json
import platform
import subprocess
import sys
from pathlib import Path

if not __debug__:
    raise SystemExit("This scientific audit rejects Python -O.")

import numpy as np

SOURCE_SHA = "33710b92f7d89e6bdc73c31d49f0fe50c6010c38"
CONTRACT_SHA = "76d6eea3e2a6a0ae7e77bea82f7b576248e4adf5"
SOURCE_BLOB = "2b722dc944b0c36361265fcdc6e37bc2d841067b"
TOL = 2e-12


def git_blob(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def validate_source(data: bytes) -> None:
    if git_blob(data) != SOURCE_BLOB:
        raise ValueError("Pinned source blob identity mismatch")


def adj(x):
    return x.conj().T


def outer(x):
    return np.outer(x, x.conj())


def tr(x):
    value = np.trace(x)
    if abs(value.imag) > TOL:
        raise AssertionError("Unexpected imaginary trace")
    return float(value.real)


def pack(x):
    a = np.asarray(x)
    if np.max(abs(a.imag), initial=0.0) < TOL:
        return a.real.tolist()
    return {"real": a.real.tolist(), "imag": a.imag.tolist()}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-dir", type=Path, default=Path(__file__).resolve().parent.parent / "genesis_covariant_actualization")
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("results.json"))
    args = parser.parse_args()
    path = args.source_dir / "record_dilation.py"
    source_bytes = path.read_bytes()
    validate_source(source_bytes)
    spec = importlib.util.spec_from_file_location("capacity_archived_record", path)
    archived = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(archived)

    residuals = {}

    def close(name, x, y):
        error = float(np.max(np.abs(np.asarray(x) - np.asarray(y)), initial=0.0))
        residuals[name] = error
        if error > TOL:
            raise AssertionError(f"{name}: residual {error}")

    I3, I9, I18 = np.eye(3), np.eye(9), np.eye(18)
    K = archived.coordinate_plane_instrument()
    V = archived.isometry_from_kraus(K)
    labels = archived.record_projectors(3)
    R = [np.kron(z, I3) for z in labels]
    m, phi, t, psi, omega = [], [], [], [], []
    for i, e in enumerate(I3):
        f, h = I3[(i + 1) % 3], I3[(i + 2) % 3]
        m.append(np.kron(e, e))
        phi.append(np.kron((f + h) / np.sqrt(2), e))
        t.append(np.kron((f - h) / np.sqrt(2), e))
        psi.append(np.kron(e, (f + h) / np.sqrt(2)))
        omega.append(np.kron(e, (f - h) / np.sqrt(2)))
    E = sum(outer(v) for v in m)
    Q = I9 - E
    S = V @ adj(V)
    T = Q - S
    J = sum(np.outer(v, w.conj()) for v, w in zip(psi, m))
    close("archive_isometry", adj(V) @ V, I3)
    close("archive_columns", V, np.column_stack(phi))
    close("excluded_subspace", E @ V, 0)
    close("unused_quiet_space", T, sum(outer(v) for v in t))
    for name, P, rank in [("match", E, 3), ("quiet", Q, 6), ("coherent", S, 3), ("unused", T, 3)]:
        close(name + "_projector", P @ P, P)
        close(name + "_rank", tr(P), rank)
    resolved = sum(np.kron(z, k @ (I3 / 3) @ adj(k)) for z, k in zip(labels, K))
    close("resolved_from_actual_branches", resolved, Q / 6)
    close("pointer_dephased_source", sum(r @ (S / 3) @ r for r in R), resolved)
    close("directed_isometry_domain", adj(J) @ J, E)
    close("directed_isometry_range", Q @ J, J)

    def apply(ks, state):
        return sum((k @ state @ adj(k) for k in ks), np.zeros_like(state, dtype=complex))

    def rates(ks):
        return tr(Q @ apply(ks, E / 3)), tr(E @ apply(ks, Q / 6))

    coherent = I9 - sum(outer(m[i] - t[(i + 1) % 3]) for i in range(3))
    weak = sum(np.outer(psi[i], m[i]) + np.outer(omega[i], phi[i]) + np.outer(m[i], t[i]) for i in range(3))
    close("coherent_control_unitary", adj(coherent) @ coherent, I9)
    close("coherent_source_fixed", coherent @ S, S)
    close("coherent_control_rates", rates([coherent]), [1, 0.5])
    coherent_cases = []
    weak_cases = []
    for i in range(3):
        slack = 0.5 * T - T @ R[i] @ T
        if np.linalg.eigvalsh(slack).min() < -TOL:
            raise AssertionError("Coherent label-loss PSD bound failed")
        out = coherent @ m[i]
        r, d = tr(Q @ outer(out)), 1 - tr(R[i] @ outer(out))
        close(f"coherent_match_{i}", [r, d], [1, 0.5])
        coherent_cases.append({"label": i, "repair": r, "label_loss": d})
        out = weak @ m[i]
        r, d = tr(Q @ outer(out)), 1 - tr(R[i] @ outer(out))
        close(f"weak_match_{i}", [r, d], [1, 0])
        weak_cases.append({"label": i, "repair": r, "label_loss": d})
    close("weak_unitary", adj(weak) @ weak, I9)
    close("weak_initial_quiet", E @ weak @ S, 0)
    weak_changed_norm = float(np.linalg.norm(weak @ S @ adj(weak) - S))
    weak_record_commutators = [float(np.linalg.norm(weak @ r - r @ weak)) for r in R]
    if weak_changed_norm <= TOL or min(weak_record_commutators) <= TOL:
        raise AssertionError("Weak quietness falsely satisfied stronger preservation")
    weak_second = tr(E @ weak @ weak @ (S / 3) @ adj(weak) @ adj(weak))
    close("weak_second_use_violation", weak_second, 0.5)

    strengths = [0.0, 0.5, 1.0]
    biases = [0.5, 0.75, 0.9, 1.0]
    open_cases = []
    ancilla_cases = []
    permutations = list(itertools.permutations(range(3)))
    covariance_cases = []
    raising = np.array([[0., 0.], [1., 0.]])
    A = np.kron(J, raising)
    M, N = adj(A) @ A, A @ adj(A)
    close("rotation_orthogonal_planes", M @ N, 0)
    reused = []
    for g in strengths:
        k0, k1 = Q + np.sqrt(1 - g) * E, np.sqrt(g) * J
        ks = [k0, k1]
        close(f"open_TP_{g}", sum(adj(k) @ k for k in ks), I9)
        close(f"open_quiet_k0_{g}", k0 @ Q, Q)
        close(f"open_quiet_k1_{g}", k1 @ Q, 0)
        r, a = rates(ks)
        image_identity = apply(ks, I9)
        defect = float(np.linalg.norm(image_identity - I9))
        close(f"open_rates_{g}", [r, a], [g, 0])
        close(f"general_balance_{g}", 3 * r - 6 * a, 3 - tr(E @ image_identity))
        if g > 0 and defect <= TOL:
            raise AssertionError("Nontrivial directed channel incorrectly unital")
        for i, rr in enumerate(R):
            close(f"open_record_k0_{g}_{i}", k0 @ rr, rr @ k0)
            close(f"open_record_k1_{g}_{i}", k1 @ rr, rr @ k1)
        open_cases.append({"strength": g, "repair": r, "quiet_entry": a, "unital_defect": defect})

        u = I18 + (np.sqrt(1 - g) - 1) * (M + N) + np.sqrt(g) * (A - adj(A))
        close(f"ancillary_unitary_{g}", adj(u) @ u, I18)
        blank_embedding = np.kron(I9, np.array([[1.], [0.]]))
        close(f"blank_quiet_fixed_{g}", u @ blank_embedding @ Q, blank_embedding @ Q)
        # Compare Kraus amplitudes for the reduced pure-blank channel.
        for b, k in enumerate(ks):
            read = np.kron(I9, np.eye(2)[b:b + 1])
            close(f"pure_reduced_kraus_{g}_{b}", read @ u @ blank_embedding, k)
        for i, rr in enumerate(R):
            r18 = np.kron(rr, np.eye(2))
            close(f"ancillary_record_{g}_{i}", u @ r18, r18 @ u)
        for perm in permutations:
            pmat = I3[:, perm]
            w9 = np.kron(pmat, pmat)
            w18 = np.kron(w9, np.eye(2))
            close(f"J_covariance_{perm}", w9 @ J, J @ w9)
            close(f"ancillary_covariance_{g}_{perm}", u @ w18, w18 @ u)
            covariance_cases.append({"strength": g, "permutation": list(perm)})
        for p in biases:
            tau = np.diag([p, 1 - p])
            match = u @ np.kron(E / 3, tau) @ adj(u)
            quiet = u @ np.kron(Q / 6, tau) @ adj(u)
            rr = tr(np.kron(Q, np.eye(2)) @ match)
            aa = tr(np.kron(E, np.eye(2)) @ quiet)
            close(f"ancillary_rates_{p}_{g}", [rr, aa], [p * g, (1 - p) * g / 2])
            if p < 1:
                close(f"full_rank_bound_saturation_{p}_{g}", rr, 2 * p * aa / (1 - p))
            ancilla_cases.append({"bias": p, "strength": g, "repair": rr, "quiet_entry": aa, "full_rank": p < 1})
        if g == 1:
            for i, mi in enumerate(m):
                initial = np.kron(mi, np.array([1., 0.]))
                once, twice = u @ initial, u @ u @ initial
                occupied = tr(np.kron(I9, np.diag([0., 1.])) @ outer(once))
                back = tr(np.kron(E, np.diag([1., 0.])) @ outer(twice))
                close(f"used_blank_{i}", [occupied, back], [1, 1])
                reused.append({"label": i, "ancilla_one_after_first": occupied, "match_and_blank_after_second": back})

    # Rejecting controls: each tests a concrete premise whose removal changes the answer.
    rejected = {}
    try:
        validate_source(source_bytes + b"\n")
    except ValueError:
        rejected["modified_source"] = True
    else:
        raise AssertionError("Corrupted source identity was accepted")
    rejected["coherent_equals_resolved"] = bool(np.linalg.norm(S / 3 - Q / 6) > TOL)
    rejected["weak_means_unchanged"] = weak_changed_norm > TOL
    rejected["weak_means_permanent_quiet"] = weak_second > TOL
    rejected["open_control_is_unital"] = open_cases[-1]["unital_defect"] > TOL
    rejected["full_rank_blank_is_clean"] = next(c for c in ancilla_cases if c["bias"] == 0.9 and c["strength"] == 1)["quiet_entry"] > TOL
    optimized = subprocess.run([sys.executable, "-O", str(Path(__file__).resolve())], capture_output=True, text=True)
    rejected["python_optimized"] = optimized.returncode != 0 and "rejects Python -O" in optimized.stderr
    if not all(rejected.values()):
        raise AssertionError(f"Rejecting control failure: {rejected}")

    expected_keys = {(p, g) for p in biases for g in strengths}
    if {(c["bias"], c["strength"]) for c in ancilla_cases} != expected_keys or len(ancilla_cases) != 12:
        raise AssertionError("Frozen ancillary case coverage mismatch")
    report = {
        "status": "PASS_SCOPED_AUDIT", "native_initiation": "NOT_DERIVED",
        "scientific_source_sha": SOURCE_SHA, "contract_sha": CONTRACT_SHA,
        "source_blob": git_blob(source_bytes), "source_sha256": hashlib.sha256(source_bytes).hexdigest(),
        "environment": {"python": platform.python_version(), "numpy": np.__version__},
        "dimensions": {"existing_pair": 9, "match": 3, "resolved_quiet": 6, "coherent_quiet": 3, "unused_coherent_quiet": 3, "pair_plus_qubit": 18},
        "operators": {"E": pack(E), "Q": pack(Q), "S": pack(S), "T": pack(T), "J": pack(J), "U_coherent": pack(coherent), "U_weak": pack(weak)},
        "coherent_cases": coherent_cases, "weak_cases": weak_cases,
        "weak_source_change_norm": weak_changed_norm, "weak_record_commutators": weak_record_commutators,
        "weak_second_use_match": weak_second, "open_channel_cases": open_cases,
        "ancillary_cases": ancilla_cases, "covariance_cases": covariance_cases, "used_blank_cases": reused,
        "rejecting_controls": rejected,
        "optimized_rejection": {"exit_code": optimized.returncode, "message": optimized.stderr.strip()},
        "maximum_residual": max(residuals.values()), "residuals": residuals,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print("Pinned archive source verified:", report["source_blob"])
    print("Coherent stable-source matches:", coherent_cases)
    print("Weak one-use quiet control; second-use match:", weak_second)
    print("Open-channel controls:", open_cases)
    print("Independent ancillary cases:", len(ancilla_cases), "permutation controls:", len(covariance_cases))
    print("All rejecting controls passed:", rejected)
    print("Maximum numerical residual:", report["maximum_residual"])
    print("PASS_SCOPED_AUDIT; native initiation NOT_DERIVED")


if __name__ == "__main__":
    main()
