#!/usr/bin/env python3
"""Exact, prospective receiver controls; no native caller is added or executed.

The original record-first writer is transcribed from the pinned source.  This
checker imports no archived scientific implementation and no other checker.
It tests matrix identities and admissibility, not native interaction binding.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import sympy as sp

SOURCE_COMMIT = "33710b92f7d89e6bdc73c31d49f0fe50c6010c38"
SOURCE_BLOBS = {
    "record_dilation.py": "2b722dc944b0c36361265fcdc6e37bc2d841067b",
    "atomic_actualization.py": "3861dcad6b21d5f29a2888603fa94bb32e6d3c2c",
    "writer_gauge.py": "1c1e00c499c292e7aff38e2e41c748c9d9daeb7f",
}


def diagonal(matrix: sp.Matrix) -> sp.Matrix:
    return sp.diag(*[matrix[i, i] for i in range(matrix.rows)])


def simplify_matrix(matrix: sp.Matrix) -> sp.Matrix:
    return matrix.applyfunc(sp.simplify)


def carrier_marginal(joint: sp.Matrix) -> sp.Matrix:
    return sp.Matrix(3, 3, lambda j, k: sum(joint[3*i+j, 3*i+k] for i in range(3)))


def record_marginal(joint: sp.Matrix) -> sp.Matrix:
    return sp.Matrix(3, 3, lambda i, l: sum(joint[3*i+j, 3*l+j] for j in range(3)))


def record_dephase(joint: sp.Matrix) -> sp.Matrix:
    return sp.Matrix(9, 9, lambda a, b: joint[a, b] if a//3 == b//3 else 0)


def norm_squared(matrix: sp.Matrix) -> sp.Expr:
    return sp.simplify(sp.trace(matrix.H * matrix))


def dump_matrix(matrix: sp.Matrix) -> list[list[str]]:
    return [[str(sp.simplify(matrix[i, j])) for j in range(matrix.cols)] for i in range(matrix.rows)]


def spectrum(matrix: sp.Matrix) -> dict[str, int]:
    return {str(value): multiplicity for value, multiplicity in sorted(matrix.eigenvals().items(), key=lambda item: float(item[0]))}


def run() -> dict[str, object]:
    checks: list[str] = []

    def check(condition: bool, name: str) -> None:
        if not condition:
            raise AssertionError(name)
        checks.append(name)

    def equal(left: sp.Matrix, right: sp.Matrix, name: str) -> None:
        check(simplify_matrix(left-right) == sp.zeros(left.rows, left.cols), name)

    root = Path(__file__).resolve().parent
    for name, wanted in SOURCE_BLOBS.items():
        raw = (root / "source" / name).read_bytes()
        actual = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
        check(actual == wanted, f"source_identity:{name}")

    identity = sp.eye(9)
    v = sp.Matrix(9, 3, lambda a, j: 1/sp.sqrt(2) if a%3 == j and a//3 != j else 0)
    s = simplify_matrix(v*v.H)
    q = sp.diag(*[int(i != j) for i in range(3) for j in range(3)])
    complement = identity-s

    def writer(h: sp.Matrix) -> sp.Matrix:
        return simplify_matrix(v*h*v.H)

    def guard(y: sp.Matrix) -> sp.Matrix:
        return simplify_matrix(s*y*s + complement*y*complement)

    def in_writer_image(y: sp.Matrix) -> bool:
        return simplify_matrix(s*y*s-y) == sp.zeros(9)

    equal(v.H*v, sp.eye(3), "writer_isometry")
    equal(s*s, s, "writer_projector")
    equal(q*s, s, "writer_range_within_exclusion_domain")
    equal(s*s+complement*complement, identity, "complete_guard_trace_preserving")
    check(s.rank() == 3 and q.rank() == 6, "writer_and_exclusion_ranks")

    basis: list[tuple[str, sp.Matrix]] = []
    for i in range(3):
        h = sp.zeros(3)
        h[i, i] = 1
        basis.append((f"diagonal_{i}", h))
    for i in range(3):
        for j in range(i+1, 3):
            h = sp.zeros(3)
            h[i, j] = h[j, i] = 1
            basis.append((f"real_{i}{j}", h))
            h = sp.zeros(3)
            h[i, j], h[j, i] = sp.I, -sp.I
            basis.append((f"imaginary_{i}{j}", h))
    check(len(basis) == 9, "nine_hermitian_basis_elements")
    basis_result = []
    for name, h in basis:
        y = writer(h)
        rho = carrier_marginal(y)
        equal(rho, (h+diagonal(h))/2, f"carrier_identity:{name}")
        equal(2*rho-diagonal(rho), h, f"inverse_identity:{name}")
        equal(guard(y), y, f"quiet_writer_operator:{name}")
        basis_result.append({"name": name, "carrier_identity": True, "inverse_identity": True, "guard_fixes_writer_operator": True})

    hs = {"mixed_uniform": sp.eye(3)/3, "pure_uniform": sp.ones(3)/3}
    carrier_states: dict[str, sp.Matrix] = {}
    pointer_states: dict[str, sp.Matrix] = {}
    outcomes = {}
    for name, h in hs.items():
        y = writer(h)
        rho = carrier_marginal(y)
        pointer = record_marginal(y)
        dephased = record_dephase(y)
        product = sp.kronecker_product(pointer, rho)
        carrier_states[name] = rho
        pointer_states[name] = pointer

        equal(y, y.H, f"hermitian_writer_state:{name}")
        check(sp.trace(y) == 1, f"normalized_writer_state:{name}")
        check(all(value >= 0 for value in y.eigenvals()), f"positive_writer_state:{name}")
        equal(q*y*q, y, f"writer_domain:{name}")
        equal(guard(y), y, f"writer_quiet:{name}")

        masks = {}
        for mask_name, masked in (("record_dephase", dephased), ("product_marginals", product)):
            check(sp.trace(masked) == 1, f"normalized_mask:{name}:{mask_name}")
            check(all(value >= 0 for value in masked.eigenvals()), f"positive_mask:{name}:{mask_name}")
            equal(carrier_marginal(masked), rho, f"same_complete_carrier:{name}:{mask_name}")
            projectors = [sp.eye(3)-sp.diag(*[int(j == i) for j in range(3)]) for i in range(3)]
            event_probabilities = [sp.simplify(sp.trace(p*carrier_marginal(masked)*p)/2) for p in projectors]
            check(event_probabilities == [sp.Rational(1, 3)]*3, f"same_admissible_coordinate_events:{name}:{mask_name}")
            outside = sp.simplify(sp.trace((identity-q)*masked))
            guarded = guard(masked)
            response = norm_squared(guarded-masked)
            record_change = norm_squared(record_marginal(masked)-pointer)
            masks[mask_name] = {
                "trace": str(sp.trace(masked)),
                "spectrum": spectrum(masked),
                "same_complete_carrier_marginal": True,
                "same_record_marginal": record_change == 0,
                "record_marginal_change_norm_squared": str(record_change),
                "event_probabilities_K_i": [str(value) for value in event_probabilities],
                "outside_Q_weight": str(outside),
                "in_Q": outside == 0,
                "in_intact_writer_image": in_writer_image(masked),
                "complete_guard_changes_state": response != 0,
                "guard_response_norm_squared": str(response),
                "state": dump_matrix(masked),
                "guard_output": dump_matrix(guarded),
                "guard_carrier_output": dump_matrix(carrier_marginal(guarded)),
                "masked_record_marginal": dump_matrix(record_marginal(masked)),
            }
            if mask_name == "record_dephase":
                equal(q*masked*q, masked, f"record_dephase_valid_Q:{name}")
                check(not in_writer_image(masked), f"record_dephase_leaves_intact_image:{name}")
                check(record_change == sp.Rational(1, 6), f"record_dephase_changes_record_marginal:{name}")
            else:
                check(outside == sp.Rational(1, 3), f"product_mask_rejects_Q:{name}")
                check(record_change == 0, f"product_mask_preserves_record_marginal:{name}")

        outcomes[name] = {
            "H": dump_matrix(h),
            "carrier": dump_matrix(rho),
            "pointer": dump_matrix(pointer),
            "writer_state": dump_matrix(y),
            "writer_state_quiet": True,
            "masks": masks,
        }

    equal(diagonal(carrier_states["mixed_uniform"]), diagonal(carrier_states["pure_uniform"]), "H_only_population_control_equal")
    equal(pointer_states["mixed_uniform"], pointer_states["pure_uniform"], "H_only_pointer_control_equal")
    difference = norm_squared(carrier_states["mixed_uniform"]-carrier_states["pure_uniform"])
    check(difference == sp.Rational(1, 6), "H_only_complete_carrier_control_rejects_equality")
    equal(record_dephase(writer(hs["mixed_uniform"])), q/6, "dephased_mixed_state_Q_over_six")
    check(not outcomes["mixed_uniform"]["masks"]["record_dephase"]["complete_guard_changes_state"], "valid_record_mask_can_remain_quiet")
    check(outcomes["pure_uniform"]["masks"]["record_dephase"]["complete_guard_changes_state"], "valid_record_mask_can_create_guard_response")

    return {
        "status": "PASS_EXACT_RECEIVER_AND_MASK_CONTROLS",
        "native_binding": "NOT_DERIVED",
        "source_commit": SOURCE_COMMIT,
        "source_blobs": SOURCE_BLOBS,
        "source_scientific_modules_executed": [],
        "implementation": "Independent exact SymPy transcription of source-defined matrices; no other checker imported.",
        "matrix_order": "record-first; coordinate index 3*i+j",
        "declared_receiver": "Carrier C only; the record marginal is separately reported and is not held fixed by record dephasing.",
        "checks": len(checks),
        "check_names": checks,
        "fixed_writer_theorem": {
            "carrier_map": "L(H) = (H + diag(H))/2",
            "inverse": "H = 2*L(H) - diag(L(H))",
            "scope": "Intact outputs VHV† of one fixed V and the complete carrier marginal. Does not exclude record-only operations, varying V, or narrower receiver access.",
            "basis": basis_result,
        },
        "population_only_adverse_control": {
            "same_carrier_diagonal": True,
            "same_pointer": True,
            "same_complete_carrier": False,
            "carrier_difference_norm_squared": str(difference),
        },
        "cases": outcomes,
        "interpretation": {
            "record_dephase": "Declared control preserving Q, complete carrier, and coordinate-event probabilities, but changing the record marginal; not an inherited producer or native invocation.",
            "product_marginals": "Rejected as Q-domain mask despite preserving complete carrier and coordinate-event probabilities.",
            "guard": "Complete supplied C_S pinching, both outcomes included. Its response is a conditional calculation, not native activation.",
            "phase_gauge": "Original phase_gauge requires a caller-supplied phase tuple; its existence does not bind a future operation.",
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().with_name("RECEIVER_CONTROLS_RESULT.json"))
    args = parser.parse_args()
    result = run()
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+"\n")
    print(json.dumps({"status": result["status"], "checks": result["checks"], "native_binding": result["native_binding"]}, sort_keys=True))


if __name__ == "__main__":
    main()
