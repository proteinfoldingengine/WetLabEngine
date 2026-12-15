#!/usr/bin/env python3
"""Frozen finite checks for closure-triggered holonomy descent."""
from __future__ import annotations

import json
import math
import numpy as np

from closure_descent import (
    commutant_dimension,
    hermitian_part,
    holonomy_noncentrality,
    loop_holonomy,
    orientation_operator,
    projector,
    spectral_pinching,
)

TOL = 1e-10


def rounded(value: float) -> float:
    return float(f"{value:.12g}")


def main() -> None:
    e0 = np.array([1.0, 0.0, 0.0], dtype=complex)
    e1 = np.array([0.0, 1.0, 0.0], dtype=complex)
    e2 = np.array([0.0, 0.0, 1.0], dtype=complex)
    identity = np.eye(3, dtype=complex)
    p0 = identity - projector(e0)
    p1 = identity - projector((e0 + e1) / math.sqrt(2.0))
    p2 = identity - projector((e0 + e1 + e2) / math.sqrt(3.0))

    h2 = loop_holonomy([p0, p1])
    h3 = loop_holonomy([p0, p1, p2])
    h3_reverse = h3.conj().T
    angle = hermitian_part(h3)
    orientation = orientation_operator(h3)

    p1_pinched = spectral_pinching(h3, p1)
    p2_pinched = spectral_pinching(h3, p2)
    p1_defect = float(np.linalg.norm(p1_pinched @ p1_pinched - p1_pinched))
    p2_defect = float(np.linalg.norm(p2_pinched @ p2_pinched - p2_pinched))

    checks = {
        "two_record_noncentrality": holonomy_noncentrality(h2, p0),
        "three_record_noncentrality_error": abs(
            holonomy_noncentrality(h3, p0) - (math.sqrt(3.0) - 1.0) / 2.0
        ),
        "holonomy_pinching_idempotence": float(
            np.linalg.norm(
                spectral_pinching(h3, spectral_pinching(h3, p1))
                - spectral_pinching(h3, p1)
            )
        ),
        "holonomy_fixed": float(np.linalg.norm(spectral_pinching(h3, h3) - h3)),
        "angle_orientation_blind": float(
            np.linalg.norm(hermitian_part(h3) - hermitian_part(h3_reverse))
        ),
        "orientation_reversal": float(
            np.linalg.norm(orientation_operator(h3_reverse) + orientation)
        ),
        "p1_defect_error": abs(p1_defect - math.sqrt(34.0) / 16.0),
        "p2_defect_error": abs(p2_defect - 2.0 * math.sqrt(3.0) / 9.0),
    }
    for name, value in checks.items():
        assert value < TOL, (name, value)

    result = {
        "active_block_dimension": 5,
        "angle_commutant_dimension": commutant_dimension(angle),
        "dimension": 3,
        "holonomy_commutant_dimension": commutant_dimension(h3),
        "orientation_commutant_dimension": commutant_dimension(orientation),
        "p1_pinched_projector_defect": rounded(p1_defect),
        "p1_pinched_spectrum": [rounded(x) for x in np.linalg.eigvalsh(p1_pinched)],
        "p2_pinched_projector_defect": rounded(p2_defect),
        "p2_pinched_spectrum": [rounded(x) for x in np.linalg.eigvalsh(p2_pinched)],
        "retained_rank": 2,
        "status": "PASS",
        "three_record_noncentrality": rounded(holonomy_noncentrality(h3, p0)),
        "two_record_noncentrality": rounded(holonomy_noncentrality(h2, p0)),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
