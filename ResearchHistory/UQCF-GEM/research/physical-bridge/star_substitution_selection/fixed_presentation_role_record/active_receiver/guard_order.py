"""Reproduce guard-window minimality and the phase-order control from the repository root."""
from collections import Counter
from copy import deepcopy
from itertools import combinations, permutations
import json
from math import comb

import relay
import source_loss
from model import Path, plain


def fixture(words):
    case, _ = source_loss.shift_intervention()
    del case["identity"][3]["shift"]  # The census supplies each trial value.
    case["identity"][3]["target"] = relay.rows(words)
    return case


def switching_pair():
    early = fixture(
        "01234567 01234567 01234567 01234567 035 167 456 146 567 156 467 "
        "457 146 145 147 01356 01234567 01234567 01234567 01234567 01234567 023"
    )
    late = deepcopy(early)
    late["identity"][3]["target"][4].append(6)
    late["identity"][3]["target"][15].remove(6)
    target_a, target_b = (case["identity"][3]["target"] for case in (early, late))
    assert source_loss.differences(target_a, target_b) == [4, 15]
    assert [(i, set(target_a[i]) ^ set(target_b[i])) for i in (4,15)] == [(4,{6}),(15,{6})]
    return early, late


def fixed_shift_pair():
    early = fixture(
        "01234567 01234567 01234567 023 01234567 01234567 01234567 01234567 "
        "167 156 456 467 146 567 145 035 457 157 147 01234567 01234567 01234567"
    )
    late = deepcopy(early)
    late["identity"][3]["target"][15] = [0, 1, 3, 5]
    return early, late


def window_ranks(target, size):
    doubled = target + target
    return [len(source_loss.least_cover(doubled[i:i + size])) for i in range(len(target))]


def model_census(base):
    """All shifts go to the stock dispatcher, including those failing the rank screen."""
    _, params, _, choice = base["identity"]
    ranks = window_ranks(choice["target"], params["N"])
    accepted = []
    rejects = {}
    for shift, rank in enumerate(ranks):
        case = deepcopy(base)
        case["identity"][3]["shift"] = shift
        record = relay.mechanisms.produce(case)
        errors = relay.verifier.verify_record(case, record)
        if errors:
            assert rank != params["q"] - 1 and "target guard not established" in errors
            rejects[shift] = sorted(set(errors))
        else:
            assert rank == params["q"] - 1
            assert not relay.verifier.verify_nested(record["nested_path"], record["nodes"],
                                                    record["targets"], params["k"])
            accepted.append((shift, record))
    (shift, record), = accepted
    assert [i for i, n in enumerate(ranks) if n == params["q"] - 1] == [shift]
    return record, dict(sole_shift=shift, window_ranks=ranks, rejected=rejects)


def chronology(pair, expected_shifts):
    (early, a), (late, b) = [model_census(case) for case in pair]
    assert [a["sole_shift"], b["sole_shift"]] == expected_shifts
    paths = [early["nested_path"], late["nested_path"]]
    assert paths[0][0] == paths[1][0]
    records = [early, late]
    reads = [source_loss.projection(rec, 12) for rec in records]
    events = [[source_loss.single_edit(x, y) for x, y in zip(path, path[1:])]
              for path in paths]
    source_losses = [word.index([45, "-", 1]) + 1 for word in events]
    owners_at_cut = relay.ownership(early, paths[0][0], 3)
    assert owners_at_cut[(47, 1)] == owners_at_cut[(45, 1)] == 0
    assert events[0][:3] == [[47, "+", 5], [47, "-", 1], [45, "-", 1]]
    assert source_losses[0] < reads[0][0]["before_frame"]
    assert reads[1][0]["before_frame"] < source_losses[1]
    assert [r[-1]["leaf"] for r in reads] == [51, 52]
    assert all(r[-1]["old"] == 5 and r[-1]["spare"] == [6] for r in reads)
    assert [relay.word(rec["path"], 12) for rec in records] == [
        ["+0", "-2", "-3", "-0", "+6", "-5"], ["-2", "-3", "+6", "-5"]]
    erase = events[0].index([49, "-", 0]) + 1
    assert all(0 not in table[i] for table in paths[0][erase:] for i in range(49,53))
    assert all(0 not in table[i] for table in paths[1] for i in range(49,53))
    owners = [relay.ownership(rec, paths[0][0]) for rec in records]
    assert len(owners[0]) == 148
    rank_evidence = source_loss.rank_test(records, 11, 1)
    assert owners[0] == owners[1]
    return dict(inputs=[a, b], source_loss=source_losses, mark_erased=erase,
                receiver_reads=reads, raw_rank_comparisons=rank_evidence,
                final_leaves=[p[-1][50:53] for p in paths],
                final_site_differences=source_loss.differences(paths[0][-1], paths[1][-1]),
                final_owner_differences=sum(owners[0][i] != owners[1][i] for i in owners[0]),
                primitive_edits=[len(p)-1 for p in paths],
                record_sha256=[relay.digest(rec) for rec in records])


