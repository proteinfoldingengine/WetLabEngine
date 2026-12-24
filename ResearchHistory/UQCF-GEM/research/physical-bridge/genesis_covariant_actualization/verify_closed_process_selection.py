#!/usr/bin/env python3
"""Frozen exact checks for closed-process consistency versus actuality."""
from __future__ import annotations

import json
import numpy as np

from closed_process_selection import (
    all_words,
    entropy_rate_bits,
    finite_history_entropy_bits,
    fixed_words_under_cycle,
    max_cyclic_invariance_error,
    max_marginal_consistency_error,
    mixing_eigenvalues,
    stationary_distribution,
    transition_matrix,
    word_probability,
)


def round_float(value: float) -> float:
    return float(f"{value:.12g}")


def main() -> None:
    transition = transition_matrix()
    stationary = stationary_distribution()
    length = 4
    words = list(all_words(length))
    eigenvalues = mixing_eigenvalues()

    checks = {
        "row_normalization": float(np.max(np.abs(np.sum(transition, axis=1) - 1.0))),
        "stationarity": float(np.linalg.norm(stationary @ transition - stationary)),
        "marginal_consistency": max_marginal_consistency_error(6),
        "cyclic_invariance": max_cyclic_invariance_error(6),
        "no_fixed_words": len(fixed_words_under_cycle(length)),
        "positive_words": sum(1 for word in words if word_probability(word) > 0),
        "mixing_subleading": abs(float(eigenvalues[1]) - 0.25),
        "entropy_rate": abs(entropy_rate_bits() - 1.5),
    }

    assert checks["row_normalization"] < 1e-12
    assert checks["stationarity"] < 1e-12
    assert checks["marginal_consistency"] == 0.0
    assert checks["cyclic_invariance"] == 0.0
    assert checks["no_fixed_words"] == 0
    assert checks["positive_words"] == 3 ** length
    assert checks["mixing_subleading"] < 1e-12
    assert checks["entropy_rate"] < 1e-12

    result = {
        "status": "PASS",
        "dimension": 3,
        "initial_distribution": [round_float(value) for value in stationary],
        "transition_matrix": [
            [round_float(value) for value in row] for row in transition
        ],
        "transition_eigenvalues": [round_float(value) for value in eigenvalues],
        "entropy_rate_bits": round_float(entropy_rate_bits()),
        "length_4_entropy_bits": round_float(finite_history_entropy_bits(length)),
        "length_4_positive_histories": checks["positive_words"],
        "length_4_cycle_fixed_histories": checks["no_fixed_words"],
        "max_marginal_consistency_error": round_float(checks["marginal_consistency"]),
        "max_cyclic_invariance_error": round_float(checks["cyclic_invariance"]),
        "probability_000": round_float(float(word_probability((0, 0, 0)))),
        "probability_012": round_float(float(word_probability((0, 1, 2)))),
        "selection_status": "NO_COVARIANT_DETERMINISTIC_HISTORY_SELECTOR",
        "native_bridge_status": "NOT_DERIVED",
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
