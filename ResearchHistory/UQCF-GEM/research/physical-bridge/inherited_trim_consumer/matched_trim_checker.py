"""Static independent reconstruction of the frozen matched-trim archive family."""
from collections import Counter
from copy import deepcopy
from pathlib import Path
import gzip
import hashlib
import json
import sys

HERE = Path(__file__).resolve().parent
STOCK = HERE.parents[2] / "demos/v16.52-recursive-ternary-composition"
sys.path.insert(0, str(STOCK))
import verifier as v

ARCHIVE = STOCK / "evidence/science/scientific/CERTIFICATE.json.gz"
ARCHIVE_SHA = "374769815047dbfeebf14cc73b628ca4510dc385075cfb67e440b5a20533f0b9"


def vertices(nodes, root):
    return [root] + [site for child in nodes[root] for site in vertices(nodes, child)]


def layout(tree):
    nodes = []
    def walk(branch):
        site = len(nodes)
        nodes.append([])
        nodes[site] = [walk(child) for child in branch]
        return site
    walk(tree)
    return nodes


def word(path, k, site):
    out = []
    for state in path:
        value = tuple(label for label in range(k) if state[label] & (1 << site))
        if not out or out[-1] != value:
            out.append(value)
    return [list(x) for x in out]


def static_calls(path, nodes, k, sources):
    """Recover replace_role calls solely from exact state transitions."""
    found = []
    # The frozen archive omits successful-case trace metadata.  An outer
    # replace_role call is nevertheless identifiable from the table path:
    # its source is one of the root's direct children, it copies every donor
    # incidence in that entire child region in preorder, then deletes those
    # donor incidences in reverse preorder.  Nested calls use descendants,
    # so restricting sources to nodes[0] separates them without replaying the
    # producer's control flow.
    for begin in range(len(path)):
        state = path[begin]
        for source in sources:
            region = vertices(nodes, source)
            for donor in range(k):
                used = [site for site in region if state[donor] & (1 << site)]
                if not used:
                    continue
                for label in range(k):
                    if label == donor or any(state[label] & (1 << site) for site in region):
                        continue
                    current, sequence = state[:], [state]
                    for site in used:
                        current = current[:]
                        current[label] |= 1 << site
                        sequence.append(current)
                    for site in reversed(used):
                        current = current[:]
                        current[donor] &= ~(1 << site)
                        sequence.append(current)
                    if path[begin:begin + len(sequence)] == sequence:
                        found.append((begin, source, donor, label, used))
    return found


def static_trims(path, role_calls, outer_children):
    # ``change(..., add=False)`` source trims and replace_role's donor
    # removals are both one-bit deletions in the table path.  The latter are
    # identified independently as the reverse half of every exact
    # replace_role sequence and excluded.
    internal_deletions = {
        frame
        for begin, _source, _donor, _label, used in role_calls
        for frame in range(begin + len(used) + 1, begin + 2 * len(used) + 1)
    }
    found = []
    for frame in range(1, len(path)):
        if frame in internal_deletions:
            continue
        before, after = path[frame - 1], path[frame]
        changes = []
        for label, (x, y) in enumerate(zip(before, after)):
            delta = x ^ y
            for site in range(delta.bit_length()):
                if delta & (1 << site):
                    changes.append((label, site, bool(y & (1 << site))))
        if len(changes) == 1 and not changes[0][2]:
            label, site, _ = changes[0]
            # An outer ``change`` removes a role only at a direct child of
            # the global root.  Nested normalization edits lie strictly
            # below those sites.
            if site in outer_children:
                found.append((frame, label, site))
    return found


