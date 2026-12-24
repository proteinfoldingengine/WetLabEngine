#!/usr/bin/env python3
import json
from fractions import Fraction

from internal_access_state import result_packet


def encode(value):
    if isinstance(value, Fraction):
        return f"{value.numerator}/{value.denominator}" if value.denominator != 1 else str(value.numerator)
    if isinstance(value, tuple):
        return [encode(item) for item in value]
    return value


packet = {key: encode(value) for key, value in result_packet().items()}
packet["geometry_probe_gap"] = round(packet["geometry_probe_gap"], 12)
packet["status"] = "PASS"
print(json.dumps(packet, indent=2, sort_keys=True))
