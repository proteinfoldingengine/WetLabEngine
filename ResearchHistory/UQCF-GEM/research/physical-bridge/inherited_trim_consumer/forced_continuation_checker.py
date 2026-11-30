"""Independent checker for the fixed forced-continuation record."""
import copy
import hashlib
import json
from pathlib import Path
import sys


SOURCE_COMMIT = "f8b69df0bff59e583dd7e48d30e69b4ed1d389e0"
ARCHIVE_RAW_SHA256 = "1397e6d798c73126fc547afffb4bb7f681645bd83665af9b7ae6a66e472c866d"


def owner(state, site):
    return tuple(i for i, view in enumerate(state) if site in view)


def validate_view(parents, view):
    assert view and view[0] == 0 and len(set(view)) == len(view)
    assert all(v == 0 or parents[v] in view for v in view)


def legal(parents, state):
    for view in state:
        validate_view(parents, view)
    union = set().union(*map(set, state))
    out = set()
    for index, view in enumerate(state):
        for site in view:
            if site == 0:
                continue
            if any(v != 0 and parents[v] == site and v in view for v in union):
                continue
            if sum(site in other for other in state) < 2:
                continue
            out.add((index, site))
    return out


def apply(state, move):
    index, site = move
    out = [list(x) for x in state]
    out[index].remove(site)
    return tuple(map(tuple, out))


def validate(record):
    assert record["source_commit"] == SOURCE_COMMIT
    assert record["archive_raw_sha256"] == ARCHIVE_RAW_SHA256
    parents = tuple(record["parents"])
    before = tuple(map(tuple, record["before"]))
    assert parents == (-1, 0, 0, 1)
    assert before == ((0, 1, 3), (0, 1, 2, 3))
    assert owner(before, 1) == (0, 1)
    assert record["initial_owner_at_1"] == [0, 1]
    assert legal(parents, before) == {(0, 3), (1, 3)}
    assert {tuple(x) for x in record["initial_legal_set"]} == legal(parents, before)
    assert len(record["arms"]) == 2
    for index, arm in enumerate(record["arms"]):
        first = (index, 3)
        assert arm["first_event"] == list(first)
        after_first = apply(before, first)
        assert arm["after_first"] == [list(x) for x in after_first]
        assert owner(after_first, 1) == (0, 1)
        assert arm["owner_at_1_after_first"] == [0, 1]
        assert legal(parents, after_first) == {(index, 1)}
        assert arm["unique_continuation"] == [index, 1]
        after_second = apply(after_first, (index, 1))
        assert arm["after_second"] == [list(x) for x in after_second]
        expected_owner = (1,) if index == 0 else (0,)
        assert owner(after_second, 1) == expected_owner
        assert arm["owner_at_1_after_second"] == list(expected_owner)
        assert legal(parents, after_second) == set()
        assert arm["terminal_legal_set"] == []
    required = {((0, 3), (0, 1)), ((1, 3), (1, 1))}
    supplied = {tuple(map(tuple, seq))
                for seq in record["archived_required_sequences"]}
    assert record["archived_case_indices"] == [2, 3]
    assert supplied == required


def rejected(record, mutate):
    bad = copy.deepcopy(record)
    mutate(bad)
    try:
        validate(bad)
    except (AssertionError, KeyError, TypeError, ValueError):
        return "REJECTED"
    raise AssertionError("rejecting control was accepted")


def main(path):
    data = Path(path).read_bytes()
    record = json.loads(data)
    validate(record)
    controls = {
        "wrong_source_commit": rejected(record, lambda x: x.__setitem__("source_commit", "0" * 40)),
        "substituted_parent_map": rejected(record, lambda x: x.__setitem__("parents", [-1, 0, 1, 1])),
        "changed_precursor": rejected(record, lambda x: x["before"][0].remove(3)),
        "missing_initial_move": rejected(record, lambda x: x["initial_legal_set"].pop()),
        "wrong_unique_continuation": rejected(record, lambda x: x["arms"][0].__setitem__("unique_continuation", [1, 1])),
        "wrong_retained_owner": rejected(record, lambda x: x["arms"][0].__setitem__("owner_at_1_after_second", [0, 1])),
        "nonterminal_output": rejected(record, lambda x: x["arms"][1].__setitem__("terminal_legal_set", [[0, 3]])),
        "substituted_archive_sequence": rejected(record, lambda x: x["archived_required_sequences"][0].__setitem__(1, [1, 1])),
    }
    print(json.dumps({
        "status": "ACCEPTED",
        "producer_sha256": hashlib.sha256(data).hexdigest(),
        "arms": 2,
        "controls": controls,
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main(sys.argv[1])
