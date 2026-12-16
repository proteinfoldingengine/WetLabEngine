"""Exact two-record interaction audit. Python 3.10+, standard library."""
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
from hashlib import sha1
import importlib.util

if not __debug__:
    raise RuntimeError("Run without -O")

def load_stock():
    path = Path(__file__).resolve().parents[1] / "kl_leaf_access/stock/atomic.py"
    data = path.read_bytes()
    oid = sha1(b"blob %d\0" % len(data) + data).hexdigest()
    assert oid == "c10ac57f988a439144e21898bd2b33ece0838a9b"
    spec = importlib.util.spec_from_file_location("stock", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return oid, mod

def classify():
    # A state of two records on two nonroot leaves. Check all 16^2 entries.
    states = list(product(range(4), repeat=2))
    def swap(a, rows, leaves):
        if leaves:
            a = tuple(((v & 1) << 1) + (v >> 1) for v in a)
        return a[::-1] if rows else a
    edges = {(s, t) for s, t in product(states, repeat=2)
             if s[0] != t[0] and s[1] != t[1]
             and (s[0] | s[1]) == (t[0] | t[1])
             and s[0] & s[1] and t[0] & t[1]}
    orbits = set()
    for s, t in edges:
        orb = frozenset((swap(s, i, j), swap(t, i, j))
                        for i, j in product((0, 1), repeat=2))
        assert orb <= edges and (t, s) in orb
        orbits.add(orb)
    assert len(edges) == 8 and len(orbits) == 2
    assert all(len(o) == 4 for o in orbits)
    assert all(sum(s in o for s in [((3,1),(1,3)), ((3,1),(2,3))]) == 1
               for o in orbits)
    print("tile entries=256 allowed directed off-diagonals=8 real orbits=2")
    return edges

def star_bits(state):
    return tuple(tuple([0] + [i+1 for i in range(5) if v >> i & 1])
                 for v in state)

def stock_check(stock, edges):
    # Only the loss half has a corresponding v16.26 withdrawal.
    count = Counter()
    for s, t in sorted(edges):
        ys, zs = star_bits(s), star_bits(t)
        p = (-1, 0, 0, 0, 0, 0)
        i, x = next((i, x) for i in range(2) for x in ys[i] if x not in zs[i])
        try:
            stock.factor(p, ys, zs)
        except ValueError as exc:
            assert str(exc) == "endpoint"
            count["joint rejected"] += 1
        loss = list(ys)
        loss[i] = zs[i]
        try:
            a = stock.atomic(p, ys, i, x)
        except ValueError as exc:
            assert str(exc) == "same union" and x not in ys[1-i]
            count["u loss rejected"] += 1
        else:
            assert a["after"] == list(map(list, loss)) and x in ys[1-i]
            count["v loss accepted"] += 1
    assert count == {"joint rejected": 8, "u loss rejected": 4, "v loss accepted": 4}
    print("stock", dict(sorted(count.items())))

def steps(records, edges):
    # Only inspect the two records in the candidate pair. No target or grade.
    transitions = {}
    for a, b in edges:
        transitions.setdefault(a, []).append((b, int(b != a[::-1])))
    for i, j in combinations(range(len(records)), 2):
        for x, y in combinations([1, 2, 4, 8, 16], 2):
            def restrict(v):
                return int(bool(v & x)) + 2 * int(bool(v & y))
            key = (restrict(records[i]), restrict(records[j]))
            for out, kind in transitions.get(key, ()):
                result = list(records)
                for k, new in zip((i, j), out):
                    result[k] = (records[k] & ~(x | y)) | (x * (new & 1)) | (y * (new >> 1))
                yield tuple(result), kind, (i, j)

def orbit(s):
    return {tuple(sum(1 << p[k] for k in range(5) if v >> k & 1)
                  for v in r) for r in permutations(s) for p in permutations(range(5))}

def path_checks(edges):
    s = (1, 15, 30)        # a, abcd, bcde
    t = (19, 14, 28)      # abe, bcd, cde
    source, target = orbit(s), orbit(t)
    assert (len(source), len(target)) == (120, 180)
    assert source.isdisjoint(target)
    counts = Counter()
    hits = Counter()
    for r in sorted(source):
        # The diagnostic is not passed to steps.
        trace, endpoints = Counter(), Counter()
        for m, p, ij in steps(r, edges):
            assert m not in target
            for z, q, kl in steps(m, edges):
                if z not in target:
                    continue
                assert ij != kl and not (r[kl[0]] & r[kl[1]])
                assert m[kl[0]] & m[kl[1]]
                trace["uv"[p] + "uv"[q]] += 1
                endpoints[z] += 1
                hits[z] += 1
        assert trace == {"uu":9, "uv":3, "vv":3}
        assert len(endpoints) == 15 and set(endpoints.values()) == {1}
        counts.update(trace)
    assert set(hits) == target and set(hits.values()) == {10}
    print("orbit sizes", len(source), len(target))
    print("two-step counts per input uu=9 uv=3 vu=0 vv=3 distinct endpoints=15")
    print("all inputs", dict(sorted(counts.items())), "total", sum(counts.values()))
    print("one-step target hits=0 two-step hits with initial-only contacts=0")
    print("uniform orbit H^2 element = sqrt(6) * (3 u^2 + u v + v^2)")
    # Symmetrization can cancel on a different input. Both signed weights matter.
    small = (3, 5)  # ab, ac
    left = Counter("uv"[p] for m,p,_ in steps(small, edges)
                   if sorted(v.bit_count() for v in m) == [1, 3])
    assert left == {"u":2, "v":2}
    print("two-record control: together/apart path sum per input = 2(u+v)")

if __name__ == "__main__":
    oid, stock = load_stock()
    print("stock blob", oid)
    edges = classify()
    stock_check(stock, edges)
    path_checks(edges)
