"""After checking the pinned source files, run with the physical-bridge path as argument."""
import contextlib
import io
import json
from pathlib import Path
import sys
import numpy as np

sys.path.insert(0,str(Path(sys.argv[1]).resolve() / "stopped_record_correction"))
with contextlib.redirect_stdout(io.StringIO()):
    import record_correction as stock

def projector(x):
    return np.outer(x, x.conj())

def reduced(y):
    v = y.reshape(5,3)
    return v @ v.conj().T

r = stock.record
probe = projector((r[0] + r[4]) / np.sqrt(2))
results = {}
for key in ("identity", "anchored", "one_mode", "two_labels"):
    writer = stock.corrections[key] @ stock.writer
    plus, minus = [reduced(writer @ (stock.z + s*stock.x) / np.sqrt(2)) for s in [1, -1]]
    contrast = plus-minus
    if key == "identity":
        original = contrast.copy()
    if key == "anchored":
        assert np.linalg.norm(contrast - np.sqrt(2)*original) < 1e-12
    gap = np.trace(probe @ contrast).real
    assert np.linalg.norm(contrast.diagonal()) < 1e-12
    assert abs(gap-{"identity":0,"anchored":0,"one_mode":(np.sqrt(5)-1)/4,"two_labels":0.5}[key])<1e-12
    results[key] = dict(plus=float(np.trace(probe @ plus).real), minus=float(np.trace(probe @ minus).real),
                        signed_gap=float(gap), full_tag_distance=float(np.abs(np.linalg.eigvalsh(contrast)).sum()/2))
print(json.dumps(results,indent=2))
