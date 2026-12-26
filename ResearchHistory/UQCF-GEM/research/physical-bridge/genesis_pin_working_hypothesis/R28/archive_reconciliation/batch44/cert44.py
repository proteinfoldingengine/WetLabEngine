"""V1172 certificate replay on injected fields. No pruning or mode transforms.

Run python cert44.py PATH_TO_V1172.py or python cert44.py PATH_TO_SOURCE_PACKET.json.
Requires Python 3.11+, PyTorch, NumPy, pandas, matplotlib and tqdm.
"""
import argparse
from contextlib import chdir
from hashlib import sha256
from itertools import combinations
import json
import os
from pathlib import Path
import runpy
from tempfile import TemporaryDirectory
from types import SimpleNamespace

os.environ["CUDA_VISIBLE_DEVICES"] = ""
os.environ["MPLBACKEND"] = "Agg"
import numpy as np
import torch

SHA = "659a1489b9c2a46a56440808a0ac19e3f1be8bd44ffb70cfbab575ea1bd95e93"


def load(path):
    raw = path.read_bytes()
    if path.suffix == ".json":
        raw, = (s["content"].encode() for s in json.loads(raw)["sources"]
                if s["git_blob_sha"] == "78d57450ac6a2b7fe3ab4ad42cf2f707c3e61f8d")
    if sha256(raw).hexdigest() != SHA:
        raise ValueError("wrong V1172 input")
    with TemporaryDirectory() as d, chdir(d):
        p = Path("v1172.py")
        p.write_bytes(raw)
        return SimpleNamespace(**runpy.run_path(str(p)))


def check(path):
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    v = load(path)
    assert (str(v.device), v.RES, v.SEED, v.OMEGA_SIM_THRESHOLD) == ("cpu", 8, 11720, 0.985)
    g = v.build_genesis(v.RES)
    thresholds = v.calibrate_closure_thresholds(g, n_samples=32)
    assert 0 < thresholds["source_alignment_min"] < 1
    results = {}
    for mode in v.MODES:
        ledger = v.make_ledger(mode)
        a, b = (v.certify_field(mode, f, g, ledger, thresholds) for f in (g, -g))
        assert a["omega_similarity"] == b["omega_similarity"] and a["omega_certified"]
        assert a["source_alignment"] == -b["source_alignment"] > 0.999
        assert a["flow_alignment"] == -b["flow_alignment"] > 0.999
        assert a["source_alignment_certified"] and not b["source_alignment_certified"]
        assert a["closure_certified"] and not b["closure_certified"]
        assert a["genesis_pin_pass"] == b["genesis_pin_pass"] == a["full_certified"]
        assert not b["full_certified"] and ledger == v.make_ledger(mode)
        results[mode] = [int(c["full_certified"]) for c in (a, b)]
    assert len(results) == 6 and sum(r[0] for r in results.values()) == 4

    # Every additive term of g misses at least one alternating axis.
    # Exact cancellation follows for the real formulas, before roundoff.
    triples = list(combinations(range(6), 3))
    assert len(triples) == len(set(triples)) == 20
    mode = "valid_label_transported"
    ledger = v.make_ledger(mode)
    records = []
    for axes in triples:
        assert all(set(axes) - block for block in ({0}, {1}, {2, 3}, {4, 5}))
        h = torch.ones_like(g)
        for axis in axes:
            h.transpose(0, axis)[1::2].neg_()
        assert h.sum() == 0 and (h*h == 1).all()
        assert (v.laplacian_nd(h) == -12 * h).all()
        for f in (h, -h):
            records.append(v.certify_field(mode, f, g, ledger, thresholds))
    flags = {k: b for k, b in records[0].items() if isinstance(b, bool)}
    assert all(all(r[k] == val for k, val in flags.items()) for r in records)
    assert not flags["source_alignment_certified"] and not flags["full_certified"]
    err = {k: max(abs(r[k]) for r in records) for k in ("source_alignment", "flow_alignment")}
    assert max(err.values()) < 1e-5
    widths = {k: float(np.ptp([r[k] for r in records]))
              for k, val in records[0].items() if isinstance(val, float)}
    assert max(widths.values()) < 1e-4
    return dict(torch_version=torch.__version__, numpy_version=np.__version__,
                source_sha256=SHA, calibration_seed=v.SEED + 77,
                source_cutoff=thresholds["source_alignment_min"],
                source_flag_plus_minus_all_modes=[1, 0],
                full_flag_plus_minus_by_mode=results, parity_inputs=len(records),
                parity_shared_flags=flags, parity_max_abs=err,
                parity_nonzero_float_ranges={k: z for k, z in widths.items() if z},
                parity_distinct_float_records=len({tuple(r.items()) for r in records}))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    if not __debug__:
        raise SystemExit("Enable assertions")
    print(json.dumps(check(p.parse_args().source), indent=2))
