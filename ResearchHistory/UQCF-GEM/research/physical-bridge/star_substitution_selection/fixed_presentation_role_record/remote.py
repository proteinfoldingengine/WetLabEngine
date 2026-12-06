"""Verify a native M8 spectator write and its precise place in the emitted path."""
from collections import Counter
from itertools import combinations, permutations
import json
from unittest.mock import patch

from check import edge, mechanisms, universe, verifier
from model import clip, plain, state


def word(path):
    return [edge(a, b) for a, b in zip(path, path[1:])]


def compare_interval(path, spectator=3):
    raw = list(map(state, path))
    lowered, layers = clip(raw, 3)
    final = [plain(row) for row in lowered]
    edits = word(final)
    return dict(input_ranks=[verifier.covering_number(row) for row in raw],
                final_ranks=[verifier.covering_number(row) for row in final],
                layers=layers, input_edits=word(path), final_edits=edits,
                spectator_edits=[ev for ev in edits if ev[0] == spectator])


def all_interleavings():
    result = []
    for first in combinations(range(4), 2):
        path = [[[3], [3], [1], [2]]]
        acted = [False, False]
        for pos in range(4):
            row = 0 if pos in first else 1
            v = [s[:] for s in path[-1]]
            v[row] = [4] if acted[row] else [3, 4]
            acted[row] = True
            path.append(v)
        out = compare_interval(path)
        serial = first in [(0, 1), (2, 3)]
        assert (max(out["input_ranks"]) == 4) == serial
        assert out["spectator_edits"] == ([(3, 1, "+"), (3, 1, "-")] if serial else [])
        assert set(out["final_ranks"]) == ({2, 3} if serial else {3})
        result.append(dict(row_word=[ev[0] for ev in out["input_edits"]],
                           serial=serial, spectator_pulse=bool(out["spectator_edits"])))
    return result


def run():
    case = universe.case("M8", "support", 12, [1]*4, 3, [[0], [0], [1], [2]],
                         {"label": 0, "length": 2})
    baseline = mechanisms.produce(case)
    assert verifier.verify_record(case, baseline) == []
    facts = baseline["facts"]
    original = facts["original_path"][4:9]
    mapped = facts["mapped_path"][4:9]
    assert mapped == facts["compact_path"][4:9]
    assert original[0] == mapped[0] and original[-1] == mapped[-1]
    assert facts["layers"] == [{"peak": 4, "before": 17, "after": 25}]
    for i in range(4):
        assert [e for e in word(original) if e[0] == i] == [e for e in word(mapped) if e[0] == i]
    compact_out = compare_interval(mapped)
    original_out = compare_interval(original)
    assert compact_out["final_edits"] == word(baseline["path"][6:13])
    assert original_out["spectator_edits"] == []
    assert compact_out["final_edits"] == [
        (0,4,"+"), (3,1,"+"), (0,3,"-"), (1,4,"+"), (3,1,"-"), (1,3,"-")]
    calls = []
    def matched_input(vertices, q):
        calls.append(q)
        assert [plain(v) for v in vertices] == facts["mapped_path"]
        return clip(vertices[:4] + list(map(state, original)) + vertices[9:], q)
    with patch.object(mechanisms, "clip", matched_input):
        altered = mechanisms.produce(case)
    assert calls == [3]
    assert altered["facts"]["mapped_path"] == facts["mapped_path"]
    assert altered["facts"]["assignments"] == facts["assignments"]
    assert altered["path"][:7] == baseline["path"][:7]
    assert word(altered["path"][6:11]) == word(original)
    assert altered["path"][10:] == baseline["path"][12:]
    params = case["identity"][1]
    errors, _ = verifier._primitive(verifier._states(altered["path"]), params, 2, 3)
    assert not errors and altered["path"][0] == altered["path"][-1] == baseline["path"][0]
    rejection = verifier.verify_record(case, altered)
    assert rejection
    # Track each initially present row's own originals on both final paths.
    def ownership(path):
        owners = {(i,x): i for i,row in enumerate(path[0]) for x in row}
        snapshots = [owners.copy()]
        for i,x,sign in word(path):
            if sign == "-" and owners.get((i,x)) == i:
                owners[(i,x)] = -1
            snapshots.append(owners.copy())
        return snapshots
    a, b = ownership(baseline["path"]), ownership(altered["path"])
    assert all(s == a[6] for s in a[6:13]+b[6:11])
    assert a[6] == {(0,0):-1, (1,0):-1, (2,1):2, (3,2):3}
    # Test presentation dependence of the actual clipping kernel on the same serial interval.
    # Physical site names stay fixed. Only the numerical names of the four roles change.
    shadow_recipients = Counter()
    for order in permutations((1,2,3,4)):
        rename = dict(zip((1,2,3,4), order))
        renamed = [[[rename[x] for x in row] for row in v] for v in mapped]
        peak = state(renamed[2])
        augmented = mechanisms.shadow(peak)
        changed = edge(plain(peak), plain(augmented))
        assert changed[1:] == (1, "+") and 2 in peak[changed[0]]
        shadow_recipients[changed[0]] += 1
        out = compare_interval(renamed)
        for i in (2,3):
            assert any(e[0] == i for e in out["final_edits"]) == (i == changed[0])
    assert list(sorted(shadow_recipients.values())) == [6]*4
    return dict(factual_verifier_errors=[], baseline_edits=len(baseline["path"])-1,
                intervention_edits=len(altered["path"])-1, verifier_rejection=rejection,
                intervention_primitive_rank_endpoint_checks_pass=True,
                compact_interval=compact_out, original_interval=original_out,
                interleavings=all_interleavings(), recipient_counts_under_24_renamings=shadow_recipients)


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2))
