"""Test the archived packet and default shadow on the same nine-site preparations."""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, permutations
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "mirrored_record"))
import sweep as mirror

archive = mirror.nine.demo.parent / "v16.54-parent-support-connectivity"
digests = {
    "model.py": "3c01f1f348d1d9bc4a4b4ad6b501d41db24b02e54cfe8cd394eeac80152bbee7",
    "mechanisms.py": "6a54d4fbb6d26b7f07e08e62e42afabaeb45b12995a5686ec25d13942f85dbdb",
    "verifier.py": "19f3cb383e3976a72285ad30a0cd5a52a74b4b7f2e9a86653a2f8ecfbaaac150",
}
for name, digest in digests.items():
    assert sha256((archive / name).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(archive))
import mechanisms
import model

spec = spec_from_file_location("packet_verifier", archive / "verifier.py")
checker = module_from_spec(spec)
spec.loader.exec_module(checker)

K, PAYLOAD, MARKER = mirror.K, mirror.PAYLOAD, mirror.MARKER
LEAVES = mirror.LEAVES
NAMES = ("unmarked", "left", "right", "both")

def rows_from_frame(frame):
    return tuple(frozenset(mirror.old.holdings(frame, site)) for site in range(9))

def frame_from_rows(rows):
    return [sum(1 << i for i, row in enumerate(rows) if x in row) for x in range(K)]

def all_minimum_covers(rows):
    for size in range(1, K + 1):
        covers = [c for c in combinations(range(K), size) if all(row.intersection(c) for row in rows)]
        if covers:
            return covers
    raise AssertionError("no minimum cover")

def packet(rows, choice, q, kind="packet"):
    case = checker.item("M1", kind, K, [1] * len(rows), q, rows, list(choice))
    record = mechanisms.produce(case)
    assert record["status"] == "PASS"
    errors = checker.verify_record(case, record)
    assert not errors, errors
    return [tuple(map(frozenset, vertex)) for vertex in record["path"]]

def writes(path):
    events = []
    for before, after in zip(path, path[1:]):
        (change,) = [(i, x) for i, (a, b) in enumerate(zip(before, after)) for x in a ^ b]
        i, x = change
        assert x in after[i]
        events.append(change)
    return events

@lru_cache(None)
def profile(physical_rows):
    return tuple(mirror.nine.verifier.profile_check(mirror.nine.tree, K, frame_from_rows(physical_rows)))

def run():
    neutral, left, right = mirror.preparations()
    both = mirror.old.toggle(left, LEAVES[1], MARKER)
    frames = (neutral, left, right, both)
    starts = [rows_from_frame(frame) for frame in frames]
    covers = [all_minimum_covers(rows) for rows in starts]
    sizes = [len(c[0]) for c in covers]
    assert all(PAYLOAD not in c for choices in covers for c in choices)
    for frame in frames:
        for leaf in LEAVES:
            assert not frame[PAYLOAD] & (1 << leaf)
            mirror.nine.verifier.profile_check(mirror.nine.tree, K, mirror.old.toggle(frame, leaf, PAYLOAD))

    sweep_counts = Counter()
    default_changes = Counter()
    samples = {}
    for names in permutations(range(K)):
        inverse = {value: i for i, value in enumerate(names)}
        for physical in mirror.TRAVERSALS:
            for name, start, q in zip(NAMES, starts, sizes):
                rows = tuple(frozenset(names[x] for x in start[i]) for i in physical)
                path = packet(rows, (names[PAYLOAD], names[MARKER]), q)
                events = [(physical[i], inverse[x]) for i, x in writes(path)]
                expected = [(i, PAYLOAD) for i in physical if i in LEAVES and MARKER in start[i]]
                assert events == expected
                # Recover every primitive vertex in physical coordinates for the tree checker.
                inverse_sites = [physical.index(i) for i in range(9)]
                for vertex in path:
                    recovered = tuple(frozenset(inverse[x] for x in vertex[j]) for j in inverse_sites)
                    profile(recovered)
                sweep_counts[name] += 1
                if names == tuple(range(K)):
                    samples.setdefault(name, []).append(dict(writes=events, final_profile=profile(recovered)))

                default = model.shadow(rows)
                assert all((names[PAYLOAD] in a) == (names[PAYLOAD] in b) for a, b in zip(rows, default))
                default_changes[(name, rows != default)] += 1

    # Supplemental finite family control, fixed names. Match every primitive write on all eight cases.
    matching_pairs = []
    for pair in permutations(range(K), 2):
        matches = True
        for physical in mirror.TRAVERSALS:
            for start, q in zip(starts, sizes):
                path = packet(tuple(start[i] for i in physical), pair, q)
                expected = [(i, PAYLOAD) for i in physical if i in LEAVES and MARKER in start[i]]
                matches &= [(physical[i], x) for i, x in writes(path)] == expected
        if matches:
            matching_pairs.append(pair)

    post_erase = {}
    for name, frame, q in zip(NAMES[:3], frames, sizes):
        final = frame_from_rows(packet(rows_from_frame(frame), (PAYLOAD, MARKER), q)[-1])
        for child in LEAVES:
            if final[MARKER] & (1 << child):
                final = mirror.old.toggle(final, child, MARKER)
        mirror.nine.verifier.profile_check(mirror.nine.tree, K, final)
        assert final[MARKER] == neutral[MARKER]
        result = mirror.old.stock_loss(final, 2, PAYLOAD)
        post_erase[name] = dict(parent_loss=result, retained_payload_mask=final[PAYLOAD])
    assert [post_erase[n]["parent_loss"] for n in NAMES[:3]] == ["accepted", "non-leaf", "non-leaf"]
    return dict(preparations=frames, packet_runs=dict(sweep_counts), canonical_samples=samples,
                minimum_covers=dict(zip(NAMES, covers)), default_runs_with_original_payload_gain=0,
                default_changed={n:default_changes[n, True] for n in NAMES},
                default_unchanged={n:default_changes[n, False] for n in NAMES},
                ordered_pairs_tested=K*(K-1), pairs_matching_all_primitive_writes=matching_pairs,
                parent_loss_after_marker_erasure=post_erase, archive_hashes=digests)

if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
