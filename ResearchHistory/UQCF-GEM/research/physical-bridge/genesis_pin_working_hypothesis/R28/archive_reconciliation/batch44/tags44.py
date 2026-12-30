"""Batch 44. What a fixed binary tag reader sees at different uses.

Independent finite-dimensional reconstruction from records 1899 and 1900.
The sign-reversed map and reader optimization are extra controls.
No frozen implementation is called. Run python tags44.py with NumPy.
"""
import json
import numpy as np


def outer(x, y=None):
    return np.outer(x, (x if y is None else y).conj())


def check(x, y):
    np.testing.assert_allclose(x, y, atol=2e-13, rtol=0)


def tag(rho):
    return rho.reshape(5, 2, 5, 2).trace(axis1=1, axis2=3)


def distance(diff):
    check(diff, diff.conj().T)
    return np.abs(np.linalg.eigvalsh(diff)).sum() / 2


def control():
    o, one, protected, three, f = np.eye(5)
    z, x = np.eye(2)
    c = 1 / np.sqrt(2)
    a, b, d = c*(one-three), c*(one+f), c*(one+three)
    s, A, B, D, F = (np.kron(i, j) for i, j in
                     [(o, z), (a, z), (b, x), (d, z), (f, z)])
    v, w = c*(A+B), c*(A-B)
    writer = np.column_stack((s, v))
    check(writer.T @ writer, np.eye(2))
    # Four matrix units suffice by linearity, including complex coherences.
    logical = [outer(u, h) for u in np.eye(2) for h in np.eye(2)]
    for matrix in logical:
        stopped = tag(writer @ matrix @ writer.T)
        reconstructed = np.array([[o@stopped@o, o@stopped@a/c],
                                  [a@stopped@o/c, np.trace(stopped)-o@stopped@o]])
        check(reconstructed, matrix)
    delta = logical[1] + logical[2]  # difference of the + and - phase states
    start = writer @ delta @ writer.T
    check(distance(tag(start)), c)
    reader = outer(c*(o + (d+f+a)/np.sqrt(3)))
    blind = outer(c*(o + d))
    gap = lambda diff: np.trace(reader @ diff)
    check(gap(tag(start)), c/np.sqrt(3))
    check(np.trace(blind @ tag(start)), 0)
    basis = np.column_stack((v, D, F, w))
    eye = np.eye(10)
    anchor = outer(A) + outer(D) + outer(F)
    all_runs = []
    for sign in (1, -1):
        # The same unitary is used each time within each run.
        target = np.column_stack((sign*D, F, A, B))
        U = target @ basis.T + eye - basis @ basis.T
        check(U.T @ U, eye)
        check(U @ s, s)
        for old in z, x:
            check(U @ np.kron(protected, old), np.kron(protected, old))
        damp = [(eye-outer(B))@U, outer(D, B)@U]
        check(sum(k.T@k for k in damp), eye)
        current = [writer @ m @ writer.T for m in logical]
        run = []
        for j in range(1, 14):
            current = [sum(k@m@k.T for k in damp) for m in current]
            joint_diff = current[1] + current[2]
            check(np.trace(anchor @ current[3]), 1)
            check(distance(joint_diff), c**((j-1)//3))
            if j <= 3:
                iso = np.column_stack((s, sign*(D, F, A)[j-1]))
                for m, expected in zip(current, logical):
                    check(m, iso @ expected @ iso.T)
                diff = tag(joint_diff)
                check(distance(diff), 1)
                check(gap(diff), sign/np.sqrt(3))
                check(np.trace(blind @ diff), sign if j == 1 else 0)
                run.append(diff)
            if j == 4:
                check(np.linalg.norm(anchor@current[2]@s)**2, 0.5)
                check(np.linalg.norm(anchor@np.linalg.matrix_power(U, 4)@v)**2, 0.5)
        # Worst signed gap <= mean gap <= trace distance of mean difference.
        check(distance(sum(run)/3), 1/np.sqrt(3))
        check(c*run[-1], sign*tag(start))
        all_runs.append(np.array(run))
    check(sum(all_runs), 0)
    # Independent mixed-state check. Same populations, nonreal coherence.
    phase = (3+4j)/5
    rho = [np.array([[0.5, k*phase.conjugate()/4], [k*phase/4, 0.5]])
           for k in (1, -1)]
    for m in rho:
        check(np.linalg.eigvalsh(m), [0.25, 0.75])
    diff = rho[0] - rho[1]
    check(np.diag(diff), 0)
    stopped = tag(writer @ diff @ writer.T)
    check(distance(stopped), c/2)
    mr = outer(c*(o + phase*(d+f+a)/np.sqrt(3)))
    mixed = []
    for h in (d, f, a):
        V = np.column_stack((o, h))
        out = V@diff@V.T
        check(distance(out), 0.5)
        check(np.trace(mr@out), 0.5/np.sqrt(3))
        mixed.append(out)
    check(c*mixed[-1], stopped)
    check(distance(sum(mixed)/3), 0.5/np.sqrt(3))
    return dict(stopped_tag_phase_distance="1/sqrt(2)",
                logical_matrix_units_checked=len(logical),
                exact_uses_per_map=3, uses_tested_per_map=13,
                damped_use4_anchor_population=1,
                damped_use4_squared_anchored_coherence="1/2",
                unitary_use4_anchor_population="1/2",
                distance_each_of_first_three=1,
                maximin_signed_gap_fixed_reader_known_orientation="1/sqrt(3)",
                same_reader_stopped_gap="1/sqrt(6)",
                initially_blind_effect_gaps=[0, 1, 0, 0],
                maximin_signed_gap_both_orientations=0,
                mixed_equal_population_distance_stopped="1/(2 sqrt(2))",
                mixed_equal_population_maximin="1/(2 sqrt(3))")


if __name__ == '__main__':
    print(json.dumps(control(), indent=2))
