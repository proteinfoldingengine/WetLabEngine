"""Finite relative-commutant controls for Genesis event records."""
from __future__ import annotations

import numpy as np

TOL = 1e-10


def _projector(vector: np.ndarray) -> np.ndarray:
    vector = np.asarray(vector, dtype=complex)
    vector = vector / np.linalg.norm(vector)
    return np.outer(vector, vector.conj())


def active_qutrit_projectors() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Rank-two qutrit projectors from the noncentral-holonomy control."""
    basis = np.eye(3, dtype=complex)
    normals = (
        basis[:, 0],
        (basis[:, 0] + basis[:, 1]) / np.sqrt(2.0),
        (basis[:, 0] + basis[:, 1] + basis[:, 2]) / np.sqrt(3.0),
    )
    identity = np.eye(3, dtype=complex)
    return tuple(identity - _projector(normal) for normal in normals)  # type: ignore[return-value]


def coordinate_plane_projectors() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    identity = np.eye(3, dtype=complex)
    out = []
    for index in range(3):
        projector = identity.copy()
        projector[index, index] = 0.0
        out.append(projector)
    return tuple(out)  # type: ignore[return-value]


def coordinate_plane_kraus() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    return tuple(projector / np.sqrt(2.0) for projector in coordinate_plane_projectors())  # type: ignore[return-value]


def _matrix_rank(matrices: list[np.ndarray], tol: float = TOL) -> int:
    if not matrices:
        return 0
    columns = np.column_stack([matrix.reshape(-1) for matrix in matrices])
    return int(np.linalg.matrix_rank(columns, tol))


def _append_if_independent(basis: list[np.ndarray], candidate: np.ndarray, tol: float = TOL) -> bool:
    before = _matrix_rank(basis, tol)
    after = _matrix_rank([*basis, candidate], tol)
    if after > before:
        basis.append(candidate)
        return True
    return False


def generated_algebra_basis(generators: tuple[np.ndarray, ...], tol: float = TOL) -> list[np.ndarray]:
    if not generators:
        raise ValueError("at least one generator is required")
    dimension = generators[0].shape[0]
    if any(operator.shape != (dimension, dimension) for operator in generators):
        raise ValueError("all generators must be square matrices of equal size")

    basis: list[np.ndarray] = [np.eye(dimension, dtype=complex)]
    for operator in generators:
        _append_if_independent(basis, operator, tol)
        _append_if_independent(basis, operator.conj().T, tol)

    changed = True
    while changed:
        changed = False
        snapshot = basis[:]
        for left in snapshot:
            for right in snapshot:
                if _append_if_independent(basis, left @ right, tol):
                    changed = True
                    if len(basis) == dimension * dimension:
                        return basis
    return basis


def algebra_dimension(generators: tuple[np.ndarray, ...], tol: float = TOL) -> int:
    return len(generated_algebra_basis(generators, tol))


def commutant_dimension(generators: tuple[np.ndarray, ...], tol: float = TOL) -> int:
    if not generators:
        raise ValueError("at least one generator is required")
    dimension = generators[0].shape[0]
    identity = np.eye(dimension, dtype=complex)
    equations = []
    for operator in generators:
        equations.append(np.kron(identity, operator) - np.kron(operator.T, identity))
    stacked = np.vstack(equations)
    return int(dimension * dimension - np.linalg.matrix_rank(stacked, tol))


def max_pair_commutator_norm(operators: tuple[np.ndarray, ...]) -> float:
    maximum = 0.0
    for left_index, left in enumerate(operators):
        for right in operators[left_index + 1 :]:
            maximum = max(maximum, float(np.linalg.norm(left @ right - right @ left)))
    return maximum


def embed_with_multiplicity(operators: tuple[np.ndarray, ...], multiplicity: int) -> tuple[np.ndarray, ...]:
    if multiplicity < 1:
        raise ValueError("multiplicity must be positive")
    identity = np.eye(multiplicity, dtype=complex)
    return tuple(np.kron(operator, identity) for operator in operators)


def heisenberg_channel(kraus: tuple[np.ndarray, ...], observable: np.ndarray) -> np.ndarray:
    return sum(
        (operator.conj().T @ observable @ operator for operator in kraus),
        np.zeros_like(observable, dtype=complex),
    )


def partial_trace_system(state: np.ndarray, system_dim: int, record_dim: int) -> np.ndarray:
    expected = system_dim * record_dim
    if state.shape != (expected, expected):
        raise ValueError("state dimension does not match system and record dimensions")
    reshaped = state.reshape(system_dim, record_dim, system_dim, record_dim)
    return np.einsum("aiaj->ij", reshaped)


def selective_product_record_state(
    system_state: np.ndarray,
    record_state: np.ndarray,
    outcome: int,
) -> np.ndarray:
    kraus = coordinate_plane_kraus()
    if outcome < 0 or outcome >= len(kraus):
        raise ValueError("invalid outcome")
    extended = np.kron(kraus[outcome], np.eye(record_state.shape[0], dtype=complex))
    branch = extended @ np.kron(system_state, record_state) @ extended.conj().T
    probability = float(np.trace(branch).real)
    if probability <= TOL:
        raise ValueError("zero-probability branch")
    branch /= probability
    return partial_trace_system(branch, system_state.shape[0], record_state.shape[0])


def record_capacity_profile(active_dim: int, record_dim: int) -> dict[str, int]:
    if active_dim < 1 or record_dim < 1:
        raise ValueError("dimensions must be positive")
    ambient = active_dim * record_dim
    return {
        "ambient_dim": ambient,
        "active_algebra_dim": active_dim * active_dim,
        "record_algebra_dim": record_dim * record_dim,
        "joint_algebra_dim": ambient * ambient,
        "orthogonal_record_labels": record_dim,
    }
