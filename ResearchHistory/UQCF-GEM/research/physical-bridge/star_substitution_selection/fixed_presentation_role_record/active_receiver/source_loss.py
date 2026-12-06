"""Verify a source loss, receiver consumption and two-snapshot invariant.

Run from the repository root with the historical clearance commit available.
The sibling relay module checks the upstream source blobs on import.
"""
from copy import deepcopy
from itertools import combinations
import json

import relay


def target_intervention():
    cut = relay.main_case(shift=6)
    cut["identity"][2] = relay.rows(
        "026 356 135 012 347 127 234 126 034 047 "
        "1245 12346 245 267 456 057 016 235 037 167"
    )
    hold = deepcopy(cut)
    assert hold["identity"][3]["target"][15] == [1, 4, 5]
    hold["identity"][3]["target"][15] = [1, 2, 4, 5]
    return cut, hold


def shift_intervention():
    cut = relay.main_case(shift=9)
    _, parameters, _, choice = cut["identity"]
    parameters.update(N=11, a=[3] * 22)
    cut["identity"][2] = relay.rows(
        "156 157 567 167 027 237 125 045 347 013 346 "
        "0135 12345 234 346 046 256 014 247 126 036 01234567"
    )
    choice["target"] = relay.rows(
        "01234567 01234567 01234567 01234567 01234567 023 "
        "01234567 01234567 01234567 035 567 467 147 457 156 "
        "167 145 456 157 146 0135 01234567"
    )
    hold = deepcopy(cut)
    hold["identity"][3]["shift"] = 10
    return cut, hold


def differences(a, b):
    return [i for i, (u, v) in enumerate(zip(a, b)) if u != v]


def single_edit(before, after):
    site, = differences(before, after)
    role, = set(before[site]) ^ set(after[site])
    return [site, "+" if role in after[site] else "-", role]


def least_cover(rows):
    sets = list(map(set, rows))
    for size in range(9):
        for subset in combinations(range(8), size):
            if all(row.intersection(subset) for row in sets):
                return list(subset)
    raise ValueError("empty row")


def rank_test(records, source, role):
    raw = [r["facts"]["parent_record"]["facts"]["preliminary_path"] for r in records]
    witnesses = []
    for i in (2, 3):
        cut, hold = raw[0][i], raw[1][i - 1]
        assert differences(cut, hold) == [source]
        assert sorted(cut[source] + [role]) == hold[source]
        cut_cover, hold_cover = least_cover(cut), least_cover(hold)
        assert [len(cut_cover), len(hold_cover)] == [5, 4]
        witnesses.append(dict(early_cut_raw_frame=i, late_cut_raw_frame=i - 1,
                              least_covers=[cut_cover, hold_cover]))
    for path, expected in zip(raw, ([2, 3], [])):
        assert [i for i, table in enumerate(path)
                if relay.verifier.covering_number(table) > 4] == expected
    return witnesses


def projection(record, row):
    """Check every receiver clearance using only its local parent word."""
    site = record["nodes"][0][row]
    leaf_ids = record["nodes"][site]
    initial = record["nested_path"][0]
    parent = set(initial[site])
    leaf_roles = [initial[i][0] for i in leaf_ids]
    reads = []
    for move in relay.word(record["path"], row):
        role = int(move[1:])
        if move.startswith("+"):
            parent.add(role)
        else:
            if role in leaf_roles:
                slot = leaf_roles.index(role)
                spare = min(parent - set(leaf_roles))
                leaf_roles[slot] = spare
                reads.append((role, spare, leaf_ids[slot]))
            parent.remove(role)
    native = relay.receiver_reads(record, row)
    assert reads == [(r["old"], r["written"], r["leaf"]) for r in native]
    assert leaf_roles == [record["nested_path"][-1][i][0] for i in leaf_ids]
    return native


