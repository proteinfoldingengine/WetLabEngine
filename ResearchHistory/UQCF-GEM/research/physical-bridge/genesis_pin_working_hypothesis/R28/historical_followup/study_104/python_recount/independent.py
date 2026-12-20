"""Recount the finite multichart tables from the PR169 incidence shape.
Run in 03_multichart_search/ with the INPUTS.md copy of src/pr169_verify.py.
Uses no time limit. No historical output is used to choose the configurations.
"""
import hashlib
import json
import runpy
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertions required")

def checked(name, sha):
    data = Path(name).read_bytes()
    assert hashlib.sha256(data).hexdigest() == sha, name
    return data

raw = Path("src/pr169_verify.py").read_bytes()
assert hashlib.sha1(b"blob %d\0" % len(raw) + raw).hexdigest() == "49091e4fcfe67406e21c90d5ca934e50b77ed208"
shape = runpy.run_path("src/pr169_verify.py")["SHAPE"]
mv = json.loads(checked("minimal_vectors.json", "0bb059751155593f249368274b30519d2ae986b27c5ff7726d009ab609f8eb05"))
C = range(121)
def shift(c, g):
    return ((c % 11 + g % 11) % 11) + 11 * ((c // 11 + g // 11) % 11)

def bits(points):
    return sum(1 << p for p in points)

leaves = []
for flip, sx, sy, dx, dy in product((0, 1), (-1, 1), (-1, 1), range(11), range(11)):
    leaves.append(bits(((sx*p[flip]+dx) % 11) + 11*((sy*p[1-flip]+dy) % 11) for p in shape))
assert Counter(Counter(leaves).values()) == {2:484}
types = set(leaves)
assert min((u ^ v).bit_count() for u, v in combinations(types, 2)) == 8
original = [[leaves[i-1] for i in side] for side in ((41,217,278,454),(91,157,338,404))]
vectors = [[[bits(mv["relevant_types"][j]) for j in side] for side in pair]
           for pair in mv["directed_minimal_vectors"]]
assert len(vectors) == 8 and any(list(map(set,v))==list(map(set,original)) for v in vectors)
def translated(t, g):
    return bits(shift(c, g) for c in C if (t >> c) & 1)

# Each source has two disjoint four-type choices. Their projections after a
# single withdrawal have equal signed histograms on every singleton and pair.
lookup = {}
for s in C:
    for k, vec in enumerate(vectors + [original]):
        a, b = [[translated(t, s) for t in side] for side in vec]
        assert len(set(a+b)) == 8 and all(t in types and t & (1 << s) for t in a+b)
        assert all(sum((t >> c) & 1 for t in a) == sum((t >> c) & 1 for t in b) for c in C)
        lookup[s,k] = a,b

def orbits(m):
    return sorted({min(tuple(sorted(shift(c, g) for c in (0,)+r)) for g in C)
                   for r in combinations(range(1,121),m-1)})

def family(src, keys, side):
    d = defaultdict(list)
    for s, key in zip(src,keys):
        for t in lookup[s,key][side]:
            d[t].append(1 << s)
    assert all(len(ds) <= 2 for ds in d.values())
    return [(t, ds[0], ds[1] if len(ds) == 2 else 0) for t,ds in d.items()]

def profile(fam, S):
    # Each family consists of two copies. They coincide outside S precisely
    # when both deletion masks are subsets of S. Order the observed patterns.
    ans = []
    for t, u, v in fam:
        if (u | v) & S == (u | v):
            x = t & S
            ans.append((x ^ min(u,v), x ^ max(u,v)))
    return sorted(ans)

def diagonal(fam, S):
    counts = Counter()
    for t,u,v in fam:
        for d in (u,v):
            if d & S:
                counts[(t & S) ^ d] += 1
                counts[t & S] -= 1
    return counts

def run(src, keys, tests, triples=False):
    A, B = (family(src,keys,i) for i in (0,1))
    cover = bits(src)
    count, failures = Counter(), []
    for obs, mask in tests:
        if triples and mask & cover and diagonal(A,mask) != diagonal(B,mask):
            verdict = "fail_diagonal"
        elif mask & cover == cover:
            verdict = "fail_noncommuting"
        elif mask & cover and profile(A,mask) != profile(B,mask):
            verdict = "fail_noncommuting"
        else:
            verdict = "pass"
        count[verdict] += 1
        if verdict != "pass" and len(failures)<6:
            failures.append([list(obs),verdict])
    return dict(count), failures

sp = [(s, bits(s)) for n in (1,2) for s in combinations(C,n)]
out = {}
fixed = {}
for m in (1,2,3):
    reps = orbits(m)
    agg, good, examples = Counter(), 0, []
    for src in reps:
        counts, fails = run(src,[8]*m,sp)
        agg.update(counts)
        good += int(not fails)
        if len(examples)<3:
            examples.append(dict(sources=list(src),all_singles_pairs_pass=not fails,counts=counts,first_fails=fails[:4]))
    fixed["m="+str(m)] = dict(orbits=len(reps), configs_checked=len(reps), configs_skipped_interaction=0,
                             configs_all_pass=good, aggregate=dict(agg), examples=examples)
out["PR169_vector_at_every_source"] = fixed
agg, good, total = Counter(), 0, 0
for src in reps[:40]:
    touching = [t for t in sp if t[1] & bits(src)]
    assert len(touching) == 360
    for keys in product(range(8), repeat=3):
        counts, fails = run(src,keys,touching)
        agg.update(counts)
        total += 1
        good += int(not fails)
out["vector_variety_first40_orbits_m3"] = dict(configs=total,all_pass=good,skipped_interaction=0,
    aggregate=dict(agg))
tr = {}
for src in (reps[0], reps[len(reps)//2], reps[-1]):
    counts, fails = run(src,[8]*3,((s,bits(s)) for s in combinations(C,3)),True)
    tr[str(list(src))] = dict(counts=counts, examples=fails)
out["triples_representative_m3"] = tr
arch = json.loads(checked("multichart_search.out.json", "192ba4d0e3ace4dc72015a2d5be7d425e5064d650e6e6a8009c7a4912ff630ab"))
arch["vector_variety_first40_orbits_m3"].pop("sets_per_config")
for key in out:
    assert out[key] == arch[key], (key, out[key], arch[key])
print(json.dumps(out, indent=2, sort_keys=True))
