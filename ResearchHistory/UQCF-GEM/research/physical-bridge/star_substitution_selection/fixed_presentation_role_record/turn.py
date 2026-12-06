"""Locate the logical turnaround in the emitted trace and each row's own trace."""
from itertools import combinations, permutations
import json

from check import edge, universe, verified

SINGLE = [[0], [1], [2]]
DOUBLE = [[0, 1], [1, 2], [0, 2], [3, 4]]


def experiment(rows, length):
    return universe.case("M8", "support", 32, list(map(len, rows)), 3, rows,
                         {"label": 0, "length": length})


def trace(case):
    rec = verified(case)
    path = rec["path"]
    events = [edge(old, new) for old, new in zip(path, path[1:])]
    _, params, rows, choice = case["identity"]
    holders = [i for i, row in enumerate(rows) if choice["label"] in row]
    # 'turn' counts completed final-path edits when the logical walk reverses.
    turn = 2 * len(holders) * choice["length"]
    facts = rec["facts"]
    last_fresh = len(set().union(*rows)) + choice["length"] - 1
    turning_rows = [sorted((set(row) - {choice["label"]}) | {last_fresh})
                    if i in holders else row for i, row in enumerate(rows)]
    assert facts["original_path"][turn] == facts["selections"][turn] == turning_rows
    assert facts["projection_boundaries"][turn] == turn
    assert facts["original_path"] == facts["original_path"][::-1]
    assert len(events) == 2 * turn
    boundaries = [i for i, (a, b) in enumerate(zip(events, events[1:]), 1)
                  if a[2] == "-" and b[2] == "+" and a[0] == b[0]]
    if len(holders) >= 2:
        assert boundaries == [turn]
    else:
        assert boundaries == list(range(2, len(events), 2))
    return dict(path=path, events=events, turn=turn, holders=holders,
                boundaries=boundaries, palette_width=params["k"])


def first_difference(a, b):
    return next(i for i, (x, y) in enumerate(zip(a, b), 1) if x != y)


def compare(short, long, length):
    e, f = short["events"], long["events"]
    holders = short["holders"]
    assert short["palette_width"] == long["palette_width"]
    assert holders == long["holders"] and short["path"][0] == long["path"][0]
    at = first_difference(e, f)
    assert short["path"][:at] == long["path"][:at]
    if len(holders) == 1:
        assert at == 4 * length - 1
        assert e[at-1] == (holders[0], 0, "+")
        assert f[at-1][0] == holders[0] and f[at-1][2] == "+" and f[at-1][1] != 0
    else:
        assert at == short["turn"] + 1
        assert e[at-1][0] == holders[-1] and f[at-1][0] == holders[0]
        assert e[at-1][1:] == f[at-1][1:]
        # After each complete substitution the two global tables agree again
        # until the short arm restores the originally used role.
        for batch in range(2 * length):
            boundary = 2 * len(holders) * batch
            assert short["path"][boundary] == long["path"][boundary]
    local_differences = []
    for i in range(len(short["path"][0])):
        a = [ev for ev in e if ev[0] == i]
        b = [ev for ev in f if ev[0] == i]
        if i in holders:
            first = first_difference(a, b)
            assert first == 4 * length - 1 and a[first-1] == (i, 0, "+")
            local_differences.append(first)
        else:
            assert not a and not b
    return dict(short_turn_after_edits=short["turn"], first_different_global_edit=at,
                short_edit=e[at-1], long_edit=f[at-1],
                first_different_edit_per_participating_row=local_differences,
                short_global_same_row_loss_gain_boundaries=short["boundaries"])


def wider_support():
    counts = {}
    for h in range(3, 7):
        rows = [[0, 1] for _ in range(h)] + [[2], [3]]
        runs = {n: trace(experiment(rows, n)) for n in range(2, 10)}
        checks = 0
        for n in range(2, 9):
            short, long = runs[n], runs[n+1]
            compare(short, long, n)
            boundary = short["turn"] + 2*h
            for row in range(len(rows)):
                a, b = ([ev for ev in r["events"][:boundary] if ev[0] == row]
                        for r in (short, long))
                assert a == b
            for pair in combinations(short["holders"], 2):
                a, b = ([ev for ev in r["events"] if ev[0] in pair]
                        for r in (short, long))
                flags = [i for i in range(1, len(a))
                         if a[i-1][0] == a[i][0] and (a[i-1][2], a[i][2]) == ("-", "+")]
                assert flags == [4*n] and a[:4*n] == b[:4*n]
                assert b[4*n-1][0] != b[4*n][0]
                assert a[4*n][0] != b[4*n][0] and a[4*n][1:] == b[4*n][1:]
                checks += 1
        counts[str(h)] = checks
    return counts


def run():
    cohort = [trace(c) for c in universe.m8(None)]
    lengths = range(2, 15)
    counts, examples = {}, {}
    for name, rows in [("one_holder", SINGLE), ("two_holders", DOUBLE)]:
        traces = {n: trace(experiment(rows, n)) for n in lengths}
        pairs = list(combinations(lengths, 2))
        for short, long in pairs:
            result = compare(traces[short], traces[long], short)
            if (short, long) == (5, 6):
                examples[name] = result
        counts[name] = len(pairs)
    tested_orders = 0
    for order in permutations(range(4)):
        rows = [DOUBLE[i] for i in order]
        compare(trace(experiment(rows, 5)), trace(experiment(rows, 6)), 5)
        tested_orders += 1
    return dict(original_calls=len(cohort),
                original_calls_two_holders=sum(len(t["holders"]) == 2 for t in cohort),
                common_palette_width=32, common_palette_length_pairs=counts,
                common_row_orders_tested=tested_orders, wider_support_pair_checks=wider_support(),
                examples=examples)


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2))
