"""Run python3 -B l4_replay.py PATH_TO_04_labeled_lift [--direct].
Study 104, WetLabEngine at 66a31a3384fd28ba18847aa2260341d010dacd8d.
Replay the recorded sample, not the original host's speed. Tested with
Python 3.12, NumPy 2.3.5, PYTHONHASHSEED=0 and OPENBLAS_NUM_THREADS=1.
The source is hash-checked before execution. No files in the archive are written.
"""
import ast
import collections
import contextlib
import hashlib
import io
import itertools
import json
import math
from pathlib import Path
import re
import sys
import tempfile

import numpy as np

if not __debug__:
    raise RuntimeError("Checks require assertions")
folder = Path(sys.argv[1]).resolve()
direct = sys.argv[2:] == ["--direct"]
assert direct or not sys.argv[2:]


def pinned(ext, digest):
    data = (folder / ("l4_proof_check." + ext)).read_bytes()
    assert hashlib.sha256(data).hexdigest() == digest, ext
    return data


source = pinned("py", "5de564aa23b08fa994768cfb80eab1f8808c1d426e366fc1299cb5adb68345bb").decode()
archive = pinned("out.json", "c2ee3af63300a6b93ef0b035908b21191e6595fc431c9f610fc5fceb1156abde")
log = pinned("log", "ff81296412aa719c759261f927751546dbc30b2b9b829ac5dce688521014aca7")
# After the completed run the log has NUL padding, more checkpoints and two
# exit markers. Check every readable count separately, including the suffix.
rows = [ast.literal_eval(m) for m in re.findall(r"\{[^{}]+\}", log.decode())]
assert len(rows) == 268 and rows[15] == json.loads(archive)["stats"]
assert rows[15]["worlds"] == 76369
checks = collections.defaultdict(list)
for r in rows:
    if "cex_pairs_tested" not in r:
        checks[r["worlds"]].append(r)


def exact_reduction(W, S):
    """Integer numerator of rho, always over M!, by explicit partial trace."""
    M = W.shape[1]
    T = [i for i in range(3) if i not in S]
    groups = collections.defaultdict(set)
    for p in itertools.permutations(range(M)):
        left = sum(int(W[i, j]) << (a*M+b) for a, i in enumerate(reversed(S))
                   for b, j in enumerate(reversed(p)))
        right = tuple(W[i, j] for i in T for j in p)
        groups[right].add(left)
    # The normalized lift uses each distinct column permutation once.
    norm = sum(map(len, groups.values()))
    numerator = np.zeros((2**(M*len(S)),) * 2, dtype=np.int32)
    assert math.factorial(M) % norm == 0
    for bucket in groups.values():
        for i, j in itertools.product(bucket, repeat=2):
            numerator[i, j] += math.factorial(M) // norm
    return numerator


def exact_formula(W, S, api):
    # For M<=4 every integer product is exactly represented. Replace the
    # single floating division by M! with an integer numerator calculation.
    M = W.shape[1]
    scaled = api["integer_formula"](W, S)
    assert np.array_equal(scaled, scaled.astype(np.int32))
    return scaled.astype(np.int32)


def cached_counts(api):
    # The lift averages every column permutation. The formula and the
    # pair-mixed predicate use only column multiplicities. Thus sorting
    # columns does not alter either calculation for a given world.
    table = {}
    totals = collections.Counter()
    for M in (3, 4):
        for key in itertools.combinations_with_replacement(range(8), M):
            W = np.array([[(j >> i) & 1 for j in key] for i in range(3)])
            counts = collections.Counter()
            v = api["lift"](W)
            for k in (1, 2):
                for S in itertools.combinations(range(3), k):
                    if not api["pair_mixed"](api["classes"](W, S)):
                        counts["non_pair_mixed_skipped"] += 1
                        continue
                    exact = exact_reduction(W, S)
                    assert np.array_equal(exact, exact_formula(W, S, api))
                    brute = api["rho_brute"](v, 3, M, list(S))
                    formula = api["rho_formula"](W, S)
                    assert np.allclose(brute, formula, rtol=0, atol=1e-12)
                    assert np.allclose(brute, exact/math.factorial(M), rtol=0, atol=1e-12)
                    counts["formula_match"] += 1
                    counts["with_offdiag_entries"] += int(np.any(exact != np.diag(exact.diagonal())))
            table[key] = counts
            totals.update(counts)
    print("Finite control:", len(table), "column multisets,", dict(totals))
    return table


def replace_once(s, old, new):
    assert s.count(old) == 1
    return s.replace(old, new)


# Preserve the random generator, original seed and order through both phases.
replay = replace_once(source, "while time.time()-t0<180:", "while stats['worlds'] < 76369:")
replay = replace_once(replay, "while time.time()-t1<45 and found<3:", "while tested<100 and found<3:")
api = {}
if not direct:
    prefix = source.split("random.seed(")[0]
    integer = replace_once(prefix, "pre/=factorial(M)", "assert pre.is_integer()")
    exec(integer, api)
    api["integer_formula"] = api["rho_formula"]
    exec(prefix, api)
    api["table"] = cached_counts(api)
    replay = replay[:replay.index("    v=lift(W)")] + """
    key = tuple(sorted((W[0]+2*W[1]+4*W[2]).tolist()))
    stats.update(table[key])
""" + replay[replay.index("    stats['worlds']+=1"):]
    # Counter keys whose count is zero do not affect the final JSON.
# In the original code, tested counts equal histograms before the test
# for unequal profiles. Audit that distinction without altering the RNG.
api["profile_matches"] = 0
replay = replace_once(replay, "    if pA==pB: continue",
                      "    if pA==pB: profile_matches+=1; continue")
api["checks"] = checks
replay = replace_once(replay, "    if stats['worlds']%5000==0: log(dict(stats))",
                      "    for entry in checks.pop(stats['worlds'], []): assert stats == Counter(entry)")
with tempfile.TemporaryDirectory() as tmp, contextlib.chdir(tmp), contextlib.redirect_stdout(io.StringIO()):
    exec(replay, api)
    result = Path("l4_proof_check.out.json").read_bytes()
assert not checks and result == archive
assert (api["tested"], api["profile_matches"], api["found"]) == (27, 8, 3)
print("Equal histograms:", api["tested"], "same profiles:", api["profile_matches"],
      "different profiles:", api["tested"] - api["profile_matches"],
      "different profiles but equal reduced states:", api["found"])
for example in json.loads(result)["counterexamples"]:
    left, right = [exact_reduction(np.array(example[k]), example["S"]) for k in ("A", "B")]
    assert np.array_equal(left, right)
print("PASS", "direct" if direct else "cached", len(rows), "log counts", json.loads(result)["stats"])
print("out.json SHA-256", hashlib.sha256(result).hexdigest())
