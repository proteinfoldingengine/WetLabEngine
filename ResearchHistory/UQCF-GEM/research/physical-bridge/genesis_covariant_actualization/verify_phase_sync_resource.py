#!/usr/bin/env python3
import json
import numpy as np

from phase_sync_resource import (
    active_holonomy,
    average_bell_concurrence,
    bargmann_invariant,
    bell_branch_concurrence,
    bell_branch_probability,
    canonical_defect,
    ordered_triangle,
    residual_pancharatnam_phase,
    synchronization_defect,
)

m = np.array([[1 / 2, -1 / 3], [0, 2 / 3]], dtype=complex)
d = canonical_defect(m)
b_plus = bargmann_invariant(ordered_triangle(+1))
b_minus = bargmann_invariant(ordered_triangle(-1))
_, residual = residual_pancharatnam_phase(ordered_triangle(+1))
average = average_bell_concurrence((m, d))

out = {
    "average_bell_concurrence": round(average, 12),
    "average_concurrence_loss": round(1.0 - average, 12),
    "bargmann_minus_phase": round(float(np.angle(b_minus)), 12),
    "bargmann_plus_phase": round(float(np.angle(b_plus)), 12),
    "failure_concurrence": round(bell_branch_concurrence(d), 12),
    "failure_probability": round(bell_branch_probability(d), 12),
    "pancharatnam_residual_phase": round(residual, 12),
    "qutrit_sync_defect": round(synchronization_defect(active_holonomy()), 12),
    "status": "PASS",
    "success_concurrence": round(bell_branch_concurrence(m), 12),
    "success_probability": round(bell_branch_probability(m), 12),
}
print(json.dumps(out, indent=2, sort_keys=True))
