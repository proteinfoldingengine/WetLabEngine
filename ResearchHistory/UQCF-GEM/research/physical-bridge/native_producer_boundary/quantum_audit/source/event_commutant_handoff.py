"""Event-selected multiplicity and writer/commutant incompatibility controls."""
from __future__ import annotations

import math
import numpy as np

TOL = 1e-10


def projector_onto(vector: np.ndarray) -> np.ndarray:
    vector = np.asarray(vector, dtype=complex)
    vector = vector / np.linalg.norm(vector)
    return np.outer(vector, vector.conj())


def primitive_event_tuple(record_blocks: int, theta: float = math.pi / 4) -> tuple[np.ndarray, ...]:
    """Two primitive corank-one events per latent two-dimensional record block."""
    if record_blocks < 1:
        raise ValueError("record_blocks must be positive")
    dim = 2 * record_blocks + 2
    eye = np.eye(dim, dtype=complex)
    out: list[np.ndarray] = []
    for block in range(record_blocks):
        i = 2 * block
        n0 = eye[:, i]
        n1 = math.cos(theta) * eye[:, i] + math.sin(theta) * eye[:, i + 1]
        out.append(eye - projector_onto(n0))
        out.append(eye - projector_onto(n1))
    return tuple(out)


def _matrix_rank(matrices: list[np.ndarray], tol: float = TOL) -> int:
    if not matrices:
        return 0
    columns = np.column_stack([matrix.reshape(-1) for matrix in matrices])
    return int(np.linalg.matrix_rank(columns, tol))


def generated_algebra_basis(generators: tuple[np.ndarray, ...], tol: float = TOL) -> list[np.ndarray]:
    if not generators:
        raise ValueError("at least one generator is required")
    dim = generators[0].shape[0]
    basis: list[np.ndarray] = [np.eye(dim, dtype=complex)]

    def add(candidate: np.ndarray) -> bool:
        before = _matrix_rank(basis, tol)
        after = _matrix_rank([*basis, candidate], tol)
        if after > before:
            basis.append(candidate)
            return True
        return False

    for generator in generators:
        add(generator)
        add(generator.conj().T)

    changed = True
    while changed:
        changed = False
        snapshot = basis[:]
        for left in snapshot:
            for right in snapshot:
                if add(left @ right):
                    changed = True
                    if len(basis) == dim * dim:
                        return basis
    return basis


def algebra_dimension(generators: tuple[np.ndarray, ...], tol: float = TOL) -> int:
    return len(generated_algebra_basis(generators, tol))


def commutant_basis(generators: tuple[np.ndarray, ...], tol: float = TOL) -> list[np.ndarray]:
    if not generators:
        raise ValueError("at least one generator is required")
    dim = generators[0].shape[0]
    eye = np.eye(dim, dtype=complex)
    equations = [
        np.kron(eye, operator) - np.kron(operator.T, eye)
        for operator in generators
    ]
    stacked = np.vstack(equations)
    _, singular, vh = np.linalg.svd(stacked)
    rank = int(np.sum(singular > tol))
    null = vh[rank:].conj().T
    return [null[:, i].reshape(dim, dim) for i in range(null.shape[1])]


def commutant_dimension(generators: tuple[np.ndarray, ...], tol: float = TOL) -> int:
    return len(commutant_basis(generators, tol))


def intersection_dimension(
    space_a: list[np.ndarray], space_b: list[np.ndarray], tol: float = TOL
) -> int:
    a = np.column_stack([matrix.reshape(-1) for matrix in space_a])
    b = np.column_stack([matrix.reshape(-1) for matrix in space_b])
    joined = np.column_stack([a, b])
    return int(
        np.linalg.matrix_rank(a, tol)
        + np.linalg.matrix_rank(b, tol)
        - np.linalg.matrix_rank(joined, tol)
    )


def center_dimension(generators: tuple[np.ndarray, ...], tol: float = TOL) -> int:
    return intersection_dimension(
        generated_algebra_basis(generators, tol),
        commutant_basis(generators, tol),
        tol,
    )


