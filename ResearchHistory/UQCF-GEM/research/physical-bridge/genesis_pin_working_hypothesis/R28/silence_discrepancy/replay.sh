#!/bin/sh
set -eu
cd "$(dirname "$0")"
for file in lower upper independent zeros control crosscheck
do
  echo "$file.py"
  python3 -B "$file.py"
done
echo threshold.py
python3 -B threshold.py "${1:-../archive_reconciliation/batch74/events.txt}"
