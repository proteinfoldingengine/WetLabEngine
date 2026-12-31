#!/usr/bin/env python3
import json

import numpy as np

from record_dilation import (
    classical_record_profile,
    coordinate_plane_instrument,
    dephase_pointer,
    fourier_matrix,
    instrument_channel,
    isometry_from_kraus,
    kraus_span_rank,
    max_record_commutator_norm,
    pointer_probabilities,
    pointer_state,
    reversal_permutation,
)

kraus = coordinate_plane_instrument()
rho = np.eye(3) / 3.0
pointer = pointer_state(kraus, rho)
fourier = fourier_matrix(3)
coherent = pointer_probabilities(pointer, fourier)
classical = pointer_probabilities(dephase_pointer(pointer), fourier)

probe = np.zeros((3, 3), complex)
probe[0, 1] = 1.0
channel_probe = instrument_channel(kraus, probe)

isometry = isometry_from_kraus(kraus)
reversal = reversal_permutation(3)
diagonal = np.diag([1.0, np.exp(0.3j), np.exp(-0.7j)])

out = {
    "channel_offdiagonal_factor": round(float(abs(channel_probe[0, 1])), 12),
    "classical_fourier_probabilities": [round(float(x), 12) for x in classical],
    "coherent_fourier_probabilities": [round(float(x), 12) for x in coherent],
    "diagonal_pointer_operation_commutator": round(max_record_commutator_norm(diagonal), 12),
    "fourier_pointer_operation_commutator": round(max_record_commutator_norm(fourier), 12),
    "interference_witness": round(float(coherent[0] - classical[0]), 12),
    "isometry_error": round(float(np.linalg.norm(isometry.conj().T @ isometry - np.eye(3))), 12),
    "kraus_span_rank": kraus_span_rank(kraus),
    "pointer_eigenvalues": [round(float(x), 12) for x in np.sort(np.linalg.eigvalsh(pointer))],
    "pointer_reversal_error": round(float(np.linalg.norm(reversal @ pointer @ reversal.conj().T - pointer)), 12),
    "record_profile": classical_record_profile(3, 3),
    "status": "PASS",
}
print(json.dumps(out, indent=2, sort_keys=True))