def history_test(records):
    matrices, counts = [], []
    for record in records:
        leaves = [i for i, children in enumerate(record["nodes"]) if not children]
        assert len(leaves) == 66
        first, last = record["nested_path"][0], record["nested_path"][-1]
        pairs = [(first[i][0], last[i][0]) for i in leaves]
        matrix = [[pairs.count((x, y)) for y in range(8)] for x in range(8)]
        count = sum(n * (n - 1) // 2 for row in matrix for n in row)
        assert count == sum(left == right for left, right in combinations(pairs, 2))
        matrices.append(matrix)
        counts.append(count)
    assert counts == [81, 82]
    return dict(leaf_pairs_checked=66 * 65 // 2, same_at_both_ends=counts,
                entry_to_return_matrices=matrices)


def experiment(cases, source, receiver, role, later_read, expected_diff):
    records = [relay.run(case) for case in cases]
    fine = [r["nested_path"] for r in records]
    assert records[0]["nodes"] == records[1]["nodes"] and fine[0][0] == fine[1][0]
    nodes = records[0]["nodes"]
    src, dst = nodes[0][source], nodes[0][receiver]
    early, late = records
    receiver_reads = [projection(r, receiver) for r in records]
    first_reads = [r[0]["before_frame"] for r in receiver_reads]
    last_reads = [r[-1]["before_frame"] for r in receiver_reads]
    assert [r[-1]["old"] for r in receiver_reads] == [later_read[0]] * 2
    assert [r[-1]["spare"] for r in receiver_reads] == [[later_read[1]]] * 2
    assert [r[-1]["leaf"] for r in receiver_reads] == nodes[dst][1:]
    assert relay.word(early["path"], receiver)[:4] == ["+0", "-2", "-3", "-0"]
    assert relay.word(late["path"], receiver)[:2] == ["-2", "-3"]
    source_leaf = next(i for i in nodes[src] if role in fine[0][0][i])
    steps = [[single_edit(a, b) for a, b in zip(path, path[1:])] for path in fine]
    assert steps[0][:3] == [[source_leaf, "+", 5], [source_leaf, "-", role], [src, "-", role]]
    loss_frames = [edits.index([src, "-", role]) + 1 for edits in steps]
    assert loss_frames[0] == 3 < first_reads[0] and loss_frames[1] > first_reads[1]
    mark_frame = steps[0].index([dst, "+", 0]) + 1
    erasure = steps[0].index([dst, "-", 0]) + 1
    branch = [dst] + nodes[dst]
    assert 3 < mark_frame < first_reads[0] < erasure < last_reads[0]
    assert all(0 not in table[v] for table in fine[0][erasure:] for v in branch)
    assert all(0 not in table[v] for table in fine[1] for v in branch)
    ep = relay.ownership(early, fine[0][0], 3)
    assert ep[(src, role)] == ep[(source_leaf, role)] == 0
    before = [relay.ownership(r, p[0], f) for r, p, f in zip(records, fine, last_reads)]
    owners = [relay.ownership(r, p[0]) for r, p in zip(records, fine)]
    assert owners[0] == owners[1]
    final_diff = differences(fine[0][-1], fine[1][-1])
    assert final_diff == expected_diff
    read_diff = differences(fine[0][last_reads[0]], fine[1][last_reads[1]])
    results = dict(sites=len(nodes), source_site=src, source_role=role, receiving_site=dst,
                   starting_originals=len(owners[0]), source_loss_frames=loss_frames,
                   early_source_leaf=source_leaf, source_originals_at_outer_root_after_frame_3=2,
                   receiver_mark_gain_and_loss=[mark_frame, erasure],
                   receiver_reads=receiver_reads, last_read_prior_differences=read_diff,
                   final_differences=final_diff, final_original_owner_differences=0,
                   last_read_prior_owner_differences=sum(before[0][i]!=before[1][i] for i in before[0]),
                   primitive_edits=[len(p) - 1 for p in fine],
                   receiver_words=[relay.word(r["path"], receiver) for r in records],
                   raw_rank_witnesses=rank_test(records, source, role),
                   record_sha256=[relay.digest(r) for r in records])
    if len(nodes) == 89:
        assert read_diff == final_diff == [51, 52] and before[0] == before[1]
        assert [r["path"][-1] for r in records] == [cases[0]["identity"][3]["target"]] * 2
        results["unlabeled_history"] = history_test(records)
    return results


def shift_census(base):
    outcomes = []
    for shift in range(22):
        case = deepcopy(base)
        case["identity"][3]["shift"] = shift
        record = relay.mechanisms.produce(case)
        errors = relay.verifier.verify_record(case, record)
        if errors:
            assert errors == ["target guard not established"]
            outcomes.append(dict(shift=shift, error=errors[0]))
            continue
        assert not relay.verifier.verify_nested(record["nested_path"], record["nodes"],
                    {int(v):q for v,q in record["targets"].items()}, 8)
        read = projection(record, 12)
        path = record["nested_path"]
        source_cut = next(i for i in range(1, len(path))
                          if 1 in path[i-1][45] and 1 not in path[i][45])
        outcomes.append(dict(shift=shift, first_source_loss=source_cut,
                             first_receiver_read=read[0]["before_frame"],
                             final_read=read[-1], return_roles=[path[-1][v][0] for v in [50,51,52]]))
    assert [x["shift"] for x in outcomes if "error" not in x] == [4, 5, 9, 10, 17]
    return outcomes


def main():
    cases = shift_intervention()
    return dict(common_start=experiment(target_intervention(), 10, 11, 2, (6, 7),
                                        [47, 48, 61, 63, 64, 66, 68]),
                common_start_and_target=experiment(cases, 11, 12, 1, (5, 7), [51, 52]),
                common_table_shift_census=shift_census(cases[0]))


if __name__ == "__main__":
    print(json.dumps(main(), indent=2, sort_keys=True))
