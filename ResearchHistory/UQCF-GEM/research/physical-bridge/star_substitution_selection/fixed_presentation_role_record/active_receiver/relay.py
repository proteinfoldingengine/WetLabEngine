"""Reproduce the M6→M9 receiver relay with the archived programs and both verifiers.

Run from the repository root. The inherited clearance loader uses the Git history.
"""
from copy import deepcopy
from hashlib import sha1, sha256
from itertools import combinations
import json
from pathlib import Path
import sys

SRC = Path(__file__).resolve().parents[5] / "demos/v16.54-parent-support-connectivity"
for name, expected in {
    "mechanisms.py": "ab3541cba29d5e1ebd4fe6c56128daf020c1a81f",
    "universe.py": "517ab8e20bc364c106e9a9b3ffaac23dc3a3b258",
    "verifier.py": "e19999dfd46cd134d8191a59da7b8bf2cdb74b43",
    "model.py": "a4a6407990c36084ab3b6e8e7da9022a4f9d63a8",
    "inherited_binding.py": "528d40b034d670b1ace3c4d75d84d62df3cef923",
}.items():
    data = (SRC / name).read_bytes()
    assert sha1(f"blob {len(data)}\0".encode() + data).hexdigest() == expected
sys.path.insert(0, str(SRC))
import mechanisms
import universe
import verifier


def rows(words):
    return [list(map(int, w)) for w in words.split()]


def swap_target(case, a, b):
    choice = case["identity"][3]
    choice["target"] = [sorted({a:b, b:a}.get(x, x) for x in row)
                        for row in choice["target"]]


def main_case(shift=2, relabel=True):
    case = universe.guard_case(3, 4, 20, shift, 1, "M9")
    if relabel:
        swap_target(case, 1, 3)
    case["identity"][2] = rows("256 234 247 347 035 126 346 157 014 013 "
                                "12345 027 167 567 156 045 046 125 036 237")
    return case


def early_case():
    case = universe.guard_case(3, 4, 20, 1, 1, "M9")
    swap_target(case, 1, 5)
    case["identity"][2] = rows("034 345 234 035 135 235 045 145 245 012 "
                                "1234 016 017 026 027 126 127 367 467 567")
    return case


def padded_case(count):
    case = early_case()
    _, p, old, choice = case["identity"]
    p["a"] = [3]*count
    target = choice["target"]
    if count == 21:
        case["identity"][2] = old[:10] + [old[19],old[10],[1,2,4,5]] + old[11:19]
        choice["target"] = target + [target[0]]
    elif count == 22:
        p["N"] = 11
        case["identity"][2] = old[:10] + [old[9],old[10],[1,2,4,5]] + old[11:]
        choice["target"] = target[:11] + [target[1]] + target[11:] + [target[0]]
    else:
        raise ValueError("unknown preparation")
    return case


