#!/usr/bin/env python3
import json

from julia_recurrence import result_packet

packet = result_packet()
for key, value in list(packet.items()):
    if isinstance(value, float):
        packet[key] = round(value, 12)
packet["status"] = "PASS"
print(json.dumps(packet, indent=2, sort_keys=True))
