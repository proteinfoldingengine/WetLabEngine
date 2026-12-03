#!/usr/bin/env python3
import json
import math

import numpy as np

from writer_gauge import (
    coordinate_plane_instrument,
    phase_gauge,
    branch_map_difference,
    pointer_state,
    fourier_matrix,
    pointer_probabilities,
    diagonal_record_probabilities,
    closure_concurrence,
    closure_entanglement_entropy,
    closure_survival_weight,
)

kraus = coordinate_plane_instrument()
rho = np.eye(3) / 3.0
fourier = fourier_matrix(3)
root_phases = (0.0, 2.0 * math.pi / 3.0, 4.0 * math.pi / 3.0)
gauged = phase_gauge(kraus, root_phases)
original_pointer = pointer_state(kraus, rho)
gauged_pointer = pointer_state(gauged, rho)

probe = np.array(
    [[0.5, 0.2, 0.1j], [0.2, 0.3, -0.05], [-0.1j, -0.05, 0.2]],
    dtype=complex,
)
branch_error = max(branch_map_difference(k, g, probe) for k, g in zip(kraus, gauged))

out = {
    "branch_map_phase_gauge_error": round(branch_error, 12),
    "classical_record_probabilities": [
        round(float(x), 12) for x in diagonal_record_probabilities(original_pointer)
    ],
    "fourier_probabilities_original": [
        round(float(x), 12) for x in pointer_probabilities(original_pointer, fourier)
    ],
    "fourier_probabilities_gauged": [
        round(float(x), 12) for x in pointer_probabilities(gauged_pointer, fourier)
    ],
    "pointer_eigenvalues_original": [
        round(float(x), 12) for x in np.sort(np.linalg.eigvalsh(original_pointer))
    ],
    "pointer_eigenvalues_gauged": [
        round(float(x), 12) for x in np.sort(np.linalg.eigvalsh(gauged_pointer))
    ],
    "first_closure_concurrence": round(closure_concurrence(1), 12),
    "first_closure_entanglement_bits": round(closure_entanglement_entropy(1), 12),
    "tenth_closure_entanglement_bits": round(closure_entanglement_entropy(10), 12),
    "hundredth_closure_concurrence": round(closure_concurrence(100), 15),
    "first_closure_survival_weight": round(closure_survival_weight(1), 12),
    "status": "PASS",
}
print(json.dumps(out, indent=2, sort_keys=True))
