"""Native qutrit readout and coherent-writer bounds for a subnormalized predictive state."""
from __future__ import annotations

import numpy as np


def _positive_sqrt(matrix: np.ndarray, tolerance: float = 1e-12) -> np.ndarray:
    matrix = np.asarray(matrix, dtype=complex)
    hermitian = (matrix + matrix.conj().T) / 2.0
    eigenvalues, eigenvectors = np.linalg.eigh(hermitian)
    if float(np.min(eigenvalues)) < -tolerance:
        raise ValueError("matrix is not positive semidefinite")
    eigenvalues = np.maximum(eigenvalues, 0.0)
    return eigenvectors @ np.diag(np.sqrt(eigenvalues)) @ eigenvectors.conj().T


def closure_contraction() -> np.ndarray:
    """Exact active-plane closure amplitude used in the Genesis controls."""
    return np.array([[1 / 2, -1 / 3], [0, 2 / 3]], dtype=complex)


def active_event_projectors() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Return the original rank-two qutrit event projectors P0,P1,P2."""
    e0 = np.array([1.0, 0.0, 0.0], dtype=complex)
    e1 = np.array([0.0, 1.0, 0.0], dtype=complex)
    e2 = np.array([0.0, 0.0, 1.0], dtype=complex)
    normals = (
        e0,
        (e0 + e1) / np.sqrt(2.0),
        (e0 + e1 + e2) / np.sqrt(3.0),
    )
    identity = np.eye(3, dtype=complex)
    return tuple(identity - np.outer(n, n.conj()) for n in normals)  # type: ignore[return-value]


def full_qutrit_closure_amplitude() -> np.ndarray:
    """Ordered qutrit branch B=P0 P2 P1 P0 whose active block is M."""
    p0, p1, p2 = active_event_projectors()
    return p0 @ p2 @ p1 @ p0


def canonical_qutrit_lift(tau: np.ndarray, tolerance: float = 1e-12) -> np.ndarray:
    """Embed a subnormalized real-symmetric active state into the original qutrit.

    The missing trace is stored in the qutrit anchor direction e0.
    """
    tau = np.asarray(tau, dtype=complex)
    if tau.shape != (2, 2):
        raise ValueError("tau must be 2 by 2")
    if np.linalg.norm(tau - tau.conj().T) > tolerance:
        raise ValueError("tau must be Hermitian")
    eigenvalues = np.linalg.eigvalsh(tau)
    if float(np.min(eigenvalues)) < -tolerance:
        raise ValueError("tau must be positive semidefinite")
    trace = float(np.trace(tau).real)
    if trace < -tolerance or trace > 1.0 + tolerance:
        raise ValueError("tau must have trace in [0,1]")
    lifted = np.zeros((3, 3), dtype=complex)
    lifted[0, 0] = 1.0 - trace
    lifted[1:, 1:] = tau
    return lifted


def event_readings(lifted: np.ndarray) -> np.ndarray:
    """Expectations of the three native event projectors on a lifted state."""
    lifted = np.asarray(lifted, dtype=complex)
    if lifted.shape != (3, 3):
        raise ValueError("lifted state must be 3 by 3")
    return np.array(
        [float(np.trace(projector @ lifted).real) for projector in active_event_projectors()]
    )


def reconstruct_active_state(readings: np.ndarray) -> np.ndarray:
    """Recover tau=[[a,b],[b,d]] from native projector expectations.

    For y_j=Tr(P_j rho_hat):
        p=a+d=y0,
        d=2 y1-1,
        b=1-(3/2)y2,
        a=p-d.
    """
    y0, y1, y2 = np.asarray(readings, dtype=float)
    d = 2.0 * y1 - 1.0
    a = y0 - d
    b = 1.0 - 1.5 * y2
    return np.array([[a, b], [b, d]], dtype=complex)


def active_block(lifted: np.ndarray) -> np.ndarray:
    lifted = np.asarray(lifted, dtype=complex)
    if lifted.shape != (3, 3):
        raise ValueError("lifted state must be 3 by 3")
    return lifted[1:, 1:].copy()


def defect_matrix(contraction: np.ndarray) -> np.ndarray:
    contraction = np.asarray(contraction, dtype=complex)
    if contraction.ndim != 2 or contraction.shape[0] != contraction.shape[1]:
        raise ValueError("contraction must be square")
    identity = np.eye(contraction.shape[1], dtype=complex)
    delta = identity - contraction.conj().T @ contraction
    delta = (delta + delta.conj().T) / 2.0
    if float(np.min(np.linalg.eigvalsh(delta))) < -1e-12:
        raise ValueError("operator is not a contraction")
    return delta


def minimal_coherent_writer_dimension(contraction: np.ndarray, tolerance: float = 1e-12) -> int:
    """Minimum codomain dimension of an isometry whose active block is M.

    If V=[R;M] is an isometry, then R^*R=I-M^*M. Therefore the
    complement must have dimension at least rank(I-M^*M), and this is attainable.
    """
    contraction = np.asarray(contraction, dtype=complex)
    return contraction.shape[0] + int(np.linalg.matrix_rank(defect_matrix(contraction), tolerance))


def qutrit_absorbing_channel_kraus(contraction: np.ndarray, tolerance: float = 1e-12) -> tuple[np.ndarray, ...]:
    """CPTP qutrit channel implementing tau -> M tau M* with lost weight at e0.

    This is a state-level normalized completion. Rank-two defect requires two
    active-to-anchor Kraus rows in addition to the block-diagonal survival Kraus.
    """
    contraction = np.asarray(contraction, dtype=complex)
    if contraction.shape != (2, 2):
        raise ValueError("this qutrit lift requires a 2 by 2 active contraction")
    delta = defect_matrix(contraction)
    eigenvalues, eigenvectors = np.linalg.eigh(delta)

    survival = np.zeros((3, 3), dtype=complex)
    survival[0, 0] = 1.0
    survival[1:, 1:] = contraction
    kraus = [survival]

    for index, eigenvalue in enumerate(eigenvalues):
        if float(eigenvalue) <= tolerance:
            continue
        vector = eigenvectors[:, index]
        row = np.sqrt(float(eigenvalue)) * vector.conj()
        defect_kraus = np.zeros((3, 3), dtype=complex)
        defect_kraus[0, 1:] = row
        kraus.append(defect_kraus)
    return tuple(kraus)


def apply_channel(kraus_operators: tuple[np.ndarray, ...], state: np.ndarray) -> np.ndarray:
    state = np.asarray(state, dtype=complex)
    return sum(k @ state @ k.conj().T for k in kraus_operators)


def next_success_weight_from_readings(readings: np.ndarray) -> float:
    """Absolute next-success branch weight from the native event expectations.

    For E_S=M^*M and y_j=Tr(P_j rho_hat),
        Tr(E_S tau)=y0/4 + 11 y1/18 + y2/2 - 23/36.
    """
    y0, y1, y2 = np.asarray(readings, dtype=float)
    return float(y0 / 4.0 + 11.0 * y1 / 18.0 + y2 / 2.0 - 23.0 / 36.0)


def kraus_linear_rank(kraus_operators: tuple[np.ndarray, ...], tolerance: float = 1e-12) -> int:
    """Linear/Kraus rank of the supplied representation via vectorized operators."""
    if not kraus_operators:
        return 0
    columns = np.column_stack(
        [np.asarray(k, dtype=complex).reshape(-1, order="F") for k in kraus_operators]
    )
    return int(np.linalg.matrix_rank(columns, tolerance))


def result_packet() -> dict[str, object]:
    tau = np.array([[0.19, -0.07], [-0.07, 0.31]], dtype=complex)
    lifted = canonical_qutrit_lift(tau)
    readings = event_readings(lifted)
    recovered = reconstruct_active_state(readings)

    m = closure_contraction()
    branch = full_qutrit_closure_amplitude()
    delta = defect_matrix(m)
    kraus = qutrit_absorbing_channel_kraus(m)
    evolved = apply_channel(kraus, lifted)
    expected = canonical_qutrit_lift(m @ tau @ m.conj().T)

    return {
        "lift_trace": float(np.trace(lifted).real),
        "native_readings": [float(x) for x in readings],
        "reconstruction_error": float(np.linalg.norm(recovered - tau)),
        "anchor_weight": float(lifted[0, 0].real),
        "defect_rank": int(np.linalg.matrix_rank(delta, 1e-12)),
        "defect_determinant": float(np.linalg.det(delta).real),
        "minimum_coherent_writer_dimension": minimal_coherent_writer_dimension(m),
        "absorbing_channel_kraus_count": len(kraus),
        "absorbing_channel_kraus_rank": kraus_linear_rank(kraus),
        "absorbing_channel_tp_error": float(
            np.linalg.norm(sum(k.conj().T @ k for k in kraus) - np.eye(3))
        ),
        "absorbing_lift_update_error": float(np.linalg.norm(evolved - expected)),
        "next_success_weight_from_readings": next_success_weight_from_readings(readings),
        "next_success_weight_direct": float(np.trace(m.conj().T @ m @ tau).real),
        "native_closure_weight": float(np.trace(branch.conj().T @ branch @ lifted).real),
        "native_closure_active_block_error": float(np.linalg.norm(branch[1:, 1:] - m)),
        "scale_readout_gap_control": 0.4,
    }
