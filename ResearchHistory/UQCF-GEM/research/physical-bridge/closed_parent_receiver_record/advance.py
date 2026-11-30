"""A proposed current-state continuation over the inherited packet primitive."""
from itertools import combinations
from pathlib import Path
import sys

DEMOS = Path(__file__).resolve().parents[3] / "demos"
sys.path.insert(0, str(DEMOS / "v16.54-parent-support-connectivity"))
from model import Path as PacketPath


def advance(holdings, nodes):
    """Return the successor of a finite rooted incidence table (root index 0).

    The input is a valid nested table with nonempty holdings. Only non-leaf
    children of the root that hold its entire palette participate.
    """
    before = tuple(frozenset(row) for row in holdings)
    pads = [p for p in nodes[0] if nodes[p] and before[p] == before[0]]
    unions = [frozenset().union(*(before[v] for v in nodes[p])) for p in pads]
    if not unions or frozenset.intersection(*unions):
        return before

    labels = frozenset.union(*unions)
    pairs = (frozenset((x, y)) for x, y in combinations(labels, 2)
             if all(x in row or y in row for row in unions))
    pair = next(pairs, None)
    if pair is None or next(pairs, None) is not None:
        return before

    after = list(before)
    for parent, row in zip(pads, unions):
        if pair <= row:
            continue
        old, = pair & row
        new, = pair - row
        children = nodes[parent]
        packet = PacketPath([before[v] for v in children])
        packet.packet(new, old)
        for site, received in zip(children, packet.last):
            after[site] = received
    return tuple(after)