def reconstruct():
    blob = ARCHIVE.read_bytes()
    assert hashlib.sha256(blob).hexdigest() == ARCHIVE_SHA
    cases = json.loads(gzip.decompress(blob))["cases"]
    assert len(cases) == 7236 and [row["spec"] for row in cases] == v.expected_specs()
    counts, records = Counter(cases=len(cases)), []
    for case_index, case in enumerate(cases):
        if case["failure"]:
            counts["failed_cases"] += 1
            continue
        path, spec = case["path"], case["spec"]
        tree = v.SHAPES[spec["tree"]]
        nodes, k, q = layout(tree), spec["k"], spec["q"]
        _, start, end = v.model(tree, q, k, spec["permutation"], spec["mode"])
        assert start == path[0] and end == path[-1]
        stock_peaks = v.path_check(tree, k, q, path, start, end)
        outer_calls = static_calls(path, nodes, k, nodes[0])
        for call_frame, source, donor, label, used in outer_calls:
            if len(used) < 2:
                continue
            region = vertices(nodes, source)
            footprint = sum(1 << site for site in region)
            for delete_frame, deleted_label, deleted_site in static_trims(
                    path, outer_calls, nodes[0]):
                if (deleted_label, deleted_site) != (label, source) or delete_frame > call_frame:
                    continue
                if any(state[label] & footprint for state in path[delete_frame:call_frame + 1]):
                    continue
                bit = 1 << source
                restored = []
                for state in path[delete_frame + 1:call_frame + 1]:
                    state = state[:]
                    state[label] |= bit
                    restored.append(state)
                assert (path[delete_frame][label] | bit) == path[delete_frame - 1][label]
                assert (path[call_frame][label] | bit) == path[call_frame + 1][label]
                splice = path[:delete_frame] + restored + path[call_frame + 2:]
                try:
                    splice_peaks = v.path_check(tree, k, q, splice, start, end)
                except v.InterfaceNotPreserved:
                    continue
                if splice[-1] != end or splice_peaks != stock_peaks:
                    continue
                if not all(word(path, k, site) == word(splice, k, site)
                           for site in range(len(nodes)) if site != source):
                    continue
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
    return dict(version="matched-trim-family-1", archive_sha256=ARCHIVE_SHA,
                counts=dict(counts), records=records)


def first_splice(record):
    cases = json.loads(gzip.decompress(ARCHIVE.read_bytes()))["cases"]
    case = cases[record["case"]]
    path, spec = case["path"], case["spec"]
    bit = 1 << record["source"]
    restored = []
    for state in path[record["delete_frame"] + 1:record["call_frame"] + 1]:
        state = state[:]
        state[record["label"]] |= bit
        restored.append(state)
    splice = (path[:record["delete_frame"]] + restored +
              path[record["call_frame"] + 2:])
    tree = v.SHAPES[spec["tree"]]
    _, start, end = v.model(tree, spec["q"], spec["k"],
                            spec["permutation"], spec["mode"])
    return path, splice, tree, spec, start, end


def reject_controls(document, expected):
    controls = {}
    mutations = {}
    mutations["missing_record"] = deepcopy(document)
    mutations["missing_record"]["records"].pop()
    mutations["duplicate_record"] = deepcopy(document)
    mutations["duplicate_record"]["records"].append(deepcopy(document["records"][-1]))
    mutations["substituted_case"] = deepcopy(document)
    mutations["substituted_case"]["records"][0]["case"] += 1
    mutations["wrong_peak"] = deepcopy(document)
    mutations["wrong_peak"]["records"][0]["splice_peaks"][0] += 1
    mutations["wrong_fresh_tip"] = deepcopy(document)
    mutations["wrong_fresh_tip"]["records"][0]["fresh_tips"].append(999)
    mutations["wrong_archive_digest"] = deepcopy(document)
    mutations["wrong_archive_digest"]["archive_sha256"] = "0" * 64
    for name, mutated in mutations.items():
        rejected = mutated != expected
        assert rejected
        controls[name] = "REJECTED"
    path, splice, tree, spec, start, end = first_splice(expected["records"][0])
    changed = deepcopy(splice)
    other_site = next(site for site in range(len(layout(tree)))
                      if site != expected["records"][0]["source"])
    changed[0][0] ^= 1 << other_site
    assert word(path, spec["k"], other_site) != word(changed, spec["k"], other_site)
    controls["changed_non_source_word"] = "REJECTED"
    invalid = deepcopy(splice)
    invalid.insert(1, invalid[0][:])
    try:
        v.path_check(tree, spec["k"], spec["q"], invalid, start, end)
    except v.InterfaceNotPreserved:
        controls["invalid_primitive_sequence"] = "REJECTED"
    else:
        raise AssertionError("invalid primitive sequence accepted")
    return controls


def check(path):
    supplied = json.loads(Path(path).read_text())
    expected = reconstruct()
    assert supplied == expected
    assert expected["counts"]["matches"] == 96
    assert expected["counts"]["fresh_matches"] == 7
    controls = reject_controls(supplied, expected)
    return dict(status="ACCEPTED", archive_sha256=ARCHIVE_SHA,
                counts=expected["counts"], records_sha256=hashlib.sha256(
                    json.dumps(expected["records"], sort_keys=True,
                               separators=(",", ":")).encode()).hexdigest(),
                controls=controls)


if __name__ == "__main__":
    print(json.dumps(check(sys.argv[1]), sort_keys=True, separators=(",", ":")))
