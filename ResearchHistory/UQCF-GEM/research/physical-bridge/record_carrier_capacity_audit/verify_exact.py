#!/usr/bin/env python3
"""Independent exact reconstruction for the carrier/record capacity audit.

This verifier imports no production replay, fixture constructor, or archived
scientific module. Its objects are built from matrix units over exact radicals.
Execution is to follow the committed prospective contract.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import sympy as sp


if not __debug__:
    raise RuntimeError("Scientific assertions must remain enabled; do not use -O")


def simp(a):
    if isinstance(a, sp.MatrixBase):
        return a.applyfunc(sp.simplify)
    return sp.simplify(a)


def zero(a):
    a = simp(a)
    if isinstance(a, sp.MatrixBase):
        return a == sp.zeros(*a.shape)
    return a == 0


def equal(a, b):
    assert zero(a - b), (a, b)


def ket(n, i):
    return sp.eye(n)[:, i]


def outer(v):
    return v * v.conjugate().T


def tens(*xs):
    value = xs[0]
    for x in xs[1:]:
        value = sp.kronecker_product(value, x)
    return value


def tr(a):
    return simp(sp.trace(a))


def matlist(a):
    return [[str(sp.simplify(a[i, j])) for j in range(a.cols)]
            for i in range(a.rows)]


def channel(ops, x):
    return simp(sum((k * x * k.conjugate().T for k in ops),
                    sp.zeros(x.rows)))


def check_channel(ops, dimension):
    equal(sum((k.conjugate().T * k for k in ops), sp.zeros(dimension)),
          sp.eye(dimension))


def main(output):
    i3, i9, i2, i18 = sp.eye(3), sp.eye(9), sp.eye(2), sp.eye(18)
    basis = [ket(3, i) for i in range(3)]
    labels = [outer(e) for e in basis]
    pointer = [tens(r, i3) for r in labels]
    matches = [tens(e, e) for e in basis]
    eproj = sum((outer(m) for m in matches), sp.zeros(9))
    qproj = i9 - eproj

    # The coherent source image is reconstructed independently column by column.
    symmetric, antisymmetric = [], []
    for j in range(3):
        a, b = [i for i in range(3) if i != j]
        symmetric.append((tens(basis[a], basis[j])
                          + tens(basis[b], basis[j])) / sp.sqrt(2))
        antisymmetric.append((tens(basis[a], basis[j])
                              - tens(basis[b], basis[j])) / sp.sqrt(2))
    v = sp.Matrix.hstack(*symmetric)
    sproj = sum((outer(x) for x in symmetric), sp.zeros(9))
    tproj = sum((outer(x) for x in antisymmetric), sp.zeros(9))
    equal(v.conjugate().T * v, i3)
    equal(eproj * v, sp.zeros(9, 3))
    equal(sproj, v * v.conjugate().T)
    equal(qproj, sproj + tproj)
    equal(sum((r * sproj * r for r in pointer), sp.zeros(9)), qproj / 2)
    for p, rank in [(eproj, 3), (qproj, 6), (sproj, 3), (tproj, 3)]:
        equal(p * p, p)
        equal(p.conjugate().T, p)
        equal(tr(p), rank)
    equal(eproj * sproj, sp.zeros(9))
    equal(eproj * tproj, sp.zeros(9))
    equal(sproj * tproj, sp.zeros(9))

    # A positive rank-one slack proves the coherent old-label bound on all T.
    coherent_slacks = []
    for i in range(3):
        slack = simp(tproj / 2 - tproj * pointer[i] * tproj)
        equal(slack, outer(antisymmetric[i]) / 2)
        coherent_slacks.append(matlist(slack))

    # Exact trace algebra for arbitrary TP maps; x and y denote the only traces.
    x, y = sp.symbols("x y", real=True)
    r_sym, a_sym = (3 - x) / 3, (y - x) / 6
    equal(3 * r_sym - 6 * a_sym, 3 - y)
    equal((r_sym - 2 * a_sym).subs(y, 3), 0)

    # Published coherent control, independently formed from disjoint swaps.
    u_coherent = i9.copy()
    target_vectors = []
    for i, m in enumerate(matches):
        j, k = (i + 1) % 3, (i + 2) % 3
        # Contract orientation: t_(i+1) = (|i+2,i+1>-|i,i+1>)/sqrt(2).
        dst = tens((basis[k] - basis[i]) / sp.sqrt(2), basis[j])
        target_vectors.append(dst)
        u_coherent -= outer(m - dst)
    equal(u_coherent.conjugate().T * u_coherent, i9)
    equal(u_coherent * sproj, sproj)
    coherent_rates = []
    for i, m in enumerate(matches):
        out = u_coherent * m
        equal(tr(qproj * outer(out)), 1)
        equal(tr(pointer[i] * outer(out)), sp.Rational(1, 2))
        coherent_rates.append({"match": i, "repair": "1", "old_label": "1/2"})
    resolved_r = tr(qproj * u_coherent * (eproj / 3) * u_coherent.conjugate().T)
    resolved_a = tr(eproj * u_coherent * (qproj / 6) * u_coherent.conjugate().T)
    equal(resolved_r, 1)
    equal(resolved_a, sp.Rational(1, 2))
    assert not zero(u_coherent * qproj - qproj)

    # Pointer-preserving repaired targets are built from matrix units.
    repaired = [tens(basis[i], sum((basis[j] for j in range(3) if j != i),
                                  sp.zeros(3, 1)) / sp.sqrt(2))
                for i in range(3)]
    # Weaker reading of quietness: membership in Q, rather than an unchanged
    # coherent source state. Orthogonal row/column bases give a countercontrol.
    row_antisymmetric, column_cyclic_antisymmetric = [], []
    for i in range(3):
        j, k = (i + 1) % 3, (i + 2) % 3
        row_antisymmetric.append(tens(basis[i], (basis[j] - basis[k]) / sp.sqrt(2)))
        column_cyclic_antisymmetric.append(tens((basis[j] - basis[k]) / sp.sqrt(2), basis[i]))
    u_weak = sp.zeros(9)
    for i in range(3):
        u_weak += repaired[i] * matches[i].conjugate().T
        u_weak += row_antisymmetric[i] * symmetric[i].conjugate().T
        u_weak += matches[i] * column_cyclic_antisymmetric[i].conjugate().T
    equal(u_weak.conjugate().T * u_weak, i9)
    equal(eproj * u_weak * sproj, sp.zeros(9))
    equal(eproj * u_weak * eproj, sp.zeros(9))
    assert not zero(u_weak * sproj * u_weak.conjugate().T - sproj)
    weak_record_commutators = []
    for i, m in enumerate(matches):
        out = u_weak * m
        equal(tr(qproj * outer(out)), 1)
        equal(tr(pointer[i] * outer(out)), 1)
        comm = simp(u_weak * pointer[i] - pointer[i] * u_weak)
        assert not zero(comm)
        weak_record_commutators.append(matlist(comm))
    equal(tr(eproj * u_weak * (qproj / 6) * u_weak.conjugate().T), sp.Rational(1, 2))
    weak_second = tr(eproj * u_weak * u_weak * (sproj / 3)
                     * u_weak.conjugate().T * u_weak.conjugate().T)
    equal(weak_second, sp.Rational(1, 2))

    w = sum((dst * m.conjugate().T for dst, m in zip(repaired, matches)),
            sp.zeros(9))
    equal(w.conjugate().T * w, eproj)
    equal(qproj * w, w)
    for r in pointer:
        equal(r * w, w * r)

    # Prospective finite controls: strengths are transition probabilities g.
    strengths = [sp.Rational(0), sp.Rational(1, 2), sp.Rational(1)]
    biases = [sp.Rational(1, 2), sp.Rational(3, 4), sp.Rational(9, 10),
              sp.Rational(1)]
    blank0, blank1 = ket(2, 0), ket(2, 1)
    p0, p1 = outer(blank0), outer(blank1)
    eq = tens(eproj, i2)
    qq = tens(qproj, i2)
    qblank = tens(qproj, p0)
    rotations, ancilla_results, directed_results = {}, [], []
    for g in strengths:
        cg, sg = sp.sqrt(1 - g), sp.sqrt(g)
        u = i18.copy()
        for m, dst in zip(matches, repaired):
            first, second = tens(m, blank0), tens(dst, blank1)
            u += (cg - 1) * (outer(first) + outer(second))
            u += sg * (second * first.conjugate().T
                       - first * second.conjugate().T)
        u = simp(u)
        equal(u.conjugate().T * u, i18)
        equal(u * qblank, qblank)
        for r in pointer:
            equal(u * tens(r, i2), tens(r, i2) * u)
        for i, m in enumerate(matches):
            final = u * tens(m, blank0)
            equal(tr(tens(pointer[i], i2) * outer(final)), 1)
            equal(tr(qq * outer(final)), g)
            equal(tr(tens(i9, p1) * outer(final)), g)
        rotations[str(g)] = matlist(u)
        for p in biases:
            tau = p * p0 + (1 - p) * p1
            repaired_out = u * tens(eproj / 3, tau) * u.conjugate().T
            quiet_out = u * tens(qproj / 6, tau) * u.conjugate().T
            r, a = tr(qq * repaired_out), tr(eq * quiet_out)
            equal(r, p * g)
            equal(a, (1 - p) * g / 2)
            if p != 1:
                equal(r, 2 * p / (1 - p) * a)
            ancilla_results.append({
                "bias_p": str(p), "strength_g": str(g),
                "repair_r": str(r), "quiet_entry_a": str(a),
                "full_rank": p != 1,
                "ratio_bound_saturated": p != 1,
            })

        # The induced reduced channel is a counterexample only to an all-CPTP ban.
        ops = [qproj + cg * eproj, sg * w]
        check_channel(ops, 9)
        for record in pointer:
            for op in ops:
                equal(op * record, record * op)
        pure_input_embedding = tens(i9, blank0)
        for b, op in zip((blank0, blank1), ops):
            extracted_kraus = tens(i9, b.conjugate().T) * u * pure_input_embedding
            equal(extracted_kraus, op)
        r = tr(qproj * channel(ops, eproj / 3))
        a = tr(eproj * channel(ops, qproj / 6))
        y_value = tr(eproj * channel(ops, i9))
        equal(r, g)
        equal(a, 0)
        equal(3 * r - 6 * a, 3 - y_value)
        equal(ops[0] * qproj, qproj)
        equal(ops[1] * qproj, sp.zeros(9))
        if g:
            assert not zero(channel(ops, i9) - i9)
        directed_results.append({"strength_g": str(g), "repair_r": str(r),
                                 "quiet_entry_a": str(a),
                                 "trace_E_phi_I": str(y_value),
                                 "unital": g == 0})

    # No hidden refresh: the full-strength device reverses the repaired branch.
    u_full = sp.Matrix(rotations["1"])
    for m, dst in zip(matches, repaired):
        equal(u_full * tens(dst, blank1), -tens(m, blank0))

    # The positive-control law respects all common coordinate permutations.
    import itertools
    for perm in itertools.permutations(range(3)):
        pmat = sp.zeros(3)
        for j, image in enumerate(perm):
            pmat[image, j] = 1
        pair = tens(pmat, pmat)
        equal(w * pair, pair * w)
        joint = tens(pair, i2)
        for rotation in rotations.values():
            candidate = sp.Matrix(rotation)
            equal(candidate * joint, joint * candidate)

    result = {
        "status": "PASS",
        "method": "Exact matrix-unit reconstruction; no production or archive imports",
        "scope": "Finite contracted controls plus exact identities; not stage closure",
        "projectors": {"E": matlist(eproj), "Q": matlist(qproj),
                       "S": matlist(sproj), "T": matlist(tproj)},
        "isometry_V": matlist(v),
        "coherent_label_bound_slacks": coherent_slacks,
        "balance_identity": "3r-6a=3-Tr(E Phi(I)); unital or carrier-only TP gives r=2a",
        "coherent_unitary": matlist(u_coherent),
        "coherent_match_controls": coherent_rates,
        "coherent_control_on_resolved_baseline": {"r": str(resolved_r), "a": str(resolved_a)},
        "weak_quiet_control": {
            "unitary": matlist(u_weak),
            "maps_S_into_Q": True, "maps_E_into_Q": True,
            "historical_pointer_retained_on_definite_matches": True,
            "preserves_S": False, "commutes_with_record_projectors": False,
            "record_commutators": weak_record_commutators,
            "resolved_quiet_entry": "1/2",
            "second_use_match_probability_from_S_over_3": str(weak_second),
        },
        "qubit_rotations": rotations,
        "independent_ancilla_cases": ancilla_results,
        "directed_channel_cases": directed_results,
        "rejecting_controls": {
            "coherent_control_does_not_preserve_all_Q": True,
            "coherent_control_does_not_retain_all_old_labels": True,
            "nonunital_directed_channel_is_outside_closed_pair_unital_class": True,
            "full_rank_blank_has_quiet_entry_for_nonzero_strength": True,
            "used_pure_blank_is_not_reset_by_the_same_unitary": True,
            "weak_quiet_is_distinct_from_unchanged_coherent_state": True,
        },
    }
    output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print("Exact verifier PASS: E,Q,S,T; label-loss slack; balance; coherent swap;")
    print("12 independent-ancilla cases; 3 reduced directed-channel controls;")
    print("6 common permutations; used-blank reverse control.")
    print(output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).resolve().parent / "exact_results.json")
    args = parser.parse_args()
    main(args.output)
