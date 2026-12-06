"""Exact finite controls for the deletion-corridor inverse theorem."""
from itertools import combinations, permutations
import json


def rank(rows):
    labels = sorted(set().union(*rows))
    for width in range(1, len(labels) + 1):
        for choice in combinations(labels, width):
            if all(set(choice) & row for row in rows):
                return width
    raise AssertionError("empty child row")


def candidates(start, end):
    universal = set.intersection(*map(set, start))
    return sorted((x, child) for x in universal for child, row in enumerate(end)
                  if x not in row)


def path(start, end, edits):
    rows = [set(row) for row in start]
    out = [rank(rows)]
    triggers = []
    for label, child in edits:
        before = rank(rows)
        assert label in rows[child] and label not in end[child]
        assert len(rows[child]) > 1
        rows[child].remove(label)
        assert all(end[i] <= rows[i] for i in range(3))
        after = rank(rows)
        out.append(after)
        if before == 1 and after == 2:
            triggers.append((label, child))
    assert rows == list(map(set, end))
    return out, triggers


def main():
    # Original six-site immediate boundary.
    start = [set("a"), set("a"), set("ab")]
    end = [set("a"), set("a"), set("b")]
    assert candidates(start, end) == [("a", 2)]
    ranks, triggers = path(start, end, [("a", 2)])
    assert ranks == [1, 2] and triggers == [("a", 2)]

    # Sole final anchor, but three possible source events.
    start2 = [set("ab"), set("ab"), set("ab")]
    end2 = [set("a"), set("a"), set("b")]
    possible = candidates(start2, end2)
    assert possible == [("a", 2), ("b", 0), ("b", 1)]
    edits = [("a", 2), ("b", 0), ("b", 1)]
    realized = {}
    for order in permutations(edits):
        ranks, triggers = path(start2, end2, order)
        assert len(triggers) == 1
        realized.setdefault(triggers[0], []).append(order)
    assert sorted(realized) == possible

    # Unique source boundary, but two final overlaps and presentation-sensitive
    # first-anchor selection.
    start3 = [set("ab"), set("a"), set("ab")]
    end3 = [set("ab"), set("a"), set("b")]
    assert candidates(start3, end3) == [("a", 2)]
    ranks, triggers = path(start3, end3, [("a", 2)])
    overlaps = sorted((label, tuple(i for i, row in enumerate(end3) if label in row))
                      for label in set().union(*end3)
                      if sum(label in row for row in end3) >= 2)
    assert ranks == [1, 2] and triggers == [("a", 2)]
    assert overlaps == [("a", (0, 1)), ("b", (0, 2))]

    return {
        "original_boundary": {"candidates": candidates(start, end),
                              "ranks": ranks},
        "unique_anchor_multiple_sources": {
            "candidates": possible,
            "orders_by_trigger": {f"{x}@{c}": len(v) for (x, c), v in realized.items()},
        },
        "unique_source_multiple_anchors": {
            "candidates": candidates(start3, end3),
            "final_overlaps": overlaps,
        },
        "scope": "explicit proof controls; no production dispatcher or frequency claim",
    }


if __name__ == "__main__":
    print(json.dumps(main(), indent=2, sort_keys=True))
