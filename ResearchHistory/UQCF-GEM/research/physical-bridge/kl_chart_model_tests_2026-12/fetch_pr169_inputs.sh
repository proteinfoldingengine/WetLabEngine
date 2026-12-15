#!/usr/bin/env bash
# Fetch the read-only PR #169 input files these scripts load, pinned to PR #169 head
# d634420482b634c6d23304ae63be7a190561e5a0, into <run folder>/src/, and verify git blob SHAs.
# Usage (from this folder):  bash fetch_pr169_inputs.sh
set -euo pipefail
R=proteinfoldingengine/WetLabEngine
C=d634420482b634c6d23304ae63be7a190561e5a0
D=ResearchHistory/UQCF-GEM/research/physical-bridge/geometry_recovery_paths/receiver_event_order
E=$D/equal_population_receiver_writes
fetch(){ # path  local_name  expected_git_blob_sha
  for run in 03_multichart_search 04_labeled_lift; do
    mkdir -p "$run/src"
    curl -fsSL "https://raw.githubusercontent.com/$R/$C/$1" -o "$run/src/$2"
    got=$(python3 - "$run/src/$2" <<'PY'
import hashlib,sys
b=open(sys.argv[1],'rb').read(); print(hashlib.sha1(b'blob %d\0'%len(b)+b).hexdigest())
PY
)
    [ "$got" = "$3" ] || { echo "BLOB SHA MISMATCH $2: $got != $3" >&2; exit 1; }
  done
}
fetch "$E/verify.py"           pr169_verify.py      49091e4fcfe67406e21c90d5ca934e50b77ed208
fetch "$E/replay.py"           pr169_replay.py      96f4436608d080bc1f3441b3f3eb64560b0a7aab
fetch "$E/RESULT.md"           pr169_RESULT.md      ee503bf7c374b4ff426388938fb6c56b5b0e3291
fetch "$E/SOURCE_SCOPE.md"     pr169_SOURCE_SCOPE.md eed46358bc5136568e6d2af3f5fc935a8d21e341
fetch "$E/results.json"        pr169_results.json   3ad90a58350dc9537360e906040fe81a0fdabda4
fetch "$D/orbit_exchange/probe.py" orbit_probe.py   45eaeb0df71e6f6a5d9e205332f3bc015fcb4c8b
echo "OK: PR169 inputs fetched and verified into 03_multichart_search/src and 04_labeled_lift/src"
