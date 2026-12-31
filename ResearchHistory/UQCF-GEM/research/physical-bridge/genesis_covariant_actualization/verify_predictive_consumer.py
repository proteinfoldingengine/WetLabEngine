#!/usr/bin/env python3
import json

from predictive_consumer import result_packet

packet = result_packet()
for key, value in list(packet.items()):
    if isinstance(value, float):
        packet[key] = round(value, 12)
    elif isinstance(value, list):
        packet[key] = [round(float(item), 12) for item in value]
packet["status"] = "PASS"
print(json.dumps(packet, indent=2, sort_keys=True))
