#!/usr/bin/env python3
"""Independent exact verifier for the prospectively frozen native-capacity audit.

No archived or production scientific constructor is imported. All operators are
built from exact matrix units, rational coefficients, and positive radicals.
"""
from __future__ import annotations

import argparse
import copy
import itertools
import json
from pathlib import Path
import sys

if sys.flags.optimize:
    raise SystemExit("REJECT: optimized Python execution disables the contracted assurance mode")

import sympy as sp

CONTRACT_SHA = "54c7ba9a2625bd777fab1276873f14114834a2a5"
SOURCE_SHA = "33710b92f7d89e6bdc73c31d49f0fe50c6010c38"
R = sp.Rational
I3 = sp.eye(3)
I9 = sp.eye(9)
I27 = sp.eye(27)
G_VALUES = [("0", sp.Integer(0)), ("1/2", R(1, 2)), ("1", sp.Integer(1))]
PERMS = list(itertools.permutations(range(3)))
QUIET_PAIRS = [(i, j) for i in range(3) for j in range(3) if i != j]
QUIET_IDS = [f"quiet/{i}{j}:{k}{l}" for i, j in QUIET_PAIRS for k, l in QUIET_PAIRS]
BUILDER_NAMES = ["J:g=0", "J:g=1/2", "J:g=1", "Q", "I", "halfI"]


def ket(n: int, index: int) -> sp.Matrix:
    v = sp.zeros(n, 1)
    v[index, 0] = 1
    return v


def outer(x: sp.Matrix, y: sp.Matrix | None = None) -> sp.Matrix:
    return x * (x if y is None else y).H


def add(matrices, n: int) -> sp.Matrix:
    return sum(matrices, sp.zeros(n))


def simplify(x):
    return sp.simplify(x)


def is_zero(x) -> bool:
    if isinstance(x, sp.MatrixBase):
        return all(v == 0 or simplify(v) == 0 for v in x)
    return x == 0 or simplify(x) == 0


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def equal(x, y, label: str) -> None:
    require(is_zero(x - y), label)


def rate(P: sp.Matrix, rho: sp.Matrix) -> sp.Expr:
    return simplify(sp.trace(P * rho))


def channel(blocks, rho: sp.Matrix) -> sp.Matrix:
    return sum((x * rho * x.H for x in blocks), sp.zeros(rho.rows))


def positive_root_gate(D: sp.Matrix, H: sp.Matrix, label: str) -> None:
    equal(D.H, D, label + "/hermitian")
    equal(D * D, H, label + "/square")
    require(all(v.is_nonnegative is True for v in D.eigenvals()), label + "/positive")


def permutation_matrix(perm, factors: int) -> sp.Matrix:
    n = 3**factors
    P = sp.zeros(n)
    for tup in itertools.product(range(3), repeat=factors):
        before = sum(v * 3 ** (factors - 1 - j) for j, v in enumerate(tup))
        after = sum(perm[v] * 3 ** (factors - 1 - j) for j, v in enumerate(tup))
        P[after, before] = 1
    return P


def trace_D(rho: sp.Matrix) -> sp.Matrix:
    return sp.Matrix(9, 9, lambda a, b: sum(rho[3*a+d, 3*b+d] for d in range(3)))


def trace_RC(rho: sp.Matrix) -> sp.Matrix:
    return sp.Matrix(3, 3, lambda d, e: sum(rho[3*a+d, 3*a+e] for a in range(9)))


