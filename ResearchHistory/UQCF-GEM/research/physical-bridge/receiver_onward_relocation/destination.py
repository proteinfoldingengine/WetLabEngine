"""A receiver updates its own distinct triple holdings from an unindexed local stream."""
from collections import Counter

from receiver import completions, core_size, onward


def view(rows, anchor):
    return frozenset(Counter(frozenset(r) for r in rows if anchor in r).items())


def link(view_now, anchor):
    return frozenset(tuple(sorted(r - {anchor})) for r, _ in view_now if len(r) == 3)


def infer_palette(edges, anchor):
    visible = frozenset({anchor}).union(*edges)
    candidates = completions(visible, anchor, edges)
    if len(candidates) != 1:
        return None
    own, successor, predecessor = next(iter(candidates))
    # These dimensions certify two nontrivial components, one noncomplete.
    if min(len(own), len(successor), len(predecessor)) >= 2:
        return visible
    return None


def incoming_step(old, new):
    possible = []
    for oi in range(3):
        prior = old[oi:] + old[:oi]
        for ni in range(3):
            after = new[ni:] + new[:ni]
            result = onward(prior, after)
            if result is not None:
                possible.append((after, result[2]))
    if len(possible) == 1:
        return possible[0]
    return None


class Destination:
    def __init__(self, anchor, initial):
        self.anchor = anchor
        self.initial_edges = link(initial, anchor)
        self.seen = {anchor}
        self.invalidations = 0
        self.last_full_count = -1
        self.palette = self.capacity = self.previous = self.last_view = None

    def observe(self, local):
        if local == self.last_view:
            return None
        self.last_view = local
        edges = link(local, self.anchor)
        for row, _ in local:
            self.seen.update(row)
        if self.palette is not None and not self.seen <= self.palette:
            self.invalidations += 1
            self.last_full_count = -1
            self.palette = self.capacity = self.previous = None
        if self.palette is None:
            proposed = infer_palette(edges, self.anchor)
            if proposed is None or not self.seen <= proposed:
                return None
            self.palette = proposed
            capacities = {core_size(g) for g in completions(self.palette, self.anchor, self.initial_edges)}
            if len(capacities) == 1:
                self.capacity = capacities.pop()
        if self.capacity is None:
            return None
        possibilities = completions(self.palette, self.anchor, edges)
        if len(possibilities) != 1:
            return None
        groups, = possibilities
        full = sum(n for r, n in local if r == self.palette)
        if core_size(groups) + full != self.capacity or full <= self.last_full_count:
            return None
        self.last_full_count = full
        prior, self.previous = self.previous, groups
        if prior is None or groups == prior:
            return None
        return incoming_step(prior, groups)

    def accept(self, local):
        step = self.observe(local)
        if step is None:
            return None
        (source, target, other), y = step
        if self.anchor not in target:
            return None
        old_rows = frozenset(r for r, _ in local if len(r) == 3)
        remove = {frozenset((self.anchor, y, v)) for v in source - {y}}
        add = {frozenset((self.anchor, y, v)) for v in (target - {self.anchor}) | other}
        if not remove <= old_rows or add & old_rows:
            return None
        updated = (old_rows - remove) | add
        return y, target, updated
