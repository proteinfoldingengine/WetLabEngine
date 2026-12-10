#!/usr/bin/env python3
"""Independent exact check of PR272 comment 7604073151's support premise.

No archive or other-agent implementation is imported.  The writer is specified
directly by V|j> = (sum_{i != j}|i>)/sqrt(2) tensor |j>.
Run: python check_program_support.py
"""
from __future__ import annotations

import json
from pathlib import Path

import sympy as sp


COUNT = 0


def require(condition: bool, description: str) -> None:
    global COUNT
    if not bool(condition):
        raise AssertionError(description)
    COUNT += 1


def simple(matrix: sp.Matrix) -> sp.Matrix:
    return matrix.applyfunc(sp.simplify)


def rows(matrix: sp.Matrix) -> list[list[str]]:
    return [[str(sp.simplify(matrix[i, j])) for j in range(matrix.cols)]
            for i in range(matrix.rows)]


def trace_product(left: sp.Matrix, right: sp.Matrix) -> sp.Expr:
    return sp.simplify(sp.trace(left * right))


def pinching(matrix: sp.Matrix) -> sp.Matrix:
    """Dephase record coordinate only; record is the first tensor factor."""
    return sp.Matrix(9, 9, lambda a, b: matrix[a, b] if a // 3 == b // 3 else 0)


def support_rank_formula(h: sp.Matrix) -> int:
    return sum(h.extract([j for j in range(3) if j != i],
                         [j for j in range(3) if j != i]).rank()
               for i in range(3))


def minors(h: sp.Matrix) -> dict[str, str]:
    return {f"{j}{k}": str(sp.simplify(h[j, j] * h[k, k] - h[j, k] * h[k, j]))
            for j in range(3) for k in range(j + 1, 3)}


V = sp.zeros(9, 3)
for i in range(3):
    for j in range(3):
        if i != j:
            V[3 * i + j, j] = 1 / sp.sqrt(2)
Q_INDICES = [3 * i + j for i in range(3) for j in range(3) if i != j]
Q = sp.diag(*[int(i != j) for i in range(3) for j in range(3)])
S = V * V.H
require(simple(V.H * V) == sp.eye(3), "writer is an isometry")
require(Q.rank() == 6, "exclusion domain has dimension six")
require(simple(S * S) == S, "quiet range is a projector")

H_PURE = sp.ones(3) / 3
rho = simple(V * H_PURE * V.H)
delta = pinching(rho)
half = simple((rho + delta) / 2)
require(H_PURE.rank() == 1, "uniform logical fixture is pure")
require(all(H_PURE[j, j] > 0 for j in range(3)), "all populations positive")
require(rho.rank() == 1, "intact pure writer state has rank one")
require(delta.rank() == 3, "record pinching has rank three")
require(half.rank() == 3, "positive-population half-noisy state is not full on Q")
require(support_rank_formula(H_PURE) == 3, "principal-block rank formula")
require(simple(Q * half * Q) == half, "counterexample stays on exclusion domain")
require(sp.simplify(sp.trace(half)) == 1, "counterexample has unit trace")
require(half.eigenvals() == {sp.Rational(2, 3): 1, sp.Rational(1, 6): 2, 0: 6},
        "exact full-space spectrum of half-noisy counterexample")
for j in range(3):
    indices = [3 * i + j for i in range(3) if i != j]
    carrier_conditional_block = half.extract(indices, indices)
    require(carrier_conditional_block.eigenvals() == {sp.Rational(1, 4): 1, sp.Rational(1, 12): 1},
            f"carrier block {j} is full rank despite singular joint state")

p_panel = []
for p in [sp.Rational(1, 4), sp.Rational(1, 2), sp.Rational(3, 4), sp.Integer(1)]:
    z = simple((1 - p) * rho + p * delta)
    require(z.rank() == 3, f"rank three at p={p}")
    require(sp.Matrix.hstack(z, delta).rank() == 3, f"same support as pinching at p={p}")
    p_panel.append({"p": str(p), "rank": z.rank()})

H_DIAGONAL = sp.diag(79, 13, 16) / 108
H_RANK_TWO_FULL_MINORS = sp.Matrix([[2, 3, 4], [3, 5, 7], [4, 7, 10]]) / 17
H_RANK_TWO_SATURATED_PAIR = sp.Matrix([[1, 1, 0], [1, 1, 0], [0, 0, 1]]) / 3
panels = []
for name, h, expected_h_rank, expected_z_rank in [
    ("positive_diagonal", H_DIAGONAL, 3, 6),
    ("rank_two_all_strict_principal_minors", H_RANK_TWO_FULL_MINORS, 2, 6),
    ("rank_two_one_saturated_pair", H_RANK_TWO_SATURATED_PAIR, 2, 5),
]:
    r = simple(V * h * V.H)
    d = pinching(r)
    z = simple((r + d) / 2)
    require(h.rank() == expected_h_rank, f"logical rank of {name}")
    require(z.rank() == expected_z_rank, f"noisy rank of {name}")
    require(z.rank() == support_rank_formula(h), f"block criterion for {name}")
    require(sp.Matrix.hstack(z, d).rank() == d.rank(), f"pinched support for {name}")
    panels.append({"case": name, "H": rows(h), "H_rank": h.rank(),
                   "Z_half_rank": z.rank(), "principal_minors": minors(h)})

# A record-coordinate phase gauge leaves the pinching unchanged, so the two
# noisy program supports are identical even for this rank-deficient fixture.
D_RECORD = sp.diag(1, -1, 1)
V_RECORD_GAUGE = sp.kronecker_product(D_RECORD, sp.eye(3)) * V
rho_record_gauge = simple(V_RECORD_GAUGE * H_PURE * V_RECORD_GAUGE.H)
delta_record_gauge = pinching(rho_record_gauge)
z_record_gauge = simple((rho_record_gauge + delta_record_gauge) / 2)
S_RECORD_GAUGE = V_RECORD_GAUGE * V_RECORD_GAUGE.H
require(delta_record_gauge == delta, "record-coordinate gauge is erased by pinching")
require(S_RECORD_GAUGE != S, "record-coordinate gauge changes the guard")
require(sp.Matrix.hstack(half, z_record_gauge).rank() == 3,
        "distinct guards can have identical noisy program support")
require(trace_product(half, z_record_gauge) > 0,
        "rank-deficient programs still overlap")

# A separate, deliberately wider gauge class: arbitrary diagonal phases on the
# six joint coordinates.  This is NOT asserted to be the intended source gauge.
# It shows why 'positive populations alone' cannot replace the support premise.
signs = [1, -1, 1, 1, 1, -1, -1, 1, 1]
D_JOINT = sp.diag(*signs)
V_JOINT_GAUGE = D_JOINT * V
S_JOINT_GAUGE = V_JOINT_GAUGE * V_JOINT_GAUGE.H
rho_joint_gauge = simple(V_JOINT_GAUGE * H_PURE * V_JOINT_GAUGE.H)
delta_joint_gauge = pinching(rho_joint_gauge)
z_joint_gauge = simple((rho_joint_gauge + delta_joint_gauge) / 2)
require(simple(V_JOINT_GAUGE.H * V_JOINT_GAUGE) == sp.eye(3), "joint-phase writer isometry")
require(simple(S + S_JOINT_GAUGE) == Q, "two joint-phase guards complement each other on Q")
require(simple(half * z_joint_gauge) == sp.zeros(9), "wider-gauge programs can be orthogonal")
require(half.rank() == z_joint_gauge.rank() == 3, "wider-gauge programs both rank three")

# The published unequal populations rescue nonorthogonality independently of
# full rank.  This pure H is an independent fixture with those populations,
# not a reconstruction or claim about the archived H's off-diagonal entries.
amplitudes = sp.Matrix([sp.sqrt(79), sp.sqrt(13), 4]) / sp.sqrt(108)
H_UNEQUAL_PURE = simple(amplitudes * amplitudes.H)
rho_unequal = simple(V * H_UNEQUAL_PURE * V.H)
delta_unequal = pinching(rho_unequal)
rho_unequal_gauge = simple(V_JOINT_GAUGE * H_UNEQUAL_PURE * V_JOINT_GAUGE.H)
delta_unequal_gauge = pinching(rho_unequal_gauge)
z_unequal = simple((rho_unequal + delta_unequal) / 2)
z_unequal_gauge = simple((rho_unequal_gauge + delta_unequal_gauge) / 2)
lower_coefficient = sp.simplify(sum((H_DIAGONAL[j, j] - H_DIAGONAL[k, k]) ** 2
                                  for j in range(3) for k in range(j + 1, 3)) / 4)
require(lower_coefficient == sp.Rational(463, 2592), "exact overlap bound coefficient")
require(H_UNEQUAL_PURE.rank() == 1, "unequal-population diagnostic is pure")
require(z_unequal.rank() == 3, "unequal positive populations alone still do not give full Q support")
require(trace_product(delta_unequal, delta_unequal_gauge) == lower_coefficient,
        "joint signs attain the pinching overlap lower bound")
require(trace_product(z_unequal, z_unequal_gauge) >= lower_coefficient / 4,
        "half-noisy programs obey the general positive overlap bound")

result = {
    "status": "PASS_COUNTEREXAMPLE_AND_CORRECTION",
    "reviewed_claim": {
        "url": "https://github.com/proteinfoldingengine/WetLabEngine/pull/272#issuecomment-7604073151",
        "created_at": "2026-12-10T23:31:14Z",
        "claim": "For 0<p<1 and positive H_jj, each Z_p has full support on Q.",
        "verdict": "FALSE_WITH_ONLY_POSITIVE_POPULATIONS",
        "scope": "Unreviewed comment after accepted PR272 science; accepted theorem unchanged.",
    },
    "checks": COUNT,
    "counterexample": {
        "H": rows(H_PURE), "H_rank": 1, "H_diagonal": ["1/3", "1/3", "1/3"],
        "Q_dimension": 6, "Q_coordinate_order": [[i, j] for i in range(3) for j in range(3) if i != j],
        "p": "1/2", "rho_rank": rho.rank(), "Delta_R_rho_rank": delta.rank(),
        "Z_rank": half.rank(), "Z_restricted_to_Q": rows(half.extract(Q_INDICES, Q_INDICES)),
        "Q_spectrum": {"2/3": 1, "1/6": 2, "0": 3}, "p_panel": p_panel,
        "each_carrier_conditional_block_spectrum": {"1/4": 1, "1/12": 1},
    },
    "corrected_rank_criterion": {
        "p_domain": "0<p<=1",
        "rank": "rank Z_p = sum_i rank H[complement(i), complement(i)]",
        "full_support_iff": "Every 2x2 principal minor H_jj*H_kk-|H_jk|^2 is strictly positive.",
        "full_rank_H": "Sufficient, but not necessary.",
    },
    "rank_controls": panels,
    "distinct_guard_record_phase_control": {
        "phase": [1, -1, 1], "both_program_ranks": 3,
        "combined_support_rank": 3,
        "trace_program_product": str(trace_product(half, z_record_gauge)),
        "no_programming_application": "Valid: nonorthogonal supports suffice; full Q support is unnecessary.",
    },
    "wider_joint_coordinate_phase_scope_control": {
        "joint_diagonal_signs": signs, "programs_orthogonal": True,
        "guard_sum": "Q", "both_program_ranks": 3,
        "qualification": "Only applies if arbitrary joint-coordinate phases are admitted. Not attributed to the source's unspecified phase-gauge phrase.",
    },
    "unequal_population_rescue": {
        "populations": ["79/108", "13/108", "16/108"],
        "general_lower_bound": "Tr(Z_theta Z_phi) >= p^2 * 463/2592 > 0 for p>0",
        "domain": "Same logical H, with the specified populations; arbitrary coordinatewise phase variants of the exclusion writer.",
        "pure_diagnostic_rank": z_unequal.rank(),
        "pinching_trace_product": str(trace_product(delta_unequal, delta_unequal_gauge)),
        "half_noise_trace_product": str(trace_product(z_unequal, z_unequal_gauge)),
        "half_noise_lower_bound": str(lower_coefficient / 4),
    },
    "native_binding": "NOT_DERIVED",
    "review_status": "Independent same-lineage exact check; not external Gemini/Grok acceptance.",
}

destination = Path(__file__).with_name("RESULT.json")
destination.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
print(json.dumps({"status": result["status"], "checks": COUNT,
                  "counterexample_rank": half.rank(), "Q_dimension": 6,
                  "unequal_overlap_bound": result["unequal_population_rescue"]["general_lower_bound"]},
                 indent=2))
