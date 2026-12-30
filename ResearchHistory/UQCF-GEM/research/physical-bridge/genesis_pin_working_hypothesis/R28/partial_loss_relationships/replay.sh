#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -B phase.py
python3 -B exchange.py
python3 -B check_means.py
python3 -B geometry.py
