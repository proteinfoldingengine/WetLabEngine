"""Forecast the next M5 transfer from an unindexed stream of incident triples."""
from itertools import combinations


def incident_pairs(rows, observer):
    return frozenset(frozenset(row) - {observer} for row in rows
                     if len(row) == 3 and observer in row)


def first_arrival(initial_pairs, current_pairs):
    """Return (first migrant, predicted next migrant) when a new pair appears."""
    novel = current_pairs - initial_pairs
    if not novel:
        return None
    if len(novel) != 1:
        raise ValueError("first novel pair must be observed individually")
    pair, = novel
    known = frozenset().union(*initial_pairs)
    old, new = pair & known, pair - known
    if len(old) != 1 or len(new) != 1:
        raise ValueError("first arrival must contain one old and one new neighbor")
    return next(iter(old)), next(iter(new))


def forecast(observer, initial_pairs, migrants, known_labels):
    x, y = migrants
    initial_neighbors = frozenset().union(*initial_pairs)
    attending = {observer, x}
    predecessors = initial_neighbors - {x}
    other_donors = set(known_labels) - initial_neighbors - {observer, y}
    untouched_losses = {frozenset((y, b, c)) for b in other_donors for c in predecessors}
    losses = untouched_losses | {frozenset((y, *pair)) for pair in combinations(attending, 2)}
    gains = ({frozenset((y, c, a)) for c in predecessors for a in attending}
             | {frozenset((y, *pair)) for pair in combinations(predecessors, 2)})
    return losses, gains, untouched_losses
