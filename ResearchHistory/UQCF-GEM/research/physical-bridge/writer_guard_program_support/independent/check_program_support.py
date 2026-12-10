#!/usr/bin/env python3
"""Exact independent check of the unreviewed PR272 program-support claim.

No archive/audit code is imported. This is an exact finite counterexample and
controls, not a source-native producer or a foundational-stack certificate.
"""
from pathlib import Path
import json
import sympy as s


def basis(n, j):
    out = s.zeros(n, 1)
    out[j] = 1
    return out


def writer(entry_signs=None):
    out = s.zeros(9, 3)
    for i in range(3):
        for j in range(3):
            if i != j:
                out[3 * i + j, j] = (1 if entry_signs is None else entry_signs[i, j]) / s.sqrt(2)
    return out


def dephase_record(x):
    return x.applyfunc(s.simplify).multiply_elementwise(
        s.Matrix(9, 9, lambda a, b: int(a // 3 == b // 3))
    )


def z_of(v, h, p):
    y = s.simplify(v * h * v.H)
    d = dephase_record(y)
    return s.simplify((1 - p) * y + p * d)


def matrix_json(x):
    return [[str(s.simplify(v)) for v in row] for row in x.tolist()]


def eig_json(x):
    return {str(value): multiplicity for value, multiplicity in sorted(x.eigenvals().items(), key=lambda item: float(item[0]))}


checks = 0
def expect(condition):
    global checks
    assert condition
    checks += 1


V = writer()
Q = s.diag(*[int(i != j) for i in range(3) for j in range(3)])
S = s.simplify(V * V.H)
expect(V.H * V == s.eye(3))
expect(Q * V == V)
expect(S * S == S)

H_pure = s.ones(3) / 3
H_full = s.eye(3) / 3
H_rank2_full_minors = (s.eye(3) - H_pure) / 2
H_rank2_singular_minor = s.Matrix([[1, 1, 0], [1, 1, 0], [0, 0, 1]]) / 3
fixtures = [
    ("pure_positive_populations", H_pure, 3),
    ("maximally_mixed", H_full, 6),
    ("rank2_all_principal_blocks_positive", H_rank2_full_minors, 6),
    ("rank2_one_singular_principal_block", H_rank2_singular_minor, 5),
]
rank_cases = []
for label, h, expected_rank in fixtures:
    expect(s.trace(h) == 1)
    expect(all(v >= 0 for v in h.eigenvals()))
    expect(all(h[j, j] > 0 for j in range(3)))
    principal_ranks = [h.extract([j for j in range(3) if j != i], [j for j in range(3) if j != i]).rank() for i in range(3)]
    principal_dets = [s.det(h.extract([j for j in range(3) if j != i], [j for j in range(3) if j != i])) for i in range(3)]
    for p in [s.Rational(1, 4), s.Rational(1, 2), s.Integer(1)]:
        z = z_of(V, h, p)
        expect(z.rank() == expected_rank == sum(principal_ranks))
        expect(Q * z * Q == z)
    rank_cases.append({"fixture": label, "H_rank": h.rank(), "H_diagonal": [str(h[j, j]) for j in range(3)], "principal_ranks": principal_ranks, "principal_determinants": [str(d) for d in principal_dets], "Z_rank_for_positive_p": expected_rank})

Z = z_of(V, H_pure, s.Rational(1, 2))
expect(eig_json(Z) == {"0": 6, "1/6": 2, "2/3": 1})
for i in range(3):
    js = [j for j in range(3) if j != i]
    null = basis(9, 3 * i + js[0]) - basis(9, 3 * i + js[1])
    expect(Q * null == null)
    expect(Z * null == s.zeros(9, 1))

# Conditional carrier blocks retain the correct writer line for p<1,
# even though the total state does not fill Q.
for p in [s.Integer(0), s.Rational(1, 2), s.Integer(1)]:
    z = z_of(V, H_pure, p)
    for j in range(3):
        ix = [3 * i + j for i in range(3) if i != j]
        block = z.extract(ix, ix)
        r = s.ones(2, 1) / s.sqrt(2)
        rp = s.Matrix([1, -1]) / s.sqrt(2)
        expect(block * r == H_pure[j, j] * (1 - p / 2) * r)
        expect(block * rp == H_pure[j, j] * p / 2 * rp)

# Explicit common record-coordinate phase gauge, within the stated narrow
# phase family: distinct guard, identical program support for positive p.
W = s.kronecker_product(s.diag(1, -1, 1), s.eye(3))
V_phase = W * V
S_phase = s.simplify(V_phase * V_phase.H)
expect(S_phase != S)
expect(s.trace(S * S_phase) == 1)
D = dephase_record(V * H_pure * V.H)
D_phase = dephase_record(V_phase * H_pure * V_phase.H)
expect(D == D_phase)
Z_phase = z_of(V_phase, H_pure, s.Rational(1, 2))
expect(Z_phase.rank() == 3)
expect(s.Matrix.hstack(Z, Z_phase).rank() == 3)
program_overlap = s.simplify(s.trace(Z * Z_phase))
expect(program_overlap == s.Rational(5, 18))
for n in [1, 2, 3]:
    expect(program_overlap ** n > 0)

# A scope control: arbitrary independent phases on six nonzero writer entries
# are a larger family than a common record-coordinate phase gauge. That family
# can have orthogonal program supports, so blanket no-program wording would
# require a separate overlap premise.
entry_signs = s.Matrix([[0, 1, -1], [-1, 0, 1], [1, -1, 0]])
V_entry = writer(entry_signs)
S_entry = s.simplify(V_entry * V_entry.H)
Z_entry = z_of(V_entry, H_pure, s.Rational(1, 2))
expect(V_entry.H * V_entry == s.eye(3))
expect(S_entry == Q - S)
expect(Z_entry.rank() == 3)
expect(Z * Z_entry == s.zeros(9))
expect(dephase_record(V_entry * H_pure * V_entry.H) != D)

results = {
    "status": "PASS: exact counterexample confirmed; scope controls preserved",
    "review_lineage": "separate GPT task, same model lineage; not external review",
    "source_comment": "https://github.com/proteinfoldingengine/WetLabEngine/pull/272#issuecomment-7604073151",
    "sympy_version": s.__version__,
    "assertions": checks,
    "rank_cases": rank_cases,
    "counterexample_p": "1/2",
    "counterexample_H": matrix_json(H_pure),
    "counterexample_Z": matrix_json(Z),
    "counterexample_eigenvalues_full9D": eig_json(Z),
    "common_record_phase_control": {
        "phase_diagonal": [1, -1, 1],
        "distinct_writer_guards": True,
        "identical_positive_p_program_supports": True,
        "trace_Z_Zphase": str(program_overlap),
        "finite_copy_overlap": "(5/18)^n > 0 for every finite positive n",
    },
    "larger_entry_phase_scope_control": {
        "entry_signs": matrix_json(entry_signs),
        "S_prime": "Q-S",
        "program_supports_orthogonal": True,
        "dephased_states_differ": True,
    },
    "native_binding_status": "NOT_DERIVED",
}
destination = Path(__file__).with_name("RESULT.json")
destination.write_text(json.dumps(results, indent=2, sort_keys=True) + "\n")
print(json.dumps({"status": results["status"], "assertions": checks, "counterexample_rank": Z.rank(), "program_overlap": str(program_overlap), "result": str(destination)}, sort_keys=True))
