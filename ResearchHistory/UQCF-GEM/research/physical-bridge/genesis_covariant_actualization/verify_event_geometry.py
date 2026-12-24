#!/usr/bin/env python3
"""Frozen checks for event-pair transport and metric-shadow holonomy."""
from __future__ import annotations

import json
import math
import numpy as np

from event_geometry import (
    bargmann_invariant,
    canonical_transport,
    fubini_study_distance,
    projector,
    support_projector,
    triangle_holonomy,
)

TOL = 1e-12


def norm(x: np.ndarray) -> float:
    return float(np.linalg.norm(x))


def rounded(x: float) -> float:
    return float(f"{x:.12g}")


def phase_on_ray(p: np.ndarray, u: np.ndarray) -> float:
    values, vectors = np.linalg.eigh(p)
    vector = vectors[:, np.argmax(values)]
    return float(np.angle(np.vdot(vector, u @ vector)))


def main() -> None:
    p = projector([1, 0])
    q = projector([1, 1])
    r_plus = projector([1, 1j])
    r_minus = projector([1, -1j])

    u_pq = canonical_transport(p, q)
    u_qp = canonical_transport(q, p)
    support = support_projector(p, q)
    generator = (q @ p - p @ q) / math.sqrt(0.25)

    h_plus = triangle_holonomy(p, q, r_plus)
    h_minus = triangle_holonomy(p, q, r_minus)

    overlaps_plus = [
        float(np.trace(p @ q).real),
        float(np.trace(q @ r_plus).real),
        float(np.trace(r_plus @ p).real),
    ]
    overlaps_minus = [
        float(np.trace(p @ q).real),
        float(np.trace(q @ r_minus).real),
        float(np.trace(r_minus @ p).real),
    ]

    rho = np.diag([0.6, 0.3, 0.1]).astype(complex)
    record = projector([1, 1, 0])
    stabilizer = np.diag([1, 1j, 1]).astype(complex)
    stabilizer_input_error = norm(stabilizer @ rho @ stabilizer.conj().T - rho)
    stabilizer_record_shift = norm(stabilizer @ record @ stabilizer.conj().T - record)

    checks = {
        "transport_unitarity": norm(u_pq.conj().T @ u_pq - np.eye(2)),
        "transport_maps_ray": norm(u_pq @ p @ u_pq.conj().T - q),
        "transport_reverse": norm(u_qp - u_pq.conj().T),
        "generator_square": norm(generator @ generator + support),
        "support_identity": norm((u_pq - np.eye(2)) @ (np.eye(2) - support)),
        "equal_edge_metric": norm(np.array(overlaps_plus) - np.array(overlaps_minus)),
        "plus_bargmann_phase": abs(np.angle(bargmann_invariant(p, q, r_plus)) - math.pi / 4),
        "minus_bargmann_phase": abs(np.angle(bargmann_invariant(p, q, r_minus)) + math.pi / 4),
        "plus_holonomy_phase": abs(phase_on_ray(p, h_plus) + math.pi / 4),
        "minus_holonomy_phase": abs(phase_on_ray(p, h_minus) - math.pi / 4),
        "stabilizer_fixes_state": stabilizer_input_error,
    }
    for name, value in checks.items():
        assert value < TOL, (name, value)
    assert stabilizer_record_shift > 0.9, stabilizer_record_shift

    result = {
        "status": "PASS",
        "pair_overlap": rounded(float(np.trace(p @ q).real)),
        "pair_fubini_study_distance": rounded(fubini_study_distance(p, q)),
        "transport_map_error": rounded(checks["transport_maps_ray"]),
        "transport_reverse_error": rounded(checks["transport_reverse"]),
        "generator_square_error": rounded(checks["generator_square"]),
        "equal_metric_triangle_overlaps": [rounded(x) for x in overlaps_plus],
        "metric_triangle_difference": rounded(checks["equal_edge_metric"]),
        "bargmann_phase_plus": rounded(float(np.angle(bargmann_invariant(p, q, r_plus)))),
        "bargmann_phase_minus": rounded(float(np.angle(bargmann_invariant(p, q, r_minus)))),
        "holonomy_phase_plus": rounded(phase_on_ray(p, h_plus)),
        "holonomy_phase_minus": rounded(phase_on_ray(p, h_minus)),
        "state_stabilizer_input_error": rounded(stabilizer_input_error),
        "state_stabilizer_record_shift": rounded(stabilizer_record_shift),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