def commutator_graph_components(
    events: tuple[np.ndarray, ...], tol: float = TOL
) -> list[tuple[int, ...]]:
    count = len(events)
    adjacency = [[] for _ in range(count)]
    for i in range(count):
        for j in range(i + 1, count):
            if np.linalg.norm(events[i] @ events[j] - events[j] @ events[i]) > tol:
                adjacency[i].append(j)
                adjacency[j].append(i)

    seen: set[int] = set()
    components: list[tuple[int, ...]] = []
    for start in range(count):
        if start in seen:
            continue
        stack = [start]
        seen.add(start)
        component: list[int] = []
        while stack:
            i = stack.pop()
            component.append(i)
            for j in adjacency[i]:
                if j not in seen:
                    seen.add(j)
                    stack.append(j)
        components.append(tuple(sorted(component)))
    return sorted(components)


def common_fixed_projector(
    events: tuple[np.ndarray, ...], tol: float = TOL
) -> np.ndarray:
    dim = events[0].shape[0]
    stacked = np.vstack(
        [np.eye(dim, dtype=complex) - event for event in events]
    )
    _, singular, vh = np.linalg.svd(stacked)
    rank = int(np.sum(singular > tol))
    basis = vh[rank:].conj().T
    return basis @ basis.conj().T


def loss_span_projector(
    events: tuple[np.ndarray, ...],
    indices: tuple[int, ...],
    tol: float = TOL,
) -> np.ndarray:
    dim = events[0].shape[0]
    vectors: list[np.ndarray] = []
    eye = np.eye(dim, dtype=complex)
    for idx in indices:
        loss = eye - events[idx]
        values, basis = np.linalg.eigh((loss + loss.conj().T) / 2)
        for column, value in enumerate(values):
            if value > tol:
                vectors.append(basis[:, column])
    matrix = np.column_stack(vectors)
    q, _ = np.linalg.qr(matrix)
    rank = np.linalg.matrix_rank(matrix, tol)
    q = q[:, :rank]
    return q @ q.conj().T


def closure_contraction() -> np.ndarray:
    return np.array([[1 / 2, -1 / 3], [0, 2 / 3]], dtype=complex)


def positive_sqrt(matrix: np.ndarray, tol: float = TOL) -> np.ndarray:
    hermitian = (matrix + matrix.conj().T) / 2
    values, vectors = np.linalg.eigh(hermitian)
    if float(np.min(values)) < -tol:
        raise ValueError("matrix is not positive semidefinite")
    values = np.maximum(values, 0.0)
    return vectors @ np.diag(np.sqrt(values)) @ vectors.conj().T


