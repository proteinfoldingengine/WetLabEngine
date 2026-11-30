"""Reconstruct the fixed v16.27 forced-continuation witness from stock sources."""
import hashlib
import importlib.util
import json
import lzma
from pathlib import Path
import sys


SOURCE_COMMIT = "f8b69df0bff59e583dd7e48d30e69b4ed1d389e0"
ARCHIVE_RAW_SHA256 = "1397e6d798c73126fc547afffb4bb7f681645bd83665af9b7ae6a66e472c866d"


def load(path):
    spec = importlib.util.spec_from_file_location("stock_v1626", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def legal(stock, parents, state):
    out = []
    for index, view in enumerate(state):
        for site in view:
            try:
                stock.atomic(parents, state, index, site)
            except ValueError:
                continue
            out.append((index, site))
    return sorted(out)


def owner(state, site):
    return [i for i, view in enumerate(state) if site in view]


def main(v26_path, archive_path):
    stock = load(v26_path)
    parents = (-1, 0, 0, 1)
    before = ((0, 1, 3), (0, 1, 2, 3))
    assert legal(stock, parents, before) == [(0, 3), (1, 3)]
    arms = []
    for index in (0, 1):
        first = stock.atomic(parents, before, index, 3)
        after_first = tuple(map(tuple, first["after"]))
        unique = legal(stock, parents, after_first)
        assert unique == [(index, 1)]
        second = stock.atomic(parents, after_first, index, 1)
        after_second = tuple(map(tuple, second["after"]))
        assert legal(stock, parents, after_second) == []
        arms.append({
            "first_event": [index, 3],
            "after_first": [list(x) for x in after_first],
            "owner_at_1_after_first": owner(after_first, 1),
            "unique_continuation": [index, 1],
            "after_second": [list(x) for x in after_second],
            "owner_at_1_after_second": owner(after_second, 1),
            "terminal_legal_set": [],
        })

    raw = lzma.decompress(Path(archive_path).read_bytes())
    assert hashlib.sha256(raw).hexdigest() == ARCHIVE_RAW_SHA256
    doc = json.loads(raw)
    groups = [x for x in doc["instances"]
              if x["variant"] == "original" and x["code"] == "((())())"]
    assert len(groups) == 1
    cases = groups[0]["cases"]
    archived = []
    for case_index in (2, 3):
        case = cases[case_index]
        assert tuple(case["parents"]) == parents
        assert tuple(map(tuple, case["before"])) == before
        sequences = [tuple(map(tuple, path["events"])) for path in case["paths"]]
        archived.extend(sequences)
    expected = {((0, 3), (0, 1)), ((1, 3), (1, 1))}
    assert expected <= set(archived)

    result = {
        "source_commit": SOURCE_COMMIT,
        "archive_raw_sha256": ARCHIVE_RAW_SHA256,
        "parents": list(parents),
        "before": [list(x) for x in before],
        "initial_owner_at_1": owner(before, 1),
        "initial_legal_set": [list(x) for x in legal(stock, parents, before)],
        "arms": arms,
        "archived_case_indices": [2, 3],
        "archived_required_sequences": [[list(x) for x in seq]
                                         for seq in sorted(expected)],
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