def prior_neighbors():
    base = source_loss.shift_intervention()[0]["identity"][3]["target"]
    frequencies = Counter()
    for i, old in enumerate(base):
        for x in range(8):
            new = sorted(set(old) ^ {x})
            if len(new) < 3:
                continue
            target = list(base)
            target[i] = new
            frequencies[window_ranks(target, 11).count(3)] += 1
    assert sum(frequencies.values()) == 140 and 1 not in frequencies
    return dict(rank_screen_only=dict(sorted(frequencies.items())))


def leaf_statistics(record):
    first, last = record["nested_path"][0], record["nested_path"][-1]
    leaves = [i for i, children in enumerate(record["nodes"]) if not children]
    assert len(leaves) == 66
    transitions = [(first[i][0], last[i][0]) for i in leaves]
    frequencies = Counter(y for _, y in transitions)
    terminal = sum(comb(n, 2) for n in frequencies.values())
    paired = sum(comb(n, 2) for n in Counter(transitions).values())
    assert terminal == sum(a[1] == b[1] for a,b in combinations(transitions, 2))
    assert paired == sum(a == b for a,b in combinations(transitions, 2))
    return dict(terminal_role_frequencies=[frequencies[x] for x in range(8)],
                equal_pairs_at_return=terminal, equal_pairs_at_both_ends=paired)


def decorated(state, nodes, roles):
    """Canonicalize parent and leaf order for one given role relabeling."""
    return sorted((tuple(sorted(roles[x] for x in state[p])),
                   tuple(sorted(tuple(sorted(roles[x] for x in state[v])) for v in nodes[p])))
                  for p in nodes[0])


def presentation_control():
    original = switching_pair()[0]
    other = deepcopy(original)
    swaps = [(0, 6), (13, 15)]
    order = list(range(22))
    for i, j in swaps:
        order[i], order[j] = order[j], order[i]
    for table in [other["identity"][2], other["identity"][3]["target"]]:
        table[:] = [table[i] for i in order]
    original["identity"][3]["shift"] = other["identity"][3]["shift"] = 4
    a = relay.run(original)
    b, census = model_census(other)
    assert census["sole_shift"] == 4
    assert a["nodes"] == b["nodes"]
    nodes = a["nodes"]
    site_order = list(range(len(nodes)))
    for new_row, old_row in enumerate(order):
        new_site, old_site = nodes[0][new_row], nodes[0][old_row]
        for v,w in zip([new_site]+nodes[new_site], [old_site]+nodes[old_site]):
            site_order[v] = w
    assert [a["nested_path"][0][i] for i in site_order] == b["nested_path"][0]
    assert [a["path"][-1][i] for i in order] == b["path"][-1]
    summaries = []
    for record in (a, b):
        path = record["nested_path"]
        moves = [source_loss.single_edit(x,y) for x,y in zip(path,path[1:])]
        reads = source_loss.projection(record, 12)
        assert reads[-1]["old"] == 5 and reads[-1]["spare"] == [6]
        summaries.append(dict(source_loss=moves.index([45,"-",1])+1,
                              first_read=reads[0]["before_frame"], final_read=reads[-1],
                              record_sha256=relay.digest(record), **leaf_statistics(record)))
    assert [v["source_loss"] for v in summaries] == [3,276]
    assert [v["first_read"] for v in summaries] == [9,6]
    assert [v["final_read"]["leaf"] for v in summaries] == [51,52]
    assert [v["equal_pairs_at_return"] for v in summaries] == [303,311]
    assert [v["equal_pairs_at_both_ends"] for v in summaries] == [68,71]
    f, g = [v["terminal_role_frequencies"] for v in summaries]
    target_key = decorated(b["nested_path"][-1], nodes, range(8))
    matches = sum(all(f[i] == g[perm[i]] for i in range(8)) and
                  decorated(a["nested_path"][-1], nodes, perm) == target_key
                  for perm in permutations(range(8)))
    assert matches == 0
    return dict(exterior_row_swaps=swaps, second_census=census, arms=summaries,
                role_permutations_checked=40320, terminal_isomorphisms_at_role_level=matches)


