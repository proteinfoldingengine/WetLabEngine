"""Compare nine independent writes to a withheld third leg and test shared-copy consistency."""
from collections import Counter
import json
from random import Random

from destination import view
from experiment import (core, fingerprint, get_unique, make_case, parts, predicate_core,
                        produce, shifted, strict_arcs, support, verify_record)
from registers import Register
from test_destination import alternative_leg, relabel


def assemble(holdings):
    triples = set().union(*holdings.values())
    for triple in triples:
        copies = {v for v, local in holdings.items() if triple in local}
        if copies != triple:
            raise ValueError("inconsistent incident copies")
    return frozenset(triples)


def run_registers(path, labels):
    cells = {z: Register(z, view(path[0], z)) for z in labels}
    commits = {}
    for i, frame in enumerate(path):
        for z, cell in cells.items():
            if cell.holdings is None and cell.receive(view(frame, z)):
                commits[z] = i
        if len(commits) == len(cells):
            break
    return {z: cell.holdings for z, cell in cells.items() if cell.holdings is not None}, commits


def score(case, names, baseline, summary, delta, bad):
    doc = produce(case)
    assert not verify_record(case, doc)
    first, second, third = doc["facts"]["balancing"]
    x, y, actual = (names[step["label"]] for step in (first, second, third))
    A, B, C = frozenset({0, x}), frozenset({1, 2, 3, 4} - {y}), frozenset({5, 6, 7, 8, y} - {x})
    expected = predicate_core((C - {y}, A | {y}, B))
    # Deliberately withhold every primitive input after the second completion.
    boundary = second["end"]
    input_path = [[frozenset(names[v] for v in r) for r in frame] for frame in doc["path"][:boundary + 1]]
    output, times = run_registers(input_path, range(9))
    if baseline:
        assert (output, times) == run_registers(input_path, reversed(range(9)))
    for t in times.values():
        delta[t - boundary] += 1
    summary["verified_runs"] += 1
    summary["committed_registers"] += len(output)
    if len(output) != 9 or set(times.values()) != {boundary}:
        bad.append({"names": names, "completion": boundary, "actual_commit_frames": times})
        return
    relation = assemble(output)
    assert relation == expected
    summary["consistent_complete_successors"] += 1
    for z, local in output.items():
        assert get_unique(local, z)[0] and not strict_arcs(get_unique(local, z))
    summary["locally_terminal_registers"] += len(output)
    actual_relation = support(relabel(doc["path"][third["end"]], names))
    if actual == y:
        assert actual_relation == relation
        summary["exact_stock_supports"] += 1
    else:
        ids = {v: i for i, v in enumerate(names)}
        encoded = [{ids[v] for v in g} for g in (C, A, B)]
        lift = alternative_leg(case, doc, third, encoded, ids[y])
        assert actual_relation != relation and support(relabel(lift[-1], names)) == relation
        summary["exact_lifted_supports"] += 1
    removed = min(output[0], key=lambda x: tuple(sorted(x)))
    mutated = dict(output)
    mutated[0] = output[0] - {removed}
    try:
        assemble(mutated)
    except ValueError as exc:
        assert str(exc) == "inconsistent incident copies"
        summary["wrong_single_copy_rejected"] += 1
    else:
        raise AssertionError("single-copy corruption passed")
    if baseline:
        return {"frames_read_after_boundary": 0, "state": fingerprint(relation),
                "distinct_core_triples": len(relation), "frame": boundary, "migrant": y,
                "destination": sorted(A), "all_commit_frames": times,
                "target_triple_added": sorted(A | {y}), "reverse_site_visitation_equal": True}


def experiment():
    rows = core(parts((1, 4, 4)), 3, True)
    orders = [list(range(len(rows))), list(reversed(range(len(rows))))]
    shuffled = orders[0].copy()
    Random(181).shuffle(shuffled)
    orders.append(shuffled)
    summary, delta, failures = Counter(), Counter(), []
    witness = None
    for j, order in enumerate(orders):
        for b in range(4):
            for c in range(4):
                for r in range(3):
                    blocks = shifted([(0,), shifted((1, 2, 3, 4), b), shifted((5, 6, 7, 8), c)], r)
                    names = sum(blocks, ())
                    ids = {v: i for i, v in enumerate(names)}
                    initial = relabel([rows[i] for i in order], ids)
                    case = make_case("M5", "balance", 9, [3] * len(rows), 6, initial, {},
                                     form="cyclic", h=3, sizes=list(map(len, blocks)), extras="P", d=0)
                    original = j == b == c == r == 0
                    answer = score(case, names, original, summary, delta, failures)
                    if original:
                        witness = answer
    return {"totals": dict(summary), "commit_offsets": dict(delta),
            "original": witness, "incomplete_or_mistimed": failures}


if __name__ == "__main__":
    print(json.dumps(experiment(), indent=2, sort_keys=True))
