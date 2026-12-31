#!/usr/bin/env python3
from __future__ import annotations

import json
import math
import numpy as np

from record_tradeoff import (
    block_algebra_dimension,
    central_completion_dimension,
    idempotence_defect,
    nested_history_amplitude,
    pinch,
    qutrit_holonomy_records,
)


def round_float(value: float) -> float:
    return float(f"{value:.12g}")


def main() -> None:
    p0, p1, p2 = qutrit_holonomy_records()
    d1 = pinch(p0, p1)
    d2 = pinch(p0, p2)

    nested0 = np.diag([1.0, 1.0, 1.0, 0.0])
    nested1 = np.diag([1.0, 1.0, 0.0, 0.0])
    nested2 = np.diag([1.0, 0.0, 0.0, 0.0])
    forward = nested_history_amplitude([nested0, nested1, nested2])
    reverse = nested_history_amplitude([nested2, nested1, nested0])

    comm01 = float(np.linalg.norm(p0 @ p1 - p1 @ p0))
    comm02 = float(np.linalg.norm(p0 @ p2 - p2 @ p0))
    comm12 = float(np.linalg.norm(p1 @ p2 - p2 @ p1))

    checks = {
        "comm01": abs(comm01 - math.sqrt(2.0) / 2.0),
        "comm02": abs(comm02 - 2.0 / 3.0),
        "comm12": abs(comm12 - 2.0 / 3.0),
        "defect1": abs(idempotence_defect(d1) - math.sqrt(2.0) / 4.0),
        "defect2": abs(idempotence_defect(d2) - 2.0 * math.sqrt(2.0) / 9.0),
        "nested_order_gap": float(np.linalg.norm(forward - reverse)),
        "nested_terminal": float(np.linalg.norm(forward - nested2)),
    }
    for name, value in checks.items():
        assert value < 1e-12, (name, value)

    hdim, adim = central_completion_dimension(64, 3)
    result = {
        "status": "PASS",
        "qutrit_block_algebra_dimension": block_algebra_dimension(3, 2),
        "commutator_norm_p0_p1": round_float(comm01),
        "commutator_norm_p0_p2": round_float(comm02),
        "commutator_norm_p1_p2": round_float(comm12),
        "pinched_p1_spectrum": [round_float(x) for x in np.linalg.eigvalsh(d1)],
        "pinched_p2_spectrum": [round_float(x) for x in np.linalg.eigvalsh(d2)],
        "pinched_p1_idempotence_defect": round_float(idempotence_defect(d1)),
        "pinched_p2_idempotence_defect": round_float(idempotence_defect(d2)),
        "persistent_nested_order_gap": round_float(checks["nested_order_gap"]),
        "history_count_depth3_k4": 64,
        "minimum_hilbert_dimension_for_64_qutrit_histories": hdim,
        "minimum_algebra_dimension_for_64_qutrit_histories": adim,
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
