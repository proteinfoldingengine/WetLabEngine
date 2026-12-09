import math
import numpy as np

from weak_ray import branch_update, effect, kraus, projector, sequential_update


def partial_transpose_second(rho: np.ndarray, d: int) -> np.ndarray:
    return rho.reshape(d, d, d, d).transpose(0, 3, 2, 1).reshape(d * d, d * d)


def test_maximally_mixed_branch_retains_full_rank_quantum_record() -> None:
    d = 3
    eta = 0.4
    p = projector(np.array([1.0, 0.0, 0.0], dtype=complex))
    rho = np.eye(d, dtype=complex) / d

    density, sigma = branch_update(rho, p, eta)

    assert math.isclose(density, 1.0, rel_tol=0.0, abs_tol=1e-12)
    assert np.allclose(sigma, np.diag([0.6, 0.2, 0.2]), atol=1e-12)
    assert np.linalg.matrix_rank(sigma, tol=1e-12) == d
    assert np.linalg.norm(sigma @ p - p @ sigma) < 1e-12


def test_two_nonorthogonal_events_leave_order_sensitive_same_object_memory() -> None:
    d = 3
    eta = 0.5
    rho = np.eye(d, dtype=complex) / d
    p = projector(np.array([1.0, 0.0, 0.0], dtype=complex))
    q = projector(np.array([1.0, 1.0, 0.0], dtype=complex))

    _, sigma_pq = sequential_update(rho, [p, q], eta)
    _, sigma_qp = sequential_update(rho, [q, p], eta)

    order_distance = np.linalg.norm(sigma_pq - sigma_qp)
    assert math.isclose(order_distance, 1.0 / 9.0, rel_tol=0.0, abs_tol=1e-12)

    density_r_from_pq, _ = branch_update(sigma_pq, p, eta)
    density_r_from_qp, _ = branch_update(sigma_qp, p, eta)
    assert math.isclose(
        abs(density_r_from_pq - density_r_from_qp),
        1.0 / 12.0,
        rel_tol=0.0,
        abs_tol=1e-12,
    )


def test_unsharp_branch_is_not_entanglement_breaking() -> None:
    d = 2
    eta = 0.5
    p = projector(np.array([1.0, 0.0], dtype=complex))
    bell = np.array([1.0, 0.0, 0.0, 1.0], dtype=complex) / math.sqrt(2)
    rho_bell = np.outer(bell, bell.conj())

    k = kraus(p, eta)
    filtered = np.kron(k, np.eye(d)) @ rho_bell @ np.kron(k, np.eye(d)).conj().T
    filtered /= np.trace(filtered).real
    pt = partial_transpose_second(filtered, d)
    eigenvalues = np.linalg.eigvalsh(pt)

    assert eigenvalues[0] < -0.35
    assert np.linalg.matrix_rank(k, tol=1e-12) == d


def test_joint_density_factorizes_through_conditional_quantum_state() -> None:
    d = 3
    eta = 0.35
    rho = np.diag([0.6, 0.3, 0.1]).astype(complex)
    p = projector(np.array([1.0, 0.0, 0.0], dtype=complex))
    q = projector(np.array([1.0, 1.0, 0.0], dtype=complex))

    density_p, sigma_p = branch_update(rho, p, eta)
    density_q_given_p, _ = branch_update(sigma_p, q, eta)

    kp = kraus(p, eta)
    kq = kraus(q, eta)
    direct_joint = np.trace(kq @ kp @ rho @ kp.conj().T @ kq.conj().T).real

    assert math.isclose(density_p * density_q_given_p, direct_joint, rel_tol=0.0, abs_tol=1e-12)
    assert np.allclose(effect(p, eta), kp.conj().T @ kp, atol=1e-12)


def test_same_latest_event_retains_different_quantum_provenance() -> None:
    d = 3
    eta = 0.5
    rho = np.eye(d, dtype=complex) / d
    p = projector(np.array([1.0, 0.0, 0.0], dtype=complex))
    q = projector(np.array([1.0, 1.0, 0.0], dtype=complex))
    r = projector(np.array([0.0, 0.0, 1.0], dtype=complex))

    _, sigma_pq = sequential_update(rho, [p, q], eta)
    _, sigma_qp = sequential_update(rho, [q, p], eta)
    density_r_pq, sigma_pqr = branch_update(sigma_pq, r, eta)
    density_r_qp, sigma_qpr = branch_update(sigma_qp, r, eta)

    assert math.isclose(density_r_pq, 11.0 / 18.0, rel_tol=0.0, abs_tol=1e-12)
    assert math.isclose(density_r_qp, 11.0 / 18.0, rel_tol=0.0, abs_tol=1e-12)
    assert math.isclose(
        np.linalg.norm(sigma_pqr - sigma_qpr),
        1.0 / 11.0,
        rel_tol=0.0,
        abs_tol=1e-12,
    )

    density_p_after_pqr, _ = branch_update(sigma_pqr, p, eta)
    density_p_after_qpr, _ = branch_update(sigma_qpr, p, eta)
    assert math.isclose(
        density_p_after_qpr - density_p_after_pqr,
        3.0 / 44.0,
        rel_tol=0.0,
        abs_tol=1e-12,
    )
