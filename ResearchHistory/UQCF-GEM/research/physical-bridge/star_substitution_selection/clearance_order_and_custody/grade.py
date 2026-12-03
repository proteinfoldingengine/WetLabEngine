"""Compare same-label identity transport to the pinned exact P1 aggregate."""
from hashlib import sha1
from pathlib import Path
import sys

repo = Path(sys.argv[1]).resolve()
module = repo / "ResearchHistory/UQCF-GEM/foundational-closure-verification/lineage.py"
raw = module.read_bytes()
assert sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest() == "e95e3e978779164dd91f09b80e3389247e6320c2"
sys.path.insert(0, str(module.parent))
from lineage import Carrier, Pruning


def ledger(frames, nodes):
    parent = {c: v for v, children in enumerate(nodes) for c in children}
    addresses = {0: ()}
    for v, children in enumerate(nodes):
        for i, c in enumerate(children):
            addresses[c] = addresses[v] + (i,)
    units = {(v, x): {v} for v, row in enumerate(frames[0]) for x in row}
    ev = []
    departed = set()
    for before, after in zip(frames, frames[1:]):
        v, = [i for i in range(len(before)) if before[i] != after[i]]
        x, = set(before[v]) ^ set(after[v])
        if x in after[v]:
            assert (v,x) not in units
            units[v,x] = set()
            ev.append((v,x,"+",()))
            continue
        old = [i for i,S in enumerate(before) if x in S]
        new = [i for i in old if i != v]
        carriers = [Carrier("M9-audit", tuple(addresses[i] for i in sites)) for sites in (old,new)]
        expected = Pruning(*carriers).aggregate([len(units[i,x]) for i in old])
        moved = units.pop((v,x))
        if not nodes[v]:
            assert moved == ({v} if x in frames[0][v] and (v,x) not in departed else set())
            departed.add((v,x))
        units[parent[v],x].update(moved)
        assert tuple(len(units[i,x]) for i in new) == expected
        ev.append((v,x,"-",tuple(sorted(moved))))
    return ev


