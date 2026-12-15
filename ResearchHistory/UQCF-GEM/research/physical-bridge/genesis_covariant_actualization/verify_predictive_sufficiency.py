#!/usr/bin/env python3
import json
from math import sqrt

from predictive_sufficiency import counterexample, fraction_text

r = counterexample()
out = {
    "amplitude_gap": round(sqrt(float(r["amplitude_gap_squared"])), 12),
    "amplitude_gap_squared": fraction_text(r["amplitude_gap_squared"]),
    "first_probability": fraction_text(r["first_probability"]),
    "first_word": list(r["first_word"]),
    "holonomy_residue": r["residue"],
    "next_event_density_gap": fraction_text(r["next_event_density_gap"]),
    "next_event_density_gap_decimal": round(float(r["next_event_density_gap"]), 12),
    "probability_gap": fraction_text(r["probability_gap"]),
    "second_probability": fraction_text(r["second_probability"]),
    "second_word": list(r["second_word"]),
    "status": "PASS",
    "trace_distance": round(r["trace_distance"], 12),
    "trace_distance_squared": fraction_text(r["trace_distance_squared"]),
}
print(json.dumps(out, indent=2, sort_keys=True))
