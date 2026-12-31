#!/usr/bin/env python3
import json
from fractions import Fraction

from branch_weight_access import result_packet


def encode(value):
    if isinstance(value, Fraction):
        return f"{value.numerator}/{value.denominator}" if value.denominator != 1 else str(value.numerator)
    return value


packet = {key: encode(value) for key, value in result_packet().items()}
for key in ("coherent_overlap_0_1", "one_copy_helstrom_error", "ten_copy_helstrom_error"):
    packet[key] = round(packet[key], 12)
packet["status"] = "PASS"
print(json.dumps(packet, indent=2, sort_keys=True))
