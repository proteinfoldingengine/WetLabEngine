"""All one-incidence variants of the smallest registered M9 input, with fixed target."""
from collections import Counter
from copy import deepcopy
import json

from m9 import m9, produce, verify_record


def run(initial):
    try:
        result = produce(initial)
        errors = verify_record(initial, result)
    except (ValueError, AssertionError, IndexError) as exc:
        return None, [type(exc).__name__ + ": " + str(exc)]
    return (None, sorted(set(errors))) if errors else (result, [])


def downstream(record, i):
    span = record["facts"]["parent_boundaries"]
    path = record["nested_path"][span[i]:span[i + 1] + 1]
    differences = []
    for before, after in zip(path, path[1:]):
        site, = [v for v in range(len(before)) if before[v] != after[v]]
        role, = set(before[site]) ^ set(after[site])
        differences.append([site, role, "+" if role in after[site] else "-"])
    return differences[:-1]  # The final edit at this boundary is the common parent operation.


def tip_rows(record, i):
    row = record["nested_path"][record["facts"]["parent_boundaries"][i]]
    return [row[t] for v in record["nodes"][0] for t in record["nodes"][v]]


def compare(a, b):
    n = 0
    for x, y in zip(reversed(a["path"]), reversed(b["path"])):
        if x != y:
            break
        n += 1
    assert n >= 1
    begin = [len(r["path"]) - n for r in (a, b)]
    witness = []
    for t in range(n - 1):
        i, j = (s + t for s in begin)
        x, y = downstream(a, i), downstream(b, j)
        if x != y:
            witness.append(dict(boundaries=[i, j], reference=x, variant=y,
                                before=a["path"][i], after=a["path"][i + 1]))
    return dict(common_start=begin, common_parent_edges=n - 1, different_responses=witness,
                initial_tips_equal=tip_rows(a, 0) == tip_rows(b, 0))


def census():
    ref = next(m9(None))
    baseline, errors = run(ref)
    assert baseline is not None, errors
    rows = ref["identity"][2]
    counts, reasons, status = Counter(), Counter(), []
    for i, row in enumerate(rows):
        for j in range(ref["identity"][1]["k"]):
            case = deepcopy(ref)
            altered = sorted(set(row) ^ {j})
            case["identity"][2][i] = altered
            result, errors = run(case)
            toggle = [i, j, "-" if j in row else "+"]
            if result is None:
                counts["rejected"] += 1
                reasons.update(errors)
                status.append(dict(toggle=toggle, errors=errors))
                continue
            pair = compare(baseline, result)
            counts["verified"] += 1
            counts["verified_equal_initial_tips"] += pair["initial_tips_equal"]
            counts["no_common_edges"] += not pair["common_parent_edges"]
            counts["different_response"] += bool(pair["different_responses"])
            counts["different_response_equal_initial_tips"] += bool(pair["different_responses"]) and pair["initial_tips_equal"]
            status.append(dict(toggle=toggle, **pair))
    assert len(status) == 30 and counts["verified"] == 19 and counts["rejected"] == 11
    assert counts["different_response"] == 8 and counts["different_response_equal_initial_tips"] == 1
    return dict(reference_rows=rows, counts=counts, rejection_reasons=reasons, variants=status)


if __name__ == "__main__":
    print(json.dumps(census(), indent=2, sort_keys=True))
