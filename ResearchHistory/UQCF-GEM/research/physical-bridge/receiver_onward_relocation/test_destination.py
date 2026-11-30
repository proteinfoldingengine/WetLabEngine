"""Score every site's local action against real executions and the alternate admissible leg."""
from collections import Counter
import json
from random import Random

from destination import Destination, infer_palette, link, view
from experiment import (StockPath, core, fingerprint, make_case, parts, plain, predicate_core,
                        produce, relocate, shifted, support, verify_record)
from verifier import _primitive, _states


def relabel(rows, mapping):
    return [sorted(mapping[v] for v in row) for row in rows]


def alternative_leg(case, doc, step, groups, migrant):
    _, spec, _, _ = case["identity"]
    original = doc["path"][step["start"]]
    selected = step["label"]
    swap = {v: migrant if v == selected else selected if v == migrant else v for v in range(9)}
    route = StockPath(relabel(original, swap))
    encoded = [set(swap[v] for v in g) for g in groups]
    move = relocate(route, encoded, 0, 1, 3, True, 9)
    assert swap[move["label"]] == migrant
    path = [relabel(plain(r), swap) for r in route.vertices]
    assert path[0] == original
    errors, tau = _primitive(_states(path), spec, 5, 6)
    assert not errors and tau[0] == tau[-1] == 6
    return path


def check(case, names, summary, offsets, samples, sample):
    doc = produce(case)
    assert not verify_record(case, doc)
    first, second, third = doc["facts"]["balancing"]
    mid, post, final = first["end"], second["end"], third["end"]
    x, y, actual = (names[m["label"]] for m in (first, second, third))
    A, B, C = frozenset({0, x}), frozenset({1, 2, 3, 4} - {y}), frozenset({5, 6, 7, 8, y} - {x})
    expected = predicate_core((C - {y}, A | {y}, B))
    path = [[frozenset(names[i] for i in row) for row in f] for f in doc["path"]]
    if actual != y:
        ids = {v: i for i, v in enumerate(names)}
        lift = alternative_leg(case, doc, third, [{ids[v] for v in g} for g in (C, A, B)], ids[y])
        assert support(relabel(lift[-1], names)) == expected
        summary["admissible_alternate_legs"] += 1
    emissions = []
    for z in range(9):
        initial = view(path[0], z)
        observer = Destination(z, initial)
        # A stopped input remains unchanged under repetitions of its last local observation.
        stop = Destination(z, initial)
        for frame in path[:mid + 1] + [path[mid]] * 3:
            assert stop.accept(view(frame, z)) is None
        summary["no_receipt_stuttering_controls"] += 1
        for i, frame in enumerate(path):
            emitted = observer.accept(view(frame, z))
            if emitted is None:
                continue
            chosen, target, changed = emitted
            emissions.append((z, i, chosen))
            offsets[i - post] += 1
            projected = frozenset(r for r in expected if z in r)
            actual_local = frozenset(r for r in support(path[final]) if z in r)
            matches_expected = changed == projected and chosen == y and target == A
            matches_stock = changed == actual_local
            summary["emissions_matching_onward_construction"] += matches_expected
            summary["emissions_matching_stock_endpoint"] += matches_stock
            if matches_expected and z in A:
                assert (matches_stock == (actual == y))
                changed_one = changed - {frozenset(A | {y})}
                assert changed_one != projected
        summary["provisional_palette_invalidations"] += observer.invalidations
        if observer.capacity is None:
            summary["observers_without_capacity"] += 1
    intended = {(z, post, y) for z in A}
    if set(emissions) == intended and len(emissions) == len(intended):
        summary["exact_both_targets_only_at_handoff"] += 1
    else:
        summary["runs_missing_or_extra"] += 1
    summary["total_emissions"] += len(emissions)
    summary["verified_runs"] += 1
    if sample or set(emissions) != intended:
        samples.append({"names": names, "second_end": post, "expected_targets": sorted(A),
                        "incoming": y, "stock_third": actual, "emissions": emissions,
                        "constructed_core_sha256": fingerprint(expected)})


def run():
    rows = core(parts((1, 4, 4)), 3, True)
    orders = [list(range(len(rows))), list(reversed(range(len(rows))))]
    order = orders[0].copy()
    Random(181).shuffle(order)
    orders.append(order)
    summary, offsets, samples = Counter(), Counter(), []
    for j, order in enumerate(orders):
        for b in range(4):
            for c in range(4):
                for rotation in range(3):
                    groups = shifted([(0,), shifted((1, 2, 3, 4), b), shifted((5, 6, 7, 8), c)], rotation)
                    names = sum(groups, ())
                    ids = {v: i for i, v in enumerate(names)}
                    initial = relabel([rows[i] for i in order], ids)
                    case = make_case("M5", "balance", 9, [3] * len(rows), 6, initial, {},
                                     form="cyclic", h=3, sizes=list(map(len, groups)), extras="P", d=0)
                    check(case, names, summary, offsets, samples, j == b == c == 0)
    rows = core(parts((1, 4, 4)), 3, True)
    original = make_case("M5", "balance", 9, [3] * len(rows), 6, rows, {},
                         form="cyclic", h=3, sizes=[1, 4, 4], extras="P", d=0)
    path = produce(original)["path"]
    candidate = infer_palette(link(view(path[5], 0), 0), 0)
    contradiction = set().union(*link(view(path[6], 0), 0)) - candidate
    assert candidate == {0, 1, 2, 5, 6, 7, 8} and contradiction == {3}
    return {"original_failure": {"observer": 0, "frame5_candidate": sorted(candidate),
                                 "frame6_new_neighbor": sorted(contradiction)},
            "totals": dict(summary), "emission_offsets_from_completion": dict(offsets),
            "witnesses_and_discrepancies": samples}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