def serial(value):
    if isinstance(value, sp.MatrixBase):
        return [[str(simplify(value[i, j])) for j in range(value.cols)] for i in range(value.rows)]
    if isinstance(value, sp.Basic):
        return str(simplify(value))
    if isinstance(value, dict):
        return {str(k): serial(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [serial(v) for v in value]
    return value


def main(output: Path) -> None:
    m = [ket(9, 4*i) for i in range(3)]
    E = add((outer(x) for x in m), 9)
    Q = I9 - E
    v = [(sum((ket(3, j) for j in range(3) if j != i), sp.zeros(3, 1)) / sp.sqrt(2)) for i in range(3)]
    psi = [sp.kronecker_product(ket(3, i), v[i]) for i in range(3)]
    J = add((outer(psi[i], m[i]) for i in range(3)), 9)
    F = J * J.H
    equal(J.H * J, E, "J initial projection")
    equal(Q * J, J, "J quiet range")
    equal(J * Q, sp.zeros(9), "J quiet kernel")
    equal(F * F, F, "J final projection")

    # Instrument and copy dilation are reconstructed solely from matrix units.
    V = sp.zeros(9, 3)
    for i in range(3):
        Ki = (I3 - outer(ket(3, i))) / sp.sqrt(2)
        for a in range(3):
            for b in range(3):
                V[3*i+a, b] = Ki[a, b]
    equal(V.H * V, I3, "V isometry")
    S = V * V.H
    swap_RC = sp.zeros(9)
    for i, j in itertools.product(range(3), repeat=2):
        swap_RC[3*j+i, 3*i+j] = 1
    match_embed = sp.Matrix.hstack(*m)
    equal(J, swap_RC * V * match_embed.H, "archived-form algebraic J identity")

    W = sp.zeros(27, 9)
    for i, j in itertools.product(range(3), repeat=2):
        W[9*i+3*j+i, 3*i+j] = 1
    equal(W.H * W, I9, "copy comparison isometry")
    equal(trace_D(W * (S / 3) * W.H), Q / 6, "copy comparison reduces to resolved pair")

    Rpair = [sp.kronecker_product(outer(ket(3, i)), I3) for i in range(3)]
    embed0 = sp.Matrix.vstack(I9, sp.zeros(9))
    E18 = sp.diag(E, E)
    Xaux = sp.BlockMatrix([[sp.zeros(9), I9], [I9, sp.zeros(9)]]).as_explicit()
    specifications = []
    for label, g in G_VALUES:
        specifications.append((f"J:g={label}", sp.sqrt(g)*J,
                               Q + sp.sqrt(1-g)*E,
                               I9 + (sp.sqrt(1-g)-1)*F))
    specifications += [("Q", Q, E, E), ("I", I9, sp.zeros(9), sp.zeros(9)),
                       ("halfI", I9/2, sp.sqrt(3)*I9/2, sp.sqrt(3)*I9/2)]
    rows = []
    matrices = {"E": E, "Q": Q, "V": V, "J": J, "F": F, "W": W}
    julia_by_g = {}

    def quiet_checks(blocks, case_id):
        identities = []
        for i, j in QUIET_PAIRS:
            for k, l in QUIET_PAIRS:
                X = outer(ket(9, 3*i+j), ket(9, 3*k+l))
                equal(channel(blocks, X), X, case_id + "/quiet matrix unit")
                identities.append(f"quiet/{i}{j}:{k}{l}")
        require(identities == QUIET_IDS, case_id + "/canonical quiet universe")
        return identities

    def metrics(blocks, case_id):
        result = {"r": rate(Q, channel(blocks, E/3)),
                  "a": rate(E, channel(blocks, Q/6)),
                  "b": simplify(sp.trace(blocks[1] * (Q/6) * blocks[1].H)),
                  "matched_r": [rate(Q, channel(blocks, outer(x))) for x in m],
                  "quiet_matrix_unit_ids": quiet_checks(blocks, case_id)}
        return result

    for name, M, D, Ds in specifications:
        positive_root_gate(D, I9-M.H*M, name + "/D")
        positive_root_gate(Ds, I9-M*M.H, name + "/Dstar")
        U = sp.BlockMatrix([[M, Ds], [D, -M.H]]).as_explicit()
        equal(U.H * U, sp.eye(18), name + "/Julia unitary")
        for Ri in Rpair:
            lifted = sp.diag(Ri, Ri)
            equal(U*lifted, lifted*U, name + "/Julia pointer commutator")
        row = {"type": "julia", "id": "julia/" + name, "status": "accepted"}
        row.update(metrics((U[:9, :9], U[9:, :9]), row["id"]))
        row["full_quiet_vectors_fixed"] = is_zero(U * embed0 * Q - embed0 * Q)
        if name.startswith("J:g="):
            label = name[4:]
            g = dict(G_VALUES)[label]
            twice = U * U * embed0
            row["second_use_match"] = simplify(sp.trace(E18 * twice * (Q/6) * twice.H))
            equal(row["second_use_match"], g/2, name + "/second use")
            julia_by_g[label] = U
            Uout = Xaux * U
            equal(Uout * embed0 * Q, embed0 * Q, name + "/supplied swap full quiet fixation")
            require(not is_zero(Uout-U), name + "/swap is extra operation")
            require(not is_zero(Uout-Xaux*U*Xaux), name + "/swap is not simultaneous relabeling")
            swaprow = {"type": "output_swap", "id": "output_swap/g="+label, "status": "accepted"}
            swaprow.update(metrics((Uout[:9, :9], Uout[9:, :9]), swaprow["id"]))
            rows.append(swaprow)
        rows.append(row)
        matrices["julia/" + name] = U

        # Independent tail_slots=1 blocks, ordered L1,H,R1.
        Z = sp.zeros(9)
        C = sp.BlockMatrix([[Z, D, -M.H], [Z, M, Ds], [I9, Z, Z]]).as_explicit()
        equal(C.H*C, I27, name + "/shift unitary")
        for Ri in Rpair:
            lifted = sp.diag(Ri, Ri, Ri)
            equal(C*lifted, lifted*C, name + "/shift pointer commutator")
        cblocks = (C[9:18, 9:18], C[:9, 9:18])
        equal(cblocks[0], M, name + "/shift carrier block")
        equal(cblocks[1], D, name + "/shift first exit block")
        equal(C[18:, 9:18], Z, name + "/shift unpopulated other block")
        shiftrow = {"type": "shift_first", "id": "shift_first/"+name, "status": "accepted"}
        shiftrow.update(metrics(cblocks, shiftrow["id"]))
        rows.append(shiftrow)
        matrices["shift_first/" + name] = C

        commonrow = {"type": "common_transport", "id": "common_transport/"+name}
        if M.det() == 0:
            commonrow.update({"status": "rejected", "reason": "operator must be invertible"})
        else:
            # The two allowed invertible cases have exactly identity polar transport.
            require(name in ("I", "halfI"), name + "/frozen invertible domain")
            polar = I9
            positive = M
            equal(polar*positive, M, name + "/polar identity")
            equal(positive.H, positive, name + "/positive polar part")
            commonrow["status"] = "accepted"
            commonrow.update(metrics((M, polar*D), commonrow["id"]))
        rows.append(commonrow)

    # Conditional retained outcome copy, with order R,C,D.
    ai = [ket(27, 13*i) for i in range(3)]
    fi = [sp.kronecker_product(ket(3, i), v[i], v[i]) for i in range(3)]
    A = add((outer(x) for x in ai), 27)
    K = W * Q * W.H
    L = add((outer(fi[i], ai[i]) for i in range(3)), 27)
    FD = L*L.H
    Ecopy, Qcopy = sp.kronecker_product(E, I3), sp.kronecker_product(Q, I3)
    equal(K*K, K, "K projection")
    equal(sp.trace(K), 6, "K rank")
    equal(L.H*L, A, "copy initial projection")
    equal(FD*FD, FD, "copy final projection")
    equal(K*L, sp.zeros(27), "copy target outside old quiet support")
    equal(K*A, sp.zeros(27), "copy matches outside old quiet support")
    equal(trace_D(A/3), E/3, "correlated matched pair marginal")
    equal(trace_D(K/6), Q/6, "correlated quiet pair marginal")
    equal(trace_RC(A/3), I3/3, "matched copy marginal")
    equal(trace_RC(K/6), I3/3, "quiet copy marginal")
    prod_m = sp.kronecker_product(E/3, I3/3)
    prod_q = sp.kronecker_product(Q/6, I3/3)
    require(not is_zero(prod_m-A/3), "same marginal does not mean independent match")
    require(not is_zero(prod_q-K/6), "same marginal does not mean independent quiet")
    copy_by_g = {}
    for label, g in G_VALUES:
        U = I27 + (sp.sqrt(1-g)-1)*(A+FD) + sp.sqrt(g)*(L-L.H)
        equal(U.H*U, I27, label + "/copy unitary")
        equal(U*K, K, label + "/full correlated quiet fixation")
        matched_r, Dloss, Rsurvival = [], [], []
        for i, x in enumerate(ai):
            Ri = sp.kronecker_product(outer(ket(3, i)), I3, I3)
            Di = sp.kronecker_product(I3, I3, outer(ket(3, i)))
            equal(U*Ri, Ri*U, label + "/copy R commutator")
            equal(Qcopy*Ri*Di, K*Ri*Di, label + "/label-cost subprojection")
            out = U*outer(x)*U.H
            matched_r.append(rate(Qcopy, out))
            Dloss.append(1-rate(Di, out))
            Rsurvival.append(rate(Ri, out))
            equal(matched_r[-1], g, label + "/individual repair")
            equal(Dloss[-1], g, label + "/individual copied-label loss")
            equal(Rsurvival[-1], 1, label + "/individual original-label survival")
            if g == 1:
                equal(U*x, fi[i], "full strength first copy use")
                equal(U*U*x, -x, "full strength copy reuse reverses repair")
        row = {"type": "retained_copy", "id": "retained_copy/g="+label, "status": "accepted",
               "r": rate(Qcopy, U*(A/3)*U.H), "a": rate(Ecopy, U*(K/6)*U.H),
               "matched_r": matched_r, "copied_D_label_loss": Dloss,
               "original_R_label_survival": Rsurvival, "quiet_support_fixed": True}
        rows.append(row)
        rows.append({"type": "product_copy", "id": "product_copy/g="+label, "status": "accepted",
                     "r": rate(Qcopy, U*prod_m*U.H), "a": rate(Ecopy, U*prod_q*U.H)})
        copy_by_g[label] = U
        matrices["retained_copy/g="+label] = U
    matrices.update({"A": A, "K": K, "L": L, "F_D": FD})

    for model, operators in [("julia", julia_by_g), ("retained_copy", copy_by_g)]:
        for label, g in G_VALUES:
            for perm in PERMS:
                perm_id = "".join(map(str, perm))
                P = permutation_matrix(perm, 2 if model == "julia" else 3)
                if model == "julia":
                    P = sp.diag(P, P)
                equal(P*operators[label], operators[label]*P, model + "/covariance/"+label+"/"+perm_id)
                rows.append({"type": "symmetry", "id": f"symmetry/{model}/g={label}/{perm_id}",
                             "status": "accepted", "residual": sp.Integer(0)})

    canonical_ids = [f"{family}/{name}" for family in ["julia", "shift_first", "common_transport"] for name in BUILDER_NAMES]
    canonical_ids += [f"{family}/g={label}" for family in ["retained_copy", "product_copy", "output_swap"] for label, _ in G_VALUES]
    canonical_ids += [f"symmetry/{model}/g={label}/"+"".join(map(str, perm))
                      for model in ["julia", "retained_copy"] for label, _ in G_VALUES for perm in PERMS]
    expected = {}
    for family in ["julia", "shift_first", "common_transport"]:
        for name in BUILDER_NAMES:
            case_id = family + "/" + name
            if family == "common_transport" and name not in ("I", "halfI"):
                expected[case_id] = {"status": "rejected"}
                continue
            if name.startswith("J:g="):
                g = dict(G_VALUES)[name[4:]]
                exp = {"r": g, "a": 0, "b": 1}
                if family == "julia":
                    exp["second_use_match"] = g/2
            else:
                exp = {"r": 0, "a": 0, "b": R(3, 4) if name == "halfI" else 0}
            expected[case_id] = dict(exp, status="accepted")
    for label, g in G_VALUES:
        expected["retained_copy/g="+label] = {"status": "accepted", "r": g, "a": 0}
        expected["product_copy/g="+label] = {"status": "accepted", "r": g/3, "a": g/6}
        expected["output_swap/g="+label] = {"status": "accepted", "r": g, "a": 0, "b": 0}
    for case_id in canonical_ids:
        if case_id.startswith("symmetry/"):
            expected[case_id] = {"status": "accepted", "residual": 0}

    def validate(candidate_rows):
        ids = [row["id"] for row in candidate_rows]
        if len(ids) != len(canonical_ids) or len(set(ids)) != len(ids) or set(ids) != set(canonical_ids):
            raise ValueError("canonical case identity mismatch")
        for row in candidate_rows:
            exp = expected[row["id"]]
            for key, value in exp.items():
                if key not in row or (row[key] != value if isinstance(value, str) else not is_zero(row[key]-value)):
                    raise ValueError("wrong value: " + row["id"] + "/" + key)
            if row["id"].startswith(("julia/", "shift_first/")):
                qids = row.get("quiet_matrix_unit_ids", [])
                if qids != QUIET_IDS:
                    raise ValueError("quiet matrix-unit identity mismatch")

    validate(rows)
    reject = {}
    def rejected(label, candidate):
        try:
            validate(candidate)
        except ValueError:
            reject[label] = True
        else:
            raise AssertionError("rejecting control accepted: " + label)

    rejected("missing_case", rows[:-1])
    rejected("duplicated_case", rows + [copy.deepcopy(rows[0])])
    bad = copy.deepcopy(rows); bad[0]["id"] = "output_swap/g=unexpected"
    rejected("substituted_case", bad)
    bad = copy.deepcopy(rows); bad[0]["r"] += 1
    rejected("wrong_value", bad)
    index = next(i for i, row in enumerate(rows) if row["id"] == "julia/J:g=0")
    bad = copy.deepcopy(rows); bad[index]["quiet_matrix_unit_ids"] = QUIET_IDS[:-1]
    rejected("missing_quiet_unit", bad)
    bad = copy.deepcopy(rows); bad[index]["quiet_matrix_unit_ids"] = QUIET_IDS + [QUIET_IDS[0]]
    rejected("duplicated_quiet_unit", bad)
    bad = copy.deepcopy(rows); bad[index]["quiet_matrix_unit_ids"][0] = "quiet/00:00"
    rejected("substituted_quiet_unit", bad)
    lookup = {row["id"]: row for row in rows}
    require(lookup["julia/J:g=0"]["full_quiet_vectors_fixed"] is False, "zero repair is not global idleness")
    require(lookup["julia/Q"]["r"] == 0, "flagging is not repair")
    equal(rate(sp.diag(sp.zeros(9), I9), julia_by_g["0"]*embed0*(E/3)*embed0.H*julia_by_g["0"].H), 1, "zero-contraction sector swap")
    require(lookup["retained_copy/g=1"]["copied_D_label_loss"] == [1, 1, 1], "copied label is consumed")
    require(lookup["product_copy/g=1"]["a"] == R(1, 6), "product baseline is not correlated")
    reject.update({"reduced_identity_is_not_global_idle": True,
                   "flagging_is_not_repair": True,
                   "equal_marginal_is_not_independence": True,
                   "copy_label_is_not_preserved": True,
                   "output_swap_is_additional_operation": True,
                   "singular_common_transport_is_rejected": True})

    order = {case_id: i for i, case_id in enumerate(canonical_ids)}
    rows.sort(key=lambda row: order[row["id"]])
    result = {"status": "PASS_SCOPED_EXACT_AUDIT", "contract_sha": CONTRACT_SHA,
              "scientific_source_sha": SOURCE_SHA,
              "method": "Independent exact matrix units/radicals; no archived or production constructors imported",
              "environment": {"python": sys.version.split()[0], "sympy": sp.__version__},
              "native_capacity_production": "NOT_DERIVED", "receiver_access": "NOT_DERIVED", "native_initiation": "NOT_DERIVED",
              "canonical_case_ids": canonical_ids, "quiet_matrix_unit_ids": QUIET_IDS,
              "rows": rows, "operators": matrices, "rejecting_controls": reject,
              "reuse": {"julia_quiet_second_use": {label: g/2 for label, g in G_VALUES},
                        "full_strength_copy_second_use": "-a_i for each i"}}
    output.write_text(json.dumps(serial(result), indent=2) + "\n")
    print("PASS_SCOPED_EXACT_AUDIT")
    print(f"Canonical cases: {len(rows)}; Julia/shift quiet matrix units: {12*len(QUIET_IDS)}")
    print("All six Julia, six first-shift, six common-transport, nine resource/swap and 36 covariance identities passed.")
    print("Retained-copy, same-marginal product, supplied output swap, source-family and reuse distinctions verified exactly.")
    print("Expected coverage and semantic rejecting controls passed; native production/access/initiation NOT_DERIVED.")
    print(str(output))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("exact_results.json"))
    main(parser.parse_args().output)
