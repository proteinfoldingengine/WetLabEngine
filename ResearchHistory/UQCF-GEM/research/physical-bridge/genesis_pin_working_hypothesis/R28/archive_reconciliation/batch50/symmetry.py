"""Exact integer checks for rows 3237–3240. Python 3.10+, no external packages.
Optionally supply the demos directory at the commit in symmetry.md.
"""
import ast
from collections import Counter
from hashlib import sha1
from itertools import product
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

L = 7
points = list(product(range(L), repeat=2))
edges = [((x, y), ((x+dx) % L, (y+dy) % L)) for x, y in points
         for dx, dy in [(1, 0), (0, 1)]]
edge_index = {v: (i, sign) for i, e in enumerate(edges)
              for v, sign in [(e, 1), (e[::-1], -1)]}
faces = {frozenset(((x+i) % L, (y+j) % L) for i, j in product(range(2), repeat=2))
         for x, y in points}
assert len(edges) == 98 and len(faces) == 49
trace_table = Counter()
maps = set()
actions = []
s = {(0, 0): -1, (1, 0): 1}  # incidence of the first horizontal edge
changes = [[(0, 0), (1, 0), (1, 1), (0, 1), (0, 0)],
           [(i % L, 0) for i in range(L+1)]]
witnesses = [{0: 1}]
for walk in changes:
    v = Counter({0: 1})
    for e in zip(walk, walk[1:]):
        idx, sign = edge_index[e]
        v[idx] += sign
    witnesses.append(dict(v))
assert len({tuple(sorted(w.items())) for w in witnesses}) == 3


def boundary(v):
    b = Counter()
    for i, value in v.items():
        start, end = edges[i]
        b[start] -= value
        b[end] += value
    return {k: a for k, a in b.items() if a}


assert all(boundary(w) == s for w in witnesses)
for swap, u, v in product((False, True), (1, -1), (1, -1)):
    det = (-1 if swap else 1)*u*v
    rot_trace = 0 if swap else u+v
    for a, b in points:
        p = {(x, y): ((u*(y if swap else x)+a) % L, (v*(x if swap else y)+b) % L)
             for x, y in points}
        assert len(set(p.values())) == 49
        maps.add(tuple(p.values()))
        edge_map = [edge_index[p[x], p[y]] for x, y in edges]
        assert len({i for i, sign in edge_map}) == 98
        actions.append((p, edge_map))
        for w in witnesses:
            moved = {edge_map[i][0]: val*edge_map[i][1] for i, val in w.items()}
            assert boundary(moved) == {p[k]: z for k, z in s.items()}
        vertex = sum(x == p[x] for x in points)
        oriented = sum(sign for i, (j, sign) in enumerate(edge_map) if i == j)
        q = vertex-1
        z = oriented-q
        # Separately count the action on faces modulo constants plus two windings.
        image = {f: frozenset(p[x] for x in f) for f in faces}
        assert set(image.values()) == faces
        face = det*(sum(image[f] == f for f in faces)-1)
        assert z == face+rot_trace
        trace_table[q, z, face, rot_trace] += 1
assert len(maps) == sum(trace_table.values()) == 392
hist = Counter()
products = Counter()
for (q, z, f, h), count in trace_table.items():
    hist[z] += count
    for key, value in [('Q_to_Z', q*z), ('Z_to_Z', z*z),
                       ('Q_to_faces', q*f), ('Q_to_windings', q*h)]:
        products[key] += value*count
assert hist == {-6: 28, -2: 49, 0: 98, 1: 216, 50: 1}
assert products == dict(Q_to_Z=1176, Z_to_Z=3920, Q_to_faces=1176, Q_to_windings=0)
# Q is the vertex space modulo constants. On C1, all columns of a
# translation-equivariant map are translates of the column at the origin.
# A D4-invariant column on oriented faces is alternating under reflections.
# Face centers have coordinates (odd/2, odd/2) modulo 7. Double to avoid fractions.
# A free orbit has two distinct, nonzero absolute residues modulo 7.
free = set()
for x, y in points:
    i, j = (min(t % L, (-t) % L) for t in (2*x+1, 2*y+1))
    if i and j and i != j:
        free.add(tuple(sorted((i, j))))
assert free == {(1, 2), (1, 3), (2, 3)}

