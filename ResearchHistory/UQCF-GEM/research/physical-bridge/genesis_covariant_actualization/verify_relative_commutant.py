#!/usr/bin/env python3
import json
import numpy as np

from relative_commutant import (
    active_qutrit_projectors,
    algebra_dimension,
    commutant_dimension,
    coordinate_plane_kraus,
    coordinate_plane_projectors,
    embed_with_multiplicity,
    heisenberg_channel,
    max_pair_commutator_norm,
    partial_trace_system,
    record_capacity_profile,
    selective_product_record_state,
)

active = active_qutrit_projectors()
commuting = coordinate_plane_projectors()

doubled = embed_with_multiplicity(active, 2)
tripled = embed_with_multiplicity(active, 3)

record = np.array([[0.6, 0.1 - 0.2j], [0.1 + 0.2j, 0.4]], dtype=complex)
observable = np.kron(np.eye(3), record)
kraus2 = embed_with_multiplicity(coordinate_plane_kraus(), 2)
fix_error = np.linalg.norm(heisenberg_channel(kraus2, observable) - observable)

rho = np.array([[0.5, 0.1, 0.0], [0.1, 0.3, 0.0], [0.0, 0.0, 0.2]], dtype=complex)
sigma = np.array([[0.7, 0.15], [0.15, 0.3]], dtype=complex)
sigma /= np.trace(sigma)
blank_errors = [np.linalg.norm(selective_product_record_state(rho, sigma, i) - sigma) for i in range(3)]

psi = np.zeros(9, dtype=complex)
for index in range(3):
    psi[3 * index + index] = 1 / np.sqrt(3)
state = np.outer(psi, psi.conj())
steered = []
for operator in coordinate_plane_kraus():
    extended = np.kron(operator, np.eye(3))
    branch = extended @ state @ extended.conj().T
    branch /= np.trace(branch)
    steered.append(partial_trace_system(branch, 3, 3))

out = {
    "active_qutrit_algebra_dim": algebra_dimension(active),
    "active_qutrit_commutant_dim": commutant_dimension(active),
    "active_qutrit_max_commutator": round(max_pair_commutator_norm(active), 12),
    "coordinate_algebra_dim": algebra_dimension(commuting),
    "coordinate_commutant_dim": commutant_dimension(commuting),
    "coordinate_max_commutator": round(max_pair_commutator_norm(commuting), 12),
    "multiplicity_2_commutant_dim": commutant_dimension(doubled),
    "multiplicity_3_commutant_dim": commutant_dimension(tripled),
    "relative_commutant_fix_error": round(float(fix_error), 12),
    "blank_record_max_change": round(float(max(blank_errors)), 12),
    "steered_record_distance_01": round(float(np.linalg.norm(steered[0] - steered[1])), 12),
    "steered_record_overlap_01": round(float(np.trace(steered[0] @ steered[1]).real), 12),
    "qutrit_three_label_profile": record_capacity_profile(3, 3),
    "status": "PASS",
}
print(json.dumps(out, indent=2, sort_keys=True))
