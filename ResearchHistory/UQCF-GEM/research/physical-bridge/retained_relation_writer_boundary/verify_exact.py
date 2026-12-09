"""Independent exact verification of the retained-relation writer boundary.

The six frozen states, inherited events, and relevant writer blocks are rebuilt
with SymPy. No production module, prior verifier, or numerical result is read.
Commutants and bicommutants are kernels of matrix-unit linear systems.
"""
from __future__ import annotations

import json
from pathlib import Path

import sympy as s


if not __debug__:
    raise RuntimeError("Run without -O; exact assertion gates must be enabled.")


CONTRACT_COMMIT = "113c46cbbcebfb1c08e29708586948f1cf8dbf22"
SOURCE_COMMIT = "33710b92f7d89e6bdc73c31d49f0fe50c6010c38"
R = s.Rational
I2, I4 = s.eye(2), s.eye(4)
ZERO2, ZERO4 = s.zeros(2), s.zeros(4)


def clean(matrix):
    return matrix.applyfunc(s.simplify)


def equal(first, second, label):
    difference = clean(first - second)
    assert difference == s.zeros(*difference.shape), (label, difference)


def scalar_equal(first, second, label):
    difference = s.simplify(first - second)
    assert difference == 0, (label, difference)


def matrix_unit(row, col, dimension=4):
    result = s.zeros(dimension)
    result[row, col] = 1
    return result


UNITS = [matrix_unit(i, j) for i in range(4) for j in range(4)]


def flat(matrix):
    """Row-major vectorization; used consistently for kernel and witnesses."""
    return s.Matrix(list(matrix))


def commutant(generators):
    """Solve [sum_j x_j E_j, G]=0 exactly for all supplied generators."""
    equations = s.Matrix.vstack(
        *[
            s.Matrix.hstack(
                *[flat(unit * generator - generator * unit) for unit in UNITS]
            )
            for generator in generators
        ]
    )
    kernel = equations.nullspace()
    basis = [s.Matrix(4, 4, list(vector)) for vector in kernel]
    assert len(basis) > 0
    for member in basis:
        for generator in generators:
            equal(member * generator, generator * member, "commutant witness")
    # Nullspace produces linearly independent vectors. Verify independence
    # explicitly instead of relying only on the returned count.
    assert s.Matrix.hstack(*(flat(member) for member in basis)).rank() == len(basis)
    return basis, equations


def algebra_data(generators):
    centralizer, first_system = commutant(generators)
    bicommutant, second_system = commutant(centralizer)
    return {
        "commutant_dimension": len(centralizer),
        "generated_algebra_dimension": len(bicommutant),
        "commutant_constraint_shape": list(first_system.shape),
        "bicommutant_constraint_shape": list(second_system.shape),
        "commutant_constraint_rank": 16 - len(centralizer),
        "bicommutant_constraint_rank": 16 - len(bicommutant),
        "commutant_basis": [encode_matrix(member) for member in centralizer],
        "bicommutant_basis": [encode_matrix(member) for member in bicommutant],
        "all_exact_commutation_residuals_zero": True,
        "both_witness_bases_linearly_independent": True,
    }


def encode_matrix(matrix):
    return [[str(s.simplify(matrix[i, j])) for j in range(matrix.cols)] for i in range(matrix.rows)]


def certify_spectrum(matrix, eigenvalues, minimum, strictly_positive):
    equal(matrix, matrix.H, "Hermitian state")
    scalar_equal(s.trace(matrix), 1, "state trace")
    variable = s.Symbol("lambda")
    polynomial = s.expand(s.prod(variable - value for value in eigenvalues))
    scalar_equal(matrix.charpoly(variable).as_expr(), polynomial, "state spectrum")
    if minimum == (4 - s.sqrt(2)) / 16:
        # Principal sqrt(2) is nonnegative, and 2<4^2 proves sqrt(2)<4.
        assert s.Integer(2) < s.Integer(4) ** 2
        positivity_proof = "sqrt(2)>=0 and 2<4^2, hence (4-sqrt(2))/16>0"
    else:
        assert minimum.is_nonnegative is True
        if strictly_positive:
            assert minimum.is_positive is True
        positivity_proof = "exact listed real eigenvalues; minimum is a nonnegative rational"
    return {
        "eigenvalues_with_multiplicity": [str(value) for value in eigenvalues],
        "characteristic_polynomial": str(s.factor(polynomial)),
        "minimum_eigenvalue": str(minimum),
        "positive_semidefinite": True,
        "strictly_positive": strictly_positive,
        "proof": positivity_proof,
    }


def unitary_choi_overlap(first, second):
    """Normalized overlap of rank-one Choi projectors for unitary channels."""
    dimension = first.rows
    inner = s.simplify(s.trace(clean(first.H * second)))
    return s.simplify(inner * s.conjugate(inner) / dimension**2)