# Construct three response columns by alternating the face signs over D4.
def signed(x):
    return (x + L//2) % L - L//2


def face_weight(x, y, orbit):
    i, j = signed(2*x+1), signed(2*y+1)
    if tuple(sorted((abs(i), abs(j)))) != orbit:
        return 0
    return (1 if i*j > 0 else -1)*(1 if abs(i) < abs(j) else -1)


for orbit in sorted(free):
    columns = {}
    for tx, ty in points:
        col = Counter()
        for x, y in points:
            weight = face_weight(x-tx, y-ty, orbit)
            if not weight:
                continue
            right, up = (x+1) % L, (y+1) % L
            walk = [(x, y), (right, y), (right, up), (x, up), (x, y)]
            for e in zip(walk, walk[1:]):
                idx, sign = edge_index[e]
                col[idx] += weight*sign
        columns[tx, ty] = {i: val for i, val in col.items() if val}
        assert columns[tx, ty] and not boundary(col)
    assert all(sum(c.get(i, 0) for c in columns.values()) == 0 for i in range(98))
    for p, edge_map in actions:
        for x, c in columns.items():
            assert {edge_map[i][0]: a*edge_map[i][1] for i, a in c.items()} == columns[p[x]]

# Summary of the six certified arrows. With a pinned directory, read both
# registries afresh without executing original code.
torus = "TORUS_EDGE_REPRESENTATIVE"
quotient = "Q_SOURCE_QUOTIENT"
domains = {"HISTORY_PROVENANCE", "RECOVERABILITY_SOURCE_LEGITIMACY",
           "RETAINED_SOURCE_CURRENT", "GENESIS_6D_PROVENANCE_CARRIER"}
arrows = {("HISTORY_PROVENANCE", name) for name in
          ("PINNED_REGISTRY", "GENESIS_ROOT", "WITNESS_QUORUM", "APPEND_ONLY_CONTINUITY")}
arrows.add(("RECOVERABILITY_SOURCE_LEGITIMACY", "SOURCE_ROLE_CLASS"))
arrows.add((torus, quotient))
if len(sys.argv) == 2:
    def pinned(path, digest):
        data = (Path(sys.argv[1])/path).read_bytes()
        assert sha1(b'blob %d\0' % len(data)+data).hexdigest() == digest
        return data

    specs = ast.parse(pinned("v15.29-provenance-faithfulness/provenance_inventory.py",
                            "81a41442d2f3b26817657ebb5f3dc948e62d14b2"))
    records, = [ast.literal_eval(a.value) for a in specs.body if isinstance(a, ast.Assign)
                and a.targets[0].id == '_SPECS']
    assert len(records) == 15
    candidates = json.loads(pinned(
        "v15.30-provenance-fiber-definability/docs/CANDIDATE_EVIDENCE.json",
        "eb1b953a8e06d05faeb590c96be9adfd25eb9e3f"))
    assert {r["domain"] for r in candidates} == domains
    actual = {(torus, quotient)}
    for r in records:
        cls = r["relation_class"]
        if cls in ("CERTIFIED_PROVENANCE_RELATION", "CERTIFIED_GAUGE_OR_EQUIVALENCE",
                   "CERTIFIED_PROJECTION_TO_Q") or (cls == "CERTIFIED_ACTION" and r["certifies_action"]):
            for dest in r["codomains"]:
                actual.add((r["domain"], dest))
                if cls == "CERTIFIED_GAUGE_OR_EQUIVALENCE":
                    actual.add((dest, r["domain"]))
    assert actual == arrows
    print("Registry blobs and declared relations match.", file=sys.stderr)
elif len(sys.argv) != 1:
    raise SystemExit("Expected zero arguments or a frozen demos path")


def component(start, links):
    selected = {start}
    while True:
        added = {x for pair in links if selected.intersection(pair) for x in pair}
        if added <= selected:
            return selected
        selected.update(added)


assert component(torus, arrows) == {torus, quotient}
for domain in domains:
    assert domain not in component(torus, arrows)
    assert domain in component(torus, arrows | {(domain, quotient)})
# The three witnesses differ microscopically. Ignore the classification label
# in both expansions to compare precisely the same fixed data.
coarse = [boundary(w) for w in witnesses]
extensions = [[(w, q, c) for w, q, c in zip(witnesses, coarse, classes)]
              for classes in ((0, 0, 0), (0, 1, 2))]
assert [x[:2] for x in extensions[0]] == [x[:2] for x in extensions[1]]
assert [len({x[2] for x in e}) for e in extensions] == [1, 3]
out = dict(symmetries=len(maps), trace_order=["Q", "Z", "faces_mod_constants", "windings", "count"],
           traces=[[*r, k] for r, k in sorted(trace_table.items())],
           cycle_histogram={str(i): hist[i] for i in sorted(hist)},
           trace_products=dict(products), dimensions={k: v//len(maps) for k, v in products.items()},
           doubled_face_orbits=sorted(free), basis_column_tests=len(free)*len(points)*len(maps),
           same_source_representatives=len(witnesses),
           projected_action_checks=len(maps)*len(witnesses), alternative_class_counts=[1, 3],
           declared_arrows=len(arrows), connected_candidates=[], synthetic_positive_controls=len(domains))
print(json.dumps(out, indent=2))