def digest(record):
    return sha256(json.dumps(record, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def run(case, expected_errors=()):
    record = mechanisms.produce(case)
    errors = verifier.verify_record(case, record)
    assert errors == list(expected_errors), errors
    assert not verifier.verify_nested(record["nested_path"], record["nodes"],
                                      {int(v): q for v,q in record["targets"].items()},
                                      case["identity"][1]["k"])
    return record


def pair(case, extra, expected_errors=()):
    other = deepcopy(case)
    other["identity"][2][0] = sorted(other["identity"][2][0] + [extra])
    return run(case, expected_errors), run(other, expected_errors)


def word(path, row):
    edits = []
    for before, after in zip(path, path[1:]):
        a, b = set(before[row]), set(after[row])
        if a != b:
            x, = a ^ b
            edits.append(("+" if x in b else "-") + str(x))
    return edits


def summaries(records, row):
    result = []
    for r in records:
        site = r["nodes"][0][row]
        leaves = r["nodes"][site]
        p = r["facts"]["parent_record"]["facts"]
        cuts = [e for e in r["facts"]["clearance"] if e["child"] == site]
        result.append(dict(record_sha256=digest(r), initial_rank=r["tau"][0],
                           parent_edits=len(r["path"])-1, nested_edits=len(r["nested_path"])-1,
                           layers=p["layers"], raw_receiver=word(p["preliminary_path"],row),
                           emitted_receiver=word(r["path"],row),
                           clearances=[[e["x"],e["y"]] for e in cuts],
                           final_leaves=[r["nested_path"][-1][v][0] for v in leaves]))
    return result


def receiver_reads(record, row):
    site = record["nodes"][0][row]
    leaves = record["nodes"][site]
    out = []
    fine = record["nested_path"]
    for e in record["facts"]["clearance"]:
        if e["child"] != site:
            continue
        before = fine[e["start"]]
        active = set().union(*(before[v] for v in leaves))
        spare = sorted(set(before[site]) - active)
        recipient, = [v for v in leaves if e["x"] in before[v]]
        assert e["y"] == spare[0]
        assert fine[e["end"]][recipient] == [e["y"]]
        out.append(dict(before_frame=e["start"], old=e["x"], spare=spare,
                        written=e["y"], leaf=recipient))
    return out


def ownership(record, common_start, stop=None):
    # One token per initially held site/role of the shared narrow table.
    # In the wide arm the sole extra parent incidence is gained empty.
    fine = record["nested_path"]
    parents = {c:i for i,cs in enumerate(record["nodes"]) for c in cs}
    by_site = {(v,x):{v} for v,row in enumerate(common_start) for x in row}
    steps = len(fine) - 1 if stop is None else stop
    for index in range(steps):
        before, after = fine[index:index + 2]
        (v,x), = [(v,x) for v,(a,b) in enumerate(zip(before,after)) for x in set(a)^set(b)]
        if x in before[v]:
            payload = by_site.pop((v,x),set())
            by_site.setdefault((parents[v],x),set()).update(payload)
        else:
            assert not by_site.get((v,x))
    owners = {(origin,x):v for (v,x),origins in by_site.items() for origin in origins}
    assert len(owners) == sum(map(len,common_start))
    return owners


def witness():
    case = main_case()
    a, b = records = pair(case, 7)
    # Independent four-set containment certificate for the prepared peaks.
    exterior = case["identity"][2][:10] + case["identity"][2][11:]
    missing = [q for q in combinations(range(8),4) if not any(set(t)<=set(q) for t in exterior)]
    assert missing == [(1,3,4,5)]
    fine_a, fine_b = a["nested_path"], b["nested_path"]
    assert [(i,x) for i,(u,v) in enumerate(zip(fine_a[0],fine_b[0]))
            for x in set(u)^set(v)] == [(1,7)]
    peak_result = []
    for rec in records:
        raw = rec["facts"]["parent_record"]["facts"]["preliminary_path"]
        peak_result.append([i for i,s in enumerate(raw) if verifier.covering_number(s)>4])
    assert peak_result == [[1,2],[]]
    s, t = summaries(records,10)
    assert s["raw_receiver"] == t["raw_receiver"] == ["-2","-3","+6","-5"]
    assert s["emitted_receiver"] == ["+0","-2","-3","-0","+6","-5"]
    assert t["emitted_receiver"] == t["raw_receiver"]
    reads = [receiver_reads(r,10) for r in records]
    assert [(x["old"],x["written"],x["leaf"]) for x in reads[0]] == [
        (2,0,43),(3,4,44),(0,5,43),(5,6,43)]
    assert [(x["old"],x["written"],x["leaf"]) for x in reads[1]] == [
        (2,4,43),(3,5,44),(5,6,44)]
    ra, rb = reads[0][-1]["before_frame"], reads[1][-1]["before_frame"]
    def differences(left,right):
        return [i for i,(u,v) in enumerate(zip(left,right)) if u!=v]
    assert differences(fine_a[ra],fine_b[rb]) == differences(fine_a[-1],fine_b[-1]) == [43,44]
    assert fine_a[ra][43:45] == fine_b[rb][43:45][::-1] == [[5],[4]]
    assert s["final_leaves"] == [1,6,4] and t["final_leaves"] == [1,4,6]
    owners_a, owners_b = (ownership(r,fine_a[0]) for r in records)
    assert owners_a == owners_b and len(owners_a) == 130
    assert 43 not in owners_a.values() and 44 not in owners_a.values()
    before_a = ownership(a, fine_a[0], ra)
    before_b = ownership(b, fine_a[0], rb)
    assert before_a == before_b and 43 not in before_a.values() and 44 not in before_a.values()
    # The candidate source bit has no primitive loss in the wide arm until after
    # the first focal read (and may survive throughout).
    source_prefix = [word(path[:r[0]["before_frame"]+1],1)
                     for path,r in zip((fine_a,fine_b),reads)]
    assert source_prefix == [[], []]
    return dict(exterior_gain=dict(parent_row=0,nested_site=1,role=7),
                uncovered_four_set=missing, raw_peak_frames=peak_result,
                arms=[s,t], reads=reads, source_prefix_edits=source_prefix,
                identical_terminal_original_owners=len(owners_a),
                only_differing_sites_before_last_read_and_at_return=[43,44])


def main():
    early = summaries(pair(early_case(),1),10)
    assert early[0]["clearances"] == [[2,0],[0,4]] and early[1]["clearances"] == [[2,4]]
    assert early[0]["final_leaves"] == early[1]["final_leaves"]
    rejected = ["prescribed guard assignment","target guard changed prematurely"]
    wide = summaries(pair(padded_case(21),1,rejected),12)
    accepted = summaries(pair(padded_case(22),1),12)
    choices = {}
    for shift, relabel in ((1,False), (2,False), (1,True)):
        control = summaries(pair(main_case(shift,relabel),7),10)
        if not relabel:
            assert control[0]["clearances"] == control[1]["clearances"]
        choices[f"shift_{shift}_relabel_{relabel}"] = control
    return dict(main=witness(), early_twenty=early, target_and_shift_controls=choices,
                extension_21=dict(full_verifier_errors=rejected,arms=wide),
                extension_22=dict(full_verifier_errors=[],arms=accepted))


if __name__ == "__main__":
    print(json.dumps(main(), indent=2, sort_keys=True))
