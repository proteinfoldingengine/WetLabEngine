#!/bin/bash
# Run from ResearchHistory/UQCF-GEM/demos in the historical tree.
set -euo pipefail
for path in v15.4[6789]-* v15.5[01234]-*; do
  (cd "$path"; python3.13 -m unittest discover)
done
(cd v15.53-*; python3.13 verify_realization_obstruction.py | cmp - docs/RESULTS.json)
cd v15.54-*
python3.13 - <<'PY'
import json
from pathlib import Path
import nonclassicality_contract as c
import operational_family as f
import verify_nonclassicality as v
import classical_comparator as cc
contract=c.load_contract(Path.cwd().parents[3])
r=v.verify(contract,f.enumerate_raw_candidates(contract))
assert (json.dumps(r,sort_keys=True,separators=(',',':'))+'\n').encode()==Path('docs/RESULTS.json').read_bytes()
t={k:{'00':[1,3],'01':[0,1],'10':[0,1],'11':[2,3]} for k in cc.CONTEXTS}
print(cc.find_classical_comparator(contract,t))
PY
