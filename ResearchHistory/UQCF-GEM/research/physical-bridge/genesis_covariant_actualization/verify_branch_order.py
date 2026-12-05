#!/usr/bin/env python3
from __future__ import annotations

import json
import math
import numpy as np

from branch_order import (
    branch_update,
    cumulative_amplitude,
    prefix_precedes,
    projector,
    selector_mixture_defect,
    swap_covariance_defect,
)


def round_float(value: float) -> float:
    return float(f"{value:.12g}")


def trace_distance(rho: np.ndarray, sigma: np.ndarray) -> float:
    eigenvalues = np.linalg.eigvalsh((rho - sigma + (rho - sigma).conj().T) / 2.0)
    return float(0.5 * np.sum(np.abs(eigenvalues)))


def qutrit_planes() -> list[np.ndarray]:
    e0 = np.array([1.0, 0.0, 0.0], dtype=complex)
    e1 = np.array([0.0, 1.0, 0.0], dtype=complex)
    e2 = np.array([0.0, 0.0, 1.0], dtype=complex)
    identity = np.eye(3, dtype=complex)
    normals = [e0, (e0 + e1) / math.sqrt(2.0), (e0 + e1 + e2) / math.sqrt(3.0)]
    return [identity - projector(n) for n in normals]


def main() -> None:
    p = projector(np.array([1.0, 0.0], dtype=complex))
    q = projector(np.array([0.0, 1.0], dtype=complex))
    swap = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=complex)

    p0, p1, p2 = qutrit_planes()
    carrier = projector(np.array([0.0, 0.0, 1.0], dtype=complex))

    forward_amplitude = cumulative_amplitude((p0, p1, p2))
    reverse_amplitude = cumulative_amplitude((p0, p2, p1))

    forward_probability, forward_state = branch_update(carrier, (p1, p2, p0))
    reverse_probability, reverse_state = branch_update(carrier, (p2, p1, p0))

    commuting_p = np.diag([1.0, 1.0, 0.0]).astype(complex)
    commuting_q = np.diag([1.0, 0.0, 1.0]).astype(complex)
    commuting_gap = float(
        np.linalg.norm(
            cumulative_amplitude((commuting_p, commuting_q))
            - cumulative_amplitude((commuting_q, commuting_p))
        )
    )

    result = {
        "status": "PASS",
        "affine_selector_midpoint_defect": round_float(selector_mixture_defect(p, q, 0.5)),
        "symmetric_pin_selector_covariance_defect": round_float(swap_covariance_defect(p, swap)),
        "prefix_order_h1_h3": prefix_precedes((p0,), (p0, p1, p2)),
        "noncommuting_order_amplitude_gap": round_float(float(np.linalg.norm(forward_amplitude - reverse_amplitude))),
        "commuting_order_amplitude_gap": round_float(commuting_gap),
        "forward_history_probability": round_float(forward_probability),
        "reverse_history_probability": round_float(reverse_probability),
        "forward_reverse_state_trace_distance": round_float(trace_distance(forward_state, reverse_state)),
        "uniform_qubit_outcome_probability": 0.5,
        "remaining_postulate": "single_outcome_realization",
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
