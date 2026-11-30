"""Dynamic producer for the prospectively frozen matched-trim archive family."""
from collections import Counter
from pathlib import Path
import gzip
import hashlib
import json

from audit import p, v, capture

HERE = Path(__file__).resolve().parent
ARCHIVE = (HERE.parents[2] / "demos/v16.52-recursive-ternary-composition/"
           "evidence/science/scientific/CERTIFICATE.json.gz")
ARCHIVE_SHA = "374769815047dbfeebf14cc73b628ca4510dc385075cfb67e440b5a20533f0b9"


def word(path, k, site):
    out = []
    for state in path:
        value = tuple(label for label in range(k) if state[label] & (1 << site))
        if not out or out[-1] != value:
            out.append(value)
    return [list(x) for x in out]


def produce():
    blob = ARCHIVE.read_bytes()
    assert hashlib.sha256(blob).hexdigest() == ARCHIVE_SHA
    cases = json.loads(gzip.decompress(blob))["cases"]
    assert len(cases) == 7236 and [row["spec"] for row in cases] == p.specs()
    counts, records = Counter(cases=len(cases)), []
    for case_index, case in enumerate(cases):
        trims, calls = capture(case, Counter())
        if case["failure"]:
            counts["failed_cases"] += 1
            continue
        path, spec = case["path"], case["spec"]
        tree = p.TREES[spec["tree"]]
        nodes, k, q = p.layout(tree), spec["k"], spec["q"]
        _, start, end = v.model(tree, q, k, spec["permutation"], spec["mode"])
        stock_peaks = v.path_check(tree, k, q, path, start, end)
        for call_frame, source, donor, label in calls:
            region = p.vertices(nodes, source)
            footprint = sum(1 << site for site in region)
            used = [site for site in region if path[call_frame][donor] & (1 << site)]
            if len(used) < 2:
                continue
            for delete_frame, deleted_label, deleted_site in trims:
                if (deleted_label, deleted_site) != (label, source) or delete_frame > call_frame:
                    continue
                if any(state[label] & footprint for state in path[delete_frame:call_frame + 1]):
                    continue
                bit = 1 << source
                def restore(state):
                    out = state[:]
                    out[label] |= bit
                    return out
                assert restore(path[delete_frame]) == path[delete_frame - 1]
                assert restore(path[call_frame]) == path[call_frame + 1]
                splice = (path[:delete_frame] +
                          [restore(state) for state in path[delete_frame + 1:call_frame + 1]] +
                          path[call_frame + 2:])
                assert splice[call_frame - 1] == path[call_frame + 1]
                splice_peaks = v.path_check(tree, k, q, splice, start, end)
                assert splice[-1] == path[-1] == end and splice_peaks == stock_peaks
                assert all(word(path, k, site) == word(splice, k, site)
                           for site in range(len(nodes)) if site != source)
                fresh = [site for site in used if site != source and
                         not any(state[label] & (1 << site) for state in path[:call_frame + 1]) and
                         all(state[label] & (1 << site) for state in path[call_frame + 2 * len(used):])]
                records.append(dict(case=case_index, delete_frame=delete_frame,
                                    call_frame=call_frame, source=source, donor=donor,
                                    label=label, used=used, fresh_tips=fresh,
                                    stock_peaks=stock_peaks, splice_peaks=splice_peaks))
    records.sort(key=lambda row: (row["case"], row["delete_frame"], row["call_frame"],
                                  row["source"], row["donor"], row["label"]))
    counts["matches"] = len(records)
    counts["fresh_matches"] = sum(bool(row["fresh_tips"]) for row in records)
    counts["fresh_tip_sites"] = sum(len(row["fresh_tips"]) for row in records)
    assert counts["matches"] == 96 and counts["fresh_matches"] == 7
    return dict(version="matched-trim-family-1", archive_sha256=ARCHIVE_SHA,
                counts=dict(counts), records=records)


if __name__ == "__main__":
    print(json.dumps(produce(), sort_keys=True, separators=(",", ":")))
