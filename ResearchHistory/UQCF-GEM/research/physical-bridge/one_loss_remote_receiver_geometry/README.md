# Replay the source loss and remote receiver response

Read RESULT.md for the mathematical proofs, original and scaled preparations, matched controls, and limits. The results directory contains the verified path evidence and measurements. Python 3.11 or later with assertions enabled is sufficient for the scientific checks. Generating the optional figure requires Matplotlib.

Run in the extracted directory.

```sh
sha256sum -c SHA256SUMS
python3 -B experiment.py reproduced
python3 -B - <<'PY'
from pathlib import Path
saved = {p.name: p for p in Path("results").iterdir() if ".json" in p.name}
again = {p.name: p for p in Path("reproduced").iterdir()}
assert again.keys() == saved.keys()
for name, p in saved.items():
    assert p.read_bytes() == again[name].read_bytes(), name
print("Every numerical evidence file reproduced byte-for-byte.")
PY
python3 -B figure.py reproduced
```

The path files store the names in local tree order and the palette in presentation order. A frame is a list of label view masks. Bit v of entry j means the site names[v] holds label palette[j]. Native atomic certificates use local site and palette indices. The remote-atomic file stores both receipts in the same numbering. The 144 earlier preparation words are supplied as input and their exchanges and cuts are replayed with pinned workers.

model_run.py builds the preparations and calls the original implementations. experiment.py checks the two execution orders, all previous preparation words, the permutation panel, the scaled family and the constrained minima. profile_memory.py checks the endpoint classification against the loss census and two-parent histories. remote_edits.py rechecks changes of overlap against the original atomic rule. The stock modules retain their original license.