def polar_factors(matrix: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    positive = positive_sqrt(matrix.conj().T @ matrix)
    unitary = matrix @ np.linalg.inv(positive)
    return unitary, positive


def oriented_complement(matrix: np.ndarray) -> np.ndarray:
    unitary, positive = polar_factors(matrix)
    defect = positive_sqrt(
        np.eye(matrix.shape[0], dtype=complex) - positive @ positive
    )
    return unitary @ defect


def julia_unitary(matrix: np.ndarray) -> np.ndarray:
    eye = np.eye(matrix.shape[0], dtype=complex)
    d_in = positive_sqrt(eye - matrix.conj().T @ matrix)
    d_out = positive_sqrt(eye - matrix @ matrix.conj().T)
    return np.block(
        [[matrix, d_out], [d_in, -matrix.conj().T]]
    )


def oriented_handoff_unitary() -> np.ndarray:
    """4x4 unitary in domain order [active, ancilla], codomain [record, successor]."""
    matrix = closure_contraction()
    unitary, _ = polar_factors(matrix)
    block_transport = np.block(
        [
            [np.eye(2, dtype=complex), np.zeros((2, 2), dtype=complex)],
            [np.zeros((2, 2), dtype=complex), unitary],
        ]
    )
    return block_transport @ julia_unitary(matrix)


def local_writer_fixed_order() -> np.ndarray:
    """4x4 writer on one fixed space ordered [record, active]."""
    swap = np.block(
        [
            [np.zeros((2, 2), dtype=complex), np.eye(2, dtype=complex)],
            [np.eye(2, dtype=complex), np.zeros((2, 2), dtype=complex)],
        ]
    )
    return oriented_handoff_unitary() @ swap


def record_projector(record_blocks: int, block: int) -> np.ndarray:
    dim = 2 * record_blocks + 2
    if block < 0 or block >= record_blocks:
        raise ValueError("invalid block")
    out = np.zeros((dim, dim), dtype=complex)
    i = 2 * block
    out[i : i + 2, i : i + 2] = np.eye(2)
    return out


def active_projector(record_blocks: int) -> np.ndarray:
    dim = 2 * record_blocks + 2
    out = np.zeros((dim, dim), dtype=complex)
    out[-2:, -2:] = np.eye(2)
    return out


def global_writer(record_blocks: int, target_block: int) -> np.ndarray:
    """Writer that is identity on old record blocks and couples target+active."""
    dim = 2 * record_blocks + 2
    if target_block < 0 or target_block >= record_blocks:
        raise ValueError("invalid target_block")
    indices = [
        2 * target_block,
        2 * target_block + 1,
        dim - 2,
        dim - 1,
    ]
    writer = np.eye(dim, dtype=complex)
    local = local_writer_fixed_order()
    for r_local, r_global in enumerate(indices):
        for c_local, c_global in enumerate(indices):
            writer[r_global, c_global] = local[r_local, c_local]
    return writer


def swap_record_blocks(
    record_blocks: int, first: int, second: int
) -> np.ndarray:
    dim = 2 * record_blocks + 2
    perm = list(range(dim))
    for offset in range(2):
        left = 2 * first + offset
        right = 2 * second + offset
        perm[left], perm[right] = perm[right], perm[left]
    out = np.zeros((dim, dim), dtype=complex)
    for old, new in enumerate(perm):
        out[new, old] = 1.0
    return out


def result_packet() -> dict[str, float | int | list[list[int]]]:
    events1 = primitive_event_tuple(1)
    events2 = primitive_event_tuple(2)
    writer1 = global_writer(1, 0)
    writer2_second = global_writer(2, 1)
    matrix = closure_contraction()
    successor = oriented_complement(matrix)

    packet: dict[str, float | int | list[list[int]]] = {
        "one_record_hilbert_dimension": 4,
        "one_record_event_algebra_dimension": algebra_dimension(events1),
        "one_record_commutant_dimension": commutant_dimension(events1),
        "one_record_center_dimension": center_dimension(events1),
        "one_record_noncommutation_components": [
            list(component)
            for component in commutator_graph_components(events1)
        ],
        "one_record_common_fixed_rank": int(
            round(np.trace(common_fixed_projector(events1)).real)
        ),
        "writer_augmented_algebra_dimension": algebra_dimension(
            (*events1, writer1)
        ),
        "writer_augmented_commutant_dimension": commutant_dimension(
            (*events1, writer1)
        ),
        "writer_unitarity_error": float(
            np.linalg.norm(writer1.conj().T @ writer1 - np.eye(4))
        ),
        "writer_record_from_active_rank": int(
            np.linalg.matrix_rank(writer1[:2, 2:], TOL)
        ),
        "writer_record_from_active_det_abs": float(
            abs(np.linalg.det(writer1[:2, 2:]))
        ),
        "writer_record_from_active_error": float(
            np.linalg.norm(writer1[:2, 2:] - matrix)
        ),
        "writer_successor_from_active_error": float(
            np.linalg.norm(writer1[2:, 2:] - successor)
        ),
        "two_record_hilbert_dimension": 6,
        "two_record_event_algebra_dimension": algebra_dimension(events2),
        "two_record_commutant_dimension": commutant_dimension(events2),
        "two_record_center_dimension": center_dimension(events2),
        "two_record_noncommutation_components": [
            list(component)
            for component in commutator_graph_components(events2)
        ],
        "two_record_common_fixed_rank": int(
            round(np.trace(common_fixed_projector(events2)).real)
        ),
        "second_writer_preserves_first_record_commutator": float(
            np.linalg.norm(
                writer2_second @ record_projector(2, 0)
                - record_projector(2, 0) @ writer2_second
            )
        ),
        "second_writer_unitarity_error": float(
            np.linalg.norm(
                writer2_second.conj().T @ writer2_second - np.eye(6)
            )
        ),
        "minimum_dimension_two_persistent_records_plus_active": 6,
    }

    swap = swap_record_blocks(2, 0, 1)
    q0 = record_projector(2, 0)
    q1 = record_projector(2, 1)
    packet["record_swap_maps_q0_to_q1_error"] = float(
        np.linalg.norm(swap @ q0 @ swap.conj().T - q1)
    )
    packet["record_swap_fixes_active_error"] = float(
        np.linalg.norm(
            swap @ active_projector(2) @ swap.conj().T
            - active_projector(2)
        )
    )
    packet["symmetric_fresh_record_orbit_size"] = 2
    return packet