def phase_case():
    p, q = list(range(5)), list(range(3, 8))
    case = relay.main_case(shift=10)
    case["identity"][2] = [list(t) for t in combinations(p, 3)] + [p] + [p[1:]] * 9
    case["identity"][3]["target"] = [q] * 10 + [list(t) for t in combinations(q, 3)]
    return case


def unordered_guards(rows):
    """A subset has rank three iff it has a three-cover and lacks a two-cover."""
    cover_masks = []
    for size in (2, 3):
        probes = list(map(set, combinations(range(8), size)))
        cover_masks.append([sum(1 << j for j, p in enumerate(probes) if p.intersection(row))
                            for row in rows])
    guards = []
    for slots in combinations(range(20), 10):
        residuals = []
        for size, masks in zip((2, 3), cover_masks):
            residual = (1 << comb(8, size)) - 1
            for i in slots:
                residual &= masks[i]
            residuals.append(residual)
        if not residuals[0] and residuals[1]:
            guards.append(list(slots))
    return guards


def diagnostic_lift(record, parent_path):
    """Emit a comparison path for the nested verifier using the same local clearance rule."""
    nodes = record["nodes"]
    current = list(map(frozenset, record["nested_path"][0]))
    trace = [current.copy()]

    def toggle(site, role):
        current[site] = current[site] ^ {role}
        trace.append(current.copy())

    for before, after in zip(parent_path, parent_path[1:]):
        i, = source_loss.differences(before, after)
        x, = before[i] ^ after[i]
        site = nodes[0][i]
        leaves = nodes[site]
        if x in before[i]:
            used = [v for v in leaves if x in current[v]]
            if used:
                spare = min(before[i] - set().union(*(current[v] for v in leaves)))
                for v in used:
                    toggle(v, spare)
                for v in reversed(used):
                    toggle(v, x)
        toggle(site, x)
    return [plain(v) for v in trace]


def phase_test():
    case = phase_case()
    record = relay.run(case)
    _, _, rows, choice = case["identity"]
    target = choice["target"]
    old, new = unordered_guards(rows), unordered_guards(target)
    assert old == [list(range(10))] and new == [list(range(10,20))]
    assert record["facts"]["parent_record"]["facts"]["layers"] == []
    normal = record["nested_path"]
    compare = Path(rows)
    for row in [19, 0, *range(10, 19), *range(1, 10)]:
        compare.replace(row, target[row])
    path = compare.vertices
    assert plain(path[-1]) == target
    control = diagnostic_lift(record, path)
    assert not relay.verifier.verify_nested(control, record["nodes"], record["targets"], 8)
    assert control[0] == normal[0] and control[-1] == normal[-1]
    assert len(control) == len(normal)
    assert all(relay.word([plain(v) for v in path],i) == relay.word(record["path"],i)
               for i in range(20))
    digest = []
    for trace in (normal, control):
        edits = [source_loss.single_edit(x, y) for x, y in zip(trace,trace[1:])]
        digest.append(dict(source_loss=edits.index([41,"-",0])+1,
                           first_receiver_leaf_edit=next(i for i, e in enumerate(edits, 1)
                                                         if e[0] in (2,3,4)),
                           nested_sha256=relay.digest(trace)))
    assert digest[0]["source_loss"] < digest[0]["first_receiver_leaf_edit"]
    assert digest[1]["source_loss"] > digest[1]["first_receiver_leaf_edit"]
    return dict(subsets_checked_per_table=comb(20,10), starting_guards=old, target_guards=new,
                stock_and_legal_comparison=digest, ranks_stock=sorted(set(record["tau"])),
                ranks_comparison=sorted({relay.verifier.covering_number(v) for v in path}),
                nested_edits_each=len(normal)-1, identical_full_return=True)


if __name__ == "__main__":
    print(json.dumps(dict(two_edit_switch=chronology(switching_pair(), [4,5]),
                          fixed_shift_control=chronology(fixed_shift_pair(), [8,8]),
                          prior_single_edits=prior_neighbors(),
                          presentation=presentation_control(),
                          unordered=phase_test()), sort_keys=True, indent=2))
