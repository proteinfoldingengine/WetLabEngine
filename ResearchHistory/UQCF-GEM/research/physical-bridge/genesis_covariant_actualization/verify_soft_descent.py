#!/usr/bin/env python3
"""Frozen numerical checks for soft holonomy descent and cyclic record compression."""
from __future__ import annotations

import json
import math
import numpy as np

from soft_descent import (
    archive_dimensions,
    closure_projectors,
    cumulative_residue,
    holonomy_order,
    orientation_operator,
    qutrit_holonomy,
    reachable_residues,
    soft_descent,
    superoperator_spectrum,
)


def rf(value: float) -> float:
    return float(f"{value:.12g}")


def main() -> None:
    h = qutrit_holonomy()
    _, p1, p2 = closure_projectors()
    eta = 0.5

    soft_spectrum = superoperator_spectrum(h, eta)
    exact_spectrum = superoperator_spectrum(h, 0.0)
    orient = orientation_operator(h)
    angle = (h + h.conj().T) / 2.0

    p1_soft = soft_descent(h, p1, eta)
    p2_soft = soft_descent(h, p2, eta)
    p1_defect = float(np.linalg.norm(p1_soft @ p1_soft - p1_soft))
    p2_defect = float(np.linalg.norm(p2_soft @ p2_soft - p2_soft))

    order = holonomy_order(h, max_order=48)
    assert order == 24
    word_a = (1, 1, -1)
    word_b = (1, -1, 1)
    residue_a = cumulative_residue(word_a, order)
    residue_b = cumulative_residue(word_b, order)
    assert residue_a == residue_b == 1

    result = {
        "status": "PASS",
        "eta": eta,
        "soft_superoperator_unit_eigenvalues": int(sum(abs(x - 1.0) < 1e-10 for x in soft_spectrum)),
        "soft_superoperator_eta_eigenvalues": int(sum(abs(x - eta) < 1e-10 for x in soft_spectrum)),
        "soft_superoperator_determinant": rf(float(np.prod(soft_spectrum))),
        "exact_pinching_rank": int(sum(abs(x) > 1e-10 for x in exact_spectrum)),
        "centrality_after_20_steps": rf(eta**20),
        "angle_fixed_error": rf(float(np.linalg.norm(soft_descent(h, angle, eta) - angle))),
        "orientation_fixed_error": rf(float(np.linalg.norm(soft_descent(h, orient, eta) - orient))),
        "p1_half_descent_projector_defect": rf(p1_defect),
        "p2_half_descent_projector_defect": rf(p2_defect),
        "holonomy_order": order,
        "reachable_residues_by_depth_23": len(reachable_residues(order, max_depth=23)),
        "histories_through_depth_23": 2**24 - 1,
        "collision_residue": residue_a,
        "archive_dimensions": archive_dimensions(order=order, fiber_dimension=3),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
