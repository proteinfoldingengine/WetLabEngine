"""Infer an onward move from a receiver's incident holdings at a transfer."""
from functools import lru_cache
from itertools import combinations
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "one_label_cycle_readout"))
from link import decode


def incident(rows, anchor):
    return tuple(frozenset(row) for row in rows if anchor in row)


def pairs(local, anchor):
    return frozenset(tuple(sorted(r - {anchor})) for r in local if len(r) == 3)


def core_size(groups):
    return sum(comb(len(g), 3) + comb(len(g), 2) * len(groups[(i + 1) % 3])
               for i, g in enumerate(groups))


@lru_cache(maxsize=8192)
def completions(palette, anchor, edges):
    return frozenset(decode(palette, anchor, edges))


def get_unique(local, anchor):
    edges = pairs(local, anchor)
    palette = frozenset({anchor}).union(*edges)
    candidates = completions(palette, anchor, edges)
    if len(candidates) != 1:
        raise ValueError("unresolved directed partition")
    return next(iter(candidates))


def strict_arcs(groups):
    return tuple((i, (i + 1) % 3) for i in range(3)
                 if len(groups[i]) - len(groups[(i + 1) % 3]) >= 2)


def onward(before, after):
    """Groups are in cyclic order starting at the observer's own block."""
    own, destination, prior_donor = before
    new_own, new_destination, new_donor = after
    incoming = new_own - own
    if len(incoming) != 1 or new_own != own | incoming:
        return None
    if destination != new_destination or not incoming <= prior_donor or new_donor != prior_donor - incoming:
        return None
    if (0, 1) in strict_arcs(before) or strict_arcs(after) != ((0, 1),):
        return None
    return new_own, destination, next(iter(incoming))


def forward(groups, label):
    source, target, other = groups
    return source - {label}, target | {label}, other


def generate_core(groups):
    return frozenset(frozenset(row) for i, group in enumerate(groups)
                     for row in [*combinations(group, 3),
                                 *((u, v, w) for u, v in combinations(group, 2)
                                   for w in groups[(i + 1) % 3])])


class Monitor:
    def __init__(self, anchor, initial):
        self.anchor = anchor
        edges = pairs(initial, anchor)
        self.palette = frozenset({anchor}).union(*edges)
        capacities = {core_size(g) for g in completions(self.palette, anchor, edges)}
        self.capacities = sorted(capacities)
        self.capacity = next(iter(capacities)) if len(capacities) == 1 else None
        self.previous = None

    def accept(self, local):
        if self.capacity is None:
            return None
        candidates = completions(self.palette, self.anchor, pairs(local, self.anchor))
        if len(candidates) != 1:
            return None
        groups, = candidates
        if core_size(groups) + sum(r == self.palette for r in local) != self.capacity:
            return None
        prior = self.previous
        self.previous = groups
        if prior is None or prior == groups:
            return None
        return onward(prior, groups)
