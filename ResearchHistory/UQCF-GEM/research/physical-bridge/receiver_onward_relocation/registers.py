"""Local triple registers commit an onward transfer and latch their own new holdings."""
from itertools import combinations

from destination import Destination


class Register:
    def __init__(self, label, first_view):
        self.label = label
        self.observer = Destination(label, first_view)
        self.holdings = None

    def receive(self, local):
        if self.holdings is not None:
            return False
        transition = self.observer.observe(local)
        if transition is None:
            return False
        (source, target, remaining), migrant = transition
        next_groups = (source - {migrant}, target | {migrant}, remaining)
        owner = {member: i for i, group in enumerate(next_groups) for member in group}
        new = {r for r, _ in local if len(r) == 3}
        if self.label == migrant:
            affected = (frozenset((migrant, u, v)) for u, v in combinations(set(owner) - {migrant}, 2))
        else:
            affected = (frozenset((self.label, migrant, v)) for v in set(owner) - {self.label, migrant})
        for triple in affected:
            groups = [owner[v] for v in triple]
            allowed = (len(set(groups)) == 1 or
                       any(groups.count(i) == 2 and (i + 1) % 3 in groups for i in range(3)))
            if allowed:
                new.add(triple)
            else:
                new.discard(triple)
        self.holdings = frozenset(new)
        return True
