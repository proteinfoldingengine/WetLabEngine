#!/usr/bin/env python3
"""Frozen exact checks for covariant rank ambiguity and least-pruning selection."""
from __future__ import annotations

import json
import math

from rank_selection import (
    average_channel_coefficients,
    corank_one_spectator_lower_bound,
    invariant_rank_law,
    least_pruning_rank,
    minimal_internal_holonomy_pair,
    rank_simplex_dimension,
    retained_entropy_loss,
    self_visible_holonomy_possible,
    triadic_irreducible_internal_holonomy_pair,
)


def main() -> None:
    d = 3
    ray_coefficients = average_channel_coefficients(d, 1)
    plane_coefficients = average_channel_coefficients(d, 2)
    rank_one_law = invariant_rank_law(d, {1: 1})
    rank_two_law = invariant_rank_law(d, {2: 1})

    checks = {
        "free_rank_laws_differ": rank_one_law != rank_two_law,
        "ray_trace_preserving": ray_coefficients[0] + d * ray_coefficients[1] == 1,
        "plane_trace_preserving": plane_coefficients[0] + d * plane_coefficients[1] == 1,
        "least_pruning_is_plane": least_pruning_rank(d) == 2,
        "rank_one_not_self_visible": not self_visible_holonomy_possible(d, 1),
        "rank_two_self_visible": self_visible_holonomy_possible(d, 2),
        "four_dimensional_triad_has_spectator": corank_one_spectator_lower_bound(4, 3) == 1,
        "triadic_pair_is_qutrit_plane": triadic_irreducible_internal_holonomy_pair() == (3, 2),
    }
    assert all(checks.values()), checks

    result = {
        "status": "PASS",
        "dimension": d,
        "invariant_rank_simplex_dimension": rank_simplex_dimension(d),
        "rank_one_average_state_coefficient": float(ray_coefficients[0]),
        "rank_one_average_trace_coefficient": float(ray_coefficients[1]),
        "rank_two_average_state_coefficient": float(plane_coefficients[0]),
        "rank_two_average_trace_coefficient": float(plane_coefficients[1]),
        "rank_one_support_entropy_loss": float(f"{retained_entropy_loss(d, 1):.12g}"),
        "rank_two_support_entropy_loss": float(f"{retained_entropy_loss(d, 2):.12g}"),
        "least_pruning_rank": least_pruning_rank(d),
        "minimum_internal_holonomy_pair": list(minimal_internal_holonomy_pair()),
        "triadic_irreducible_pair": list(triadic_irreducible_internal_holonomy_pair()),
        "d4_triad_spectator_lower_bound": corank_one_spectator_lower_bound(4, 3),
        "qutrit_rank_two_loss_is_log_3_over_2": abs(retained_entropy_loss(3, 2) - math.log(1.5)) < 1e-15,
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