def main():
    q = s.diag(1, 1, 0, 0)
    e0 = s.Matrix([1, 0, 0, 0])
    n1 = s.Matrix([1, 1, 0, 0]) / s.sqrt(2)
    p0 = I4 - e0 * e0.H
    p1 = I4 - n1 * n1.H
    for projector in (q, p0, p1):
        equal(projector * projector, projector, "projector identity")
        equal(projector, projector.H, "projector Hermiticity")
    # The union of the two event loss directions spans exactly the record plane.
    loss_columns = e0.row_join(n1)
    record_from_losses = clean(loss_columns * (loss_columns.H * loss_columns).inv() * loss_columns.H)
    equal(record_from_losses, q, "event-derived record projector")
    equal(p0 * (I4 - q), I4 - q, "common fixed active plane p0")
    equal(p1 * (I4 - q), I4 - q, "common fixed active plane p1")

    rho = s.diag(R(4, 5), R(1, 5))
    quarter_turn = s.Matrix([[0, -1], [1, 0]])
    m1 = s.diag(s.sqrt(R(7, 8)), s.sqrt(R(2, 3)))
    m2 = s.diag(s.sqrt(R(1, 2)), s.sqrt(R(11, 12))) * quarter_turn
    n_m1 = s.diag(s.sqrt(R(1, 8)), s.sqrt(R(1, 3)))
    n_m2 = s.diag(s.sqrt(R(1, 2)), s.sqrt(R(1, 12))) * quarter_turn
    w1, w2 = m1.col_join(n_m1), m2.col_join(n_m2)
    for w in (w1, w2):
        equal(w.H * w, I2, "preparation isometry")

    c1 = s.diag(R(7, 10), R(2, 15))
    c2 = s.diag(R(1, 10), R(11, 15))
    d = s.diag(R(1, 10), R(1, 15))
    f1 = s.diag(s.sqrt(7) / 10, s.sqrt(2) / 15)
    f2 = s.diag(R(1, 10), s.sqrt(11) / 15)
    h1 = c1.row_join(f1).col_join(f1.H.row_join(d))
    h2 = c2.row_join(f2).col_join(f2.H.row_join(d))
    equal(w1 * rho * w1.H, h1, "coherent fixture H1")
    equal(w2 * rho * w2.H, h2, "coherent fixture H2")
    dephased1, dephased2 = s.diag(c1, d), s.diag(c2, d)
    epsilon = R(1, 16)
    isolated = I4 / 4 + epsilon * (matrix_unit(0, 2) + matrix_unit(2, 0))
    spread = isolated + epsilon * (matrix_unit(2, 3) + matrix_unit(3, 2))

    states = {
        "coherent_h1": (h1, 2, 16, 1, R(71, 450), [0, 0, R(1, 5), R(4, 5)], s.Integer(0)),
        "coherent_h2": (h2, 2, 16, 1, R(53, 450), [0, 0, R(1, 5), R(4, 5)], s.Integer(0)),
        "dephased_h1": (dephased1, 0, 6, 3, s.Integer(0), [R(7, 10), R(2, 15), R(1, 10), R(1, 15)], R(1, 15)),
        "dephased_h2": (dephased2, 0, 6, 3, s.Integer(0), [R(1, 10), R(11, 15), R(1, 10), R(1, 15)], R(1, 15)),
        "isolated": (isolated, 1, 10, 2, R(1, 128), [R(3, 16), R(5, 16), R(1, 4), R(1, 4)], R(3, 16)),
        "spread": (spread, 2, 16, 1, R(1, 128), [(4-s.sqrt(2))/16, (4+s.sqrt(2))/16, R(1, 4), R(1, 4)], (4-s.sqrt(2))/16),
    }

    print("[exact] reconstructing event algebra", flush=True)
    event_algebra = algebra_data([p0, p1])
    assert event_algebra["generated_algebra_dimension"] == 5
    assert event_algebra["commutant_dimension"] == 5
    results = {}
    for name, (h, k_dimension, algebra_dimension, commutant_dimension, derivative_expected, spectrum, minimum) in states.items():
        print(f"[exact] {name}: exact commutant and bicommutant systems", flush=True)
        f, active = h[:2, 2:], h[2:, 2:]
        k_columns = f.H.row_join(active * f.H)
        k_rank = k_columns.rank()
        assert k_rank == k_dimension
        derivative_generator = q * h - h * q
        equal(derivative_generator.H, -derivative_generator, "skew-adjoint formal generator")
        derivative = s.simplify(s.trace(q * (derivative_generator * h - h * derivative_generator)))
        scalar_equal(derivative, 2 * s.trace(f.H * f), "response derivative formula")
        scalar_equal(derivative, derivative_expected, "frozen response derivative")
        algebra = algebra_data([p0, p1, h])
        assert algebra["generated_algebra_dimension"] == algebra_dimension
        assert algebra["commutant_dimension"] == commutant_dimension
        for kernel_vector in active.nullspace():
            equal(f * kernel_vector, s.zeros(2, 1), "positivity implies F ker D=0")
        results[name] = {
            "state": encode_matrix(h),
            "cross_block_rank": f.rank(),
            "K_columns_Fdagger_DFdagger": encode_matrix(k_columns),
            "K_dimension": k_rank,
            "record_weight": str(s.simplify(s.trace(q * h))),
            "formal_response_derivative": str(derivative),
            "derivative_identity_exact": True,
            "positivity_F_kernel_D_zero": True,
            "spectrum": certify_spectrum(h, spectrum, minimum, minimum != 0),
            **algebra,
        }

    print("[exact] coherent support and polar pairings", flush=True)
    pairing = {}
    s_mode = s.diag(1, -1, 1, -1)
    equal(s_mode * q * s_mode.H, q, "S fixes Q")
    assert clean(s_mode * p1 * s_mode.H - p1) != ZERO4
    for name, h, w, m, f in (("coherent_h1", h1, w1, m1, f1), ("coherent_h2", h2, w2, m2, f2)):
        equal(s_mode * h * s_mode.H, h, "S fixes coherent H")
        reduced = algebra_data([h, q])
        assert reduced["generated_algebra_dimension"] == 8
        assert reduced["commutant_dimension"] == 2
        support_from_h = clean(R(25, 4) * (h - h * h))
        equal(support_from_h, w * w.H, "support recovered from H polynomial")
        equal(support_from_h**2, support_from_h, "support projector")
        equal(support_from_h * h, h, "support acts identically on H")
        assert support_from_h.rank() == h.rank() == 2
        equal(support_from_h[:2, :2], m * m.H, "current support determines M Mdagger")
        positive_factor = s.diag(s.sqrt(f[0, 0]**2), s.sqrt(f[1, 1]**2))
        assert positive_factor[0, 0].is_positive is True
        assert positive_factor[1, 1].is_positive is True
        equal(positive_factor**2, f.H * f, "polar positive-factor square")
        polar_pairing = clean(f * positive_factor.inv())
        equal(polar_pairing.H * polar_pairing, I2, "polar pairing isometry")
        equal(polar_pairing, I2, "frozen coherent polar pairing")
        pairing[name] = {
            "support_polynomial": "(25/4)*(H-H^2)",
            "support_projector": encode_matrix(support_from_h),
            "record_compression": encode_matrix(support_from_h[:2, :2]),
            "polar_pairing": encode_matrix(polar_pairing),
            "positive_polar_factor": encode_matrix(positive_factor),
            "H_Q_algebra": reduced,
        }

    print("[exact] writer phase and continuous-sector controls", flush=True)
    m0 = s.Matrix([[R(1, 2), -R(1, 3)], [0, R(2, 3)]])
    v0 = s.Matrix([[7, -2], [2, 7]]) / s.sqrt(53)
    denominator = 6 * s.sqrt(43 + 12 * s.sqrt(11))
    dout = s.Matrix([[23+6*s.sqrt(11), 8], [8, 20+6*s.sqrt(11)]]) / denominator
    din = s.Matrix([[27+6*s.sqrt(11), 6], [6, 16+6*s.sqrt(11)]]) / denominator
    equal(dout**2, I2 - m0*m0.H, "Dout square")
    equal(din**2, I2 - m0.H*m0, "Din square")
    equal(dout*m0, m0*din, "defect intertwining")
    equal(v0.H*v0, I2, "V0 unitary")
    polar_positive = clean(v0.H*m0)
    equal(polar_positive, polar_positive.H, "M0 positive polar factor Hermitian")
    assert polar_positive[0, 0].is_positive is True and s.simplify(polar_positive.det()).is_positive is True
    local = dout.row_join(m0).col_join((-v0*m0.H).row_join(v0*din))
    equal(local.H*local, I4, "fixed writer unitary")
    transformed_local = s_mode*local*s_mode.H
    scalar_equal(transformed_local[0, 0], local[0, 0], "writer diagonal fixes global phase")
    assert local[0, 0].is_positive is True
    scalar_equal(local[0, 3], -R(1, 3), "nonzero inter-mode writer entry")
    scalar_equal(transformed_local[0, 3], R(1, 3), "S reverses writer entry")
    global_sign_overlap = unitary_choi_overlap(local, -local)
    scalar_equal(global_sign_overlap, 1, "-L is the same unitary channel")
    swap = ZERO2.row_join(I2).col_join(I2.row_join(ZERO2))
    phase_pi, phase_half_pi = s.diag(-1, -1, 1, 1), s.diag(s.I, s.I, 1, 1)
    pi_overlap = unitary_choi_overlap(swap, phase_pi*swap*phase_pi.H)
    half_pi_overlap = unitary_choi_overlap(swap, phase_half_pi*swap*phase_half_pi.H)
    scalar_equal(pi_overlap, 1, "swap channel invariant under discrete sign")
    scalar_equal(half_pi_overlap, 0, "swap channel changes under quarter phase")
    z = s.Symbol("z", nonzero=True)
    phase_z, inverse_phase_z = s.diag(z, z, 1, 1), s.diag(1/z, 1/z, 1, 1)
    for operator in (dephased1, dephased2, p0, p1, q):
        equal(phase_z*operator*inverse_phase_z, operator, "full dephased tuple phase invariance")

    print("[exact] CPTP reset exception", flush=True)
    reset_kraus = [matrix_unit(i, j)/s.sqrt(2) for i in (0, 1) for j in range(4)]
    equal(sum((operator.H*operator for operator in reset_kraus), ZERO4), I4, "reset trace preservation")
    # Column vectorization gives the standard input-tensor-output Choi matrix.
    reset_choi = s.zeros(16)
    for operator in reset_kraus:
        vector = s.Matrix([operator[i, j] for j in range(4) for i in range(4)])
        reset_choi += vector*vector.H
    equal(reset_choi, s.kronecker_product(I4, q/2), "reset positive Choi matrix")
    assert reset_choi.rank() == 8
    assert all(value in (0, R(1, 2)) for value in reset_choi.diagonal())
    reset_inputs = {}
    for name, state_specification in states.items():
        h = state_specification[0]
        reset_output = sum((operator*h*operator.H for operator in reset_kraus), ZERO4)
        equal(reset_output, q/2, "reset to normalized record projector")
        scalar_equal(s.trace(q*reset_output), 1, "reset changes record mass")
        reset_inputs[name] = {"before": str(s.trace(q*h)), "after": "1"}
    equal(phase_z*(q/2)*inverse_phase_z, q/2, "reset output phase invariance")

    return {
        "status": "PASS",
        "method": "independent exact SymPy reconstruction; matrix-unit commutant and bicommutant kernels; no production imports",
        "contract_commit": CONTRACT_COMMIT,
        "scientific_source_commit": SOURCE_COMMIT,
        "sympy_version": s.__version__,
        "events": {"P0": encode_matrix(p0), "P1": encode_matrix(p1), "Q": encode_matrix(q), "Q_recovered_from_losses": True, "algebra": event_algebra},
        "states": results,
        "coherent_support_and_polar_pairing": pairing,
        "phase_controls": {
            "S": encode_matrix(s_mode),
            "S_fixes_both_coherent_H_and_Q": True,
            "S_fails_to_fix_P1": True,
            "writer_fixed_positive_diagonal": str(local[0, 0]),
            "writer_flipped_entry_before": "-1/3",
            "writer_flipped_entry_after": "1/3",
            "writer_cannot_be_fixed_up_to_global_phase": True,
            "minus_writer_normalized_choi_overlap": str(global_sign_overlap),
            "swap_pi_phase_normalized_choi_overlap": str(pi_overlap),
            "swap_half_pi_phase_normalized_choi_overlap": str(half_pi_overlap),
            "dephased_full_tuple_invariant_under_all_relative_phases": True,
            "phase_verification": "diag(z,z,1,1) X diag(1/z,1/z,1,1)=X for all nonzero z; unitary subgroup z=exp(i theta)",
        },
        "CPTP_reset_exception": {
            "kraus_count": len(reset_kraus),
            "kraus_operators": [encode_matrix(operator) for operator in reset_kraus],
            "trace_preserving_exact": True,
            "choi_identity": "J=I4 tensor (Q/2)",
            "choi_rank": 8,
            "choi_eigenvalues": {"0": 8, "1/2": 8},
            "complete_positivity_exact": True,
            "common_unitary_covariance_proof": "R_(U Q Udagger)(U X Udagger)=Tr(X) U Q Udagger/2=U R_Q(X) Udagger",
            "record_weights": reset_inputs,
            "scope": "supplied diagnostic nonunitary channel, not an inherited native operation",
        },
        "no_finite_parameter_dynamics_executed": True,
        "native_bridge": "NOT_DERIVED",
        "physical_result_claimed": False,
        "scientific_breakthrough": False,
        "scope": "Six contracted states only; algebraic witnesses and diagnostic controls do not establish a state-to-generator operation, a unique writer selector, or native invocation.",
    }


if __name__ == "__main__":
    result = main()
    output = Path(__file__).with_name("exact_results.json")
    output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(f"[exact] PASS; wrote {output.name}", flush=True)
