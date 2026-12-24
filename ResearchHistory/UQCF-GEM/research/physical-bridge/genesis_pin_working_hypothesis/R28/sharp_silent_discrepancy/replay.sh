#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -B root.py
python3 -B controls.py
python3 -B far.py
python3 -B upper.py
python3 -B crosscheck.py
