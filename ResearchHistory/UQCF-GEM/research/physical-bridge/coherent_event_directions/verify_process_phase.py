#!/usr/bin/env python3
"""Frozen checks for phase-bearing process provenance and coherent recombination."""
from __future__ import annotations

import json
import math
import numpy as np

from process_phase import (
    algebra_rank,
    branch_cp_superoperator,
    coherent_port,
    loop_amplitude,
    projector,
)

TOL = 1e-12


def rounded(value: float) -> float:
    return float(f"{value:.12g}")


def main() -> None:
    p = projector(np.array([1.0, 0.0], dtype=complex))
    q = projector(np.array([1.0, 1.0], dtype=complex))
    r_plus = projector(np.array([1.0, 1.0j], dtype=complex))
    r_minus = projector(np.array([1.0, -1.0j], dtype=complex))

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
    bargmann_plus = complex(np.trace(p @ q @ r_plus))
    bargmann_minus = complex(np.trace(p @ q @ r_minus))

    m_plus = loop_amplitude(p, q, r_plus)
    m_minus = loop_amplitude(p, q, r_minus)
    cp_error = float(
        np.linalg.norm(
            branch_cp_superoperator(m_plus) - branch_cp_superoperator(m_minus)
        )
    )
    out_plus = m_plus @ p @ m_plus.conj().T
    out_minus = m_minus @ p @ m_minus.conj().T
    state_error = float(np.linalg.norm(out_plus - out_minus))
    branch_probability = float(np.trace(out_plus).real)

    dark = coherent_port(m_plus, m_minus, math.pi / 2)
    bright = coherent_port(m_plus, m_minus, -math.pi / 2)
    dark_norm = float(np.linalg.norm(dark))
    bright_probability = float(np.trace(bright @ p @ bright.conj().T).real)

    values = {
        "algebra_ranks": [
            algebra_rank([p]),
            algebra_rank([p, q]),
            algebra_rank([p, q, r_plus]),
            algebra_rank([p, q, r_minus]),
        ],
        "bargmann_phase_minus": rounded(float(np.angle(bargmann_minus))),
        "bargmann_phase_plus": rounded(float(np.angle(bargmann_plus))),
        "branch_cp_map_error": rounded(cp_error),
        "branch_probability": rounded(branch_probability),
        "bright_port_probability": rounded(bright_probability),
        "dark_port_norm": rounded(dark_norm),
        "edge_overlaps_minus": [rounded(value) for value in overlaps_minus],
        "edge_overlaps_plus": [rounded(value) for value in overlaps_plus],
        "loop_amplitude_minus": [
            rounded(float(m_minus[0, 0].real)),
            rounded(float(m_minus[0, 0].imag)),
        ],
        "loop_amplitude_plus": [
            rounded(float(m_plus[0, 0].real)),
            rounded(float(m_plus[0, 0].imag)),
        ],
        "same_actualized_state_error": rounded(state_error),
        "status": "PASS",
    }

    assert values["algebra_ranks"] == [2, 4, 4, 4]
    assert max(abs(value - 0.5) for value in overlaps_plus + overlaps_minus) < TOL
    assert abs(np.angle(bargmann_plus) - math.pi / 4) < TOL
    assert abs(np.angle(bargmann_minus) + math.pi / 4) < TOL
    assert cp_error < TOL
    assert state_error < TOL
    assert abs(branch_probability - 1.0 / 8.0) < TOL
    assert dark_norm < TOL
    assert abs(bright_probability - 1.0 / 4.0) < TOL

    print(json.dumps(values, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
