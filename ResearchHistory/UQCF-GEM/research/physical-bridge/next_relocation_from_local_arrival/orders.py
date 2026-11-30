"""Exhaust orders of the nine fixed stock replacements, preserving their row targets."""
from collections import Counter
from copy import deepcopy
from itertools import combinations, permutations
from math import factorial
import json

from audit import StockPath, observe, plain, record, verify_record
from verifier import _primitive, _states


def as_mask(row):
    return sum(1 << v for v in row)


def hitting_masks(k, n):
    return tuple(as_mask(s) for s in combinations(range(k), n))


def primitive_slot_word(start, target):
    current = start
    word = []
    for adding, changed in ((True, target - start), (False, start - target)):
        for v in sorted(changed):
            current = current | {v} if adding else current - {v}
            word.append(as_mask(current))
    return word


def audit():
    doc = record()
    first, second = doc["facts"]["balancing"][:2]
    spec = doc["identity"][1]
    k = spec["k"]
    roots = tuple(map(frozenset, doc["path"][0]))
    slots = first["slots"]
    targets = [frozenset(row) for row in first["new_star"]]
    targets.extend([frozenset(range(k))] * (len(slots) - len(targets)))
    words = [primitive_slot_word(roots[s], t) for s, t in zip(slots, targets)]
    original_neighbors = set().union(*(r for r in roots if 0 in r)) - {0}
    arrivals = {i: next(iter(t - original_neighbors - {0})) for i, t in enumerate(targets)
                if len(t) == 3 and 0 in t and t not in roots}
    assert sorted(arrivals.values()) == [1, 2, 3, 4]
    # Hitting sets of size 3 exclude all smaller covers by extension; size 5 certifies an upper bound.
    lower, upper = hitting_masks(k, 3), hitting_masks(k, 5)
    masks = [as_mask(row) for row in roots]
    target_masks = [as_mask(t) for t in targets]
    permitted = {}
    for subset in range(1 << len(slots)):
        baseline = masks.copy()
        for i, slot in enumerate(slots):
            if subset & (1 << i):
                baseline[slot] = target_masks[i]
        for i, slot in enumerate(slots):
            if subset & (1 << i):
                continue
            other = baseline[:slot] + baseline[slot + 1:]
            small = [u for u in lower if all(u & r for r in other)]
            large = [u for u in upper if all(u & r for r in other)]
            candidate = [baseline[slot], *words[i]]
            permitted[subset, i] = all(r.bit_count() >= 3 and not any(u & r for u in small)
                                        and any(u & r for u in large) for r in candidate)
    label_orders = Counter()
    witnesses = {}
    invalid_orders = 0
    for order in permutations(range(len(slots))):
        subset = 0
        for i in order:
            if not permitted[subset, i]:
                invalid_orders += 1
                break
            subset |= 1 << i
        else:
            labels = tuple(arrivals[i] for i in order if i in arrivals)
            label_orders[labels] += 1
            witnesses.setdefault(labels[0], order)
    assert sum(label_orders.values()) + invalid_orders == factorial(len(slots))
    witness_results = []
    for label, order in sorted(witnesses.items()):
        route = StockPath(roots)
        for i in order:
            route.replace(slots[i], targets[i])
        prefix = [plain(v) for v in route.vertices]
        assert prefix[-1] == doc["path"][first["end"]] and len(prefix) == first["end"] + 1
        assert observe(prefix, 0)[1][1] == (first["label"], label)
        complete = prefix + doc["path"][first["end"] + 1:]
        assert complete[first["end"]:second["end"] + 1] == doc["path"][first["end"]:second["end"] + 1]
        primitive_errors, cover = _primitive(_states(complete), spec, 4, 5)
        assert not primitive_errors
        alternative = deepcopy(doc)
        alternative.update(path=complete, tau=cover)
        full_errors = verify_record({"identity": doc["identity"]}, alternative)
        assert (not full_errors) == (complete == doc["path"])
        witness_results.append({"first_arrival": label, "storage_slots_in_order": [slots[i] for i in order],
                                "prefix_cover_range": [min(cover[:len(prefix)]), max(cover[:len(prefix)])],
                                "full_verifier_errors": full_errors, "same_indexed_handoff_and_suffix": True})
    return {"replacement_slots": slots, "total_slot_orders": factorial(len(slots)),
            "tested_subset_transitions": len(permitted),
            "forbidden_subset_transitions": sum(not v for v in permitted.values()),
            "guard_rejected_orders": invalid_orders, "guard_admissible_orders": sum(label_orders.values()),
            "visible_orders": {"".join(map(str, labels)): n for labels, n in sorted(label_orders.items())},
            "orders_by_first_arrival": {str(label): sum(n for labels, n in label_orders.items()
                                                    if labels[0] == label) for label in sorted(witnesses)},
            "witnesses": witness_results}


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
