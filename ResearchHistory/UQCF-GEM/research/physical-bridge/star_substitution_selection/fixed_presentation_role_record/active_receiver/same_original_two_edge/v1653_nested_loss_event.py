"""Replay every primitive prefix in archived E, then vary its erased role at fixed order."""
import hashlib
import json
import sys
from collections import Counter
from functools import lru_cache
from itertools import permutations
from pathlib import Path

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "demos").is_dir())
ARCHIVE = ROOT / "demos/v16.53-four-child-boundary"
PINS = {
    "producer.py": "0501a1b32c0a660646ff95ecbb8a37a8f2e04b80",
    "verifier.py": "54e23706c170d0bb82c1b78161290145b6b99af7",
    "cover.py": "7680cbacb22eac984f5377ad0b679e95b4632785",
    "coverage.py": "e90576a0285357f62ca2f9d9cac872b2a226e823",
    "feasibility.py": "9e995e21c9a477034a2fd4be615e28a2551b0bf9",
}
for filename, digest in PINS.items():
    data = (ARCHIVE / filename).read_bytes()
    assert hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest() == digest
sys.path.insert(0, str(ARCHIVE))
import producer
import verifier

TREE = producer.TREES["E"]
NODES = producer.layout(TREE)
Q, LEAF = NODES[0]


def row(state, site):
    return tuple(role for role, mask in enumerate(state) if mask & (1 << site))


@lru_cache(maxsize=8192)
def ranks(state):
    return tuple(verifier.profile_check(TREE, len(state), list(state)))


def edit(before, after):
    changes = [(role, a ^ b) for role, (a, b) in enumerate(zip(before, after)) if a != b]
    (role, mask), = changes
    assert mask.bit_count() == 1
    return mask.bit_length() - 1, role, bool(after[role] & mask)


def replay(start, target, order):
    k = len(order)
    end = producer.canonical(TREE, k, target, order=order)
    path = producer.normalize(start, TREE, k, target, order=order)
    verifier.path_check(TREE, k, target, path, start, end)
    return [tuple(s) for s in path]


def record_score(counter, predicted, actual):
    cell = ("TP" if actual else "FP") if predicted else ("FN" if actual else "TN")
    counter[cell] += 1


def score_factories(inner, k):
    target = [2, inner]
    counts = Counter()
    scores = {name: Counter(dict.fromkeys(("TP", "FP", "FN", "TN"), 0)) for name in
              ("rank_one", "rank_onset", "last_Q_loss", "rank_one_and_last_Q_loss")}
    for perm in ("identity", "reversal", "cyclic"):
        for mode in ("compact", "inflated"):
            start = producer.initial(TREE, k, target, perm, mode)
            for order in permutations(range(k)):
                path = replay(start, target, order)
                counts["calls"] += 1
                prior = None
                for i, state in enumerate(path[:-1]):
                    nxt = edit(state, path[i + 1])
                    deficit = ranks(state)[0] == 1
                    onset = deficit and i > 0 and ranks(path[i - 1])[0] == 2
                    loss = prior is not None and prior[0] == Q and not prior[2]
                    # Ground truth uses only the observed rank and the actual future edit.
                    actual = deficit and nxt[0] == LEAF and nxt[2]
                    for name, prediction in zip(scores, (deficit, onset, loss, deficit and loss)):
                        record_score(scores[name], prediction, actual)
                    if deficit and loss and actual:
                        counts["same_role_at_leaf"] += int(prior[1] == nxt[1])
                    counts["prefixes_with_successor"] += 1
                    prior = nxt
    return {"inner_rank": inner, "palette_size": k, **counts, "scores": scores}


def prepared(k, x):
    # Q's restricted stock palette is ordered (x, k-2, k-1). Embed its own
    # canonical three-role state below the full outer root. Leaf holds role 0.
    inside = producer.canonical(TREE[0], 3, [3])
    sites = producer.vertices(NODES, Q)
    raw = [1] * k
    raw[0] |= 1 << LEAF
    for role, local in zip((x, k - 2, k - 1), inside):
        raw[role] |= sum(1 << v for pos, v in enumerate(sites) if local & (1 << pos))
    return raw


def ambiguity_family(k):
    baseline = None
    base_prefix = None
    gains = []
    for x in range(1, k - 2):
        path = replay(prepared(k, x), [2, 3], tuple(range(k)))
        edits = [edit(a, b) for a, b in zip(path, path[1:])]
        t = next(i for i, (site, _, _) in enumerate(edits) if site == LEAF)
        assert edits[t - 1] == (Q, x, False) and edits[t] == (LEAF, x, True)
        assert ranks(path[t]) == (1, 3) and row(path[t], Q) == (0, k - 2, k - 1)
        assert row(path[t], LEAF) == (0,)
        # Every primitive time index is included, even if the leaf never changed.
        history = tuple((row(s, 0), row(s, LEAF), ranks(s)) for s in path[:t + 1])
        key = (path[t], history, path[-1])
        if baseline is None:
            baseline = key
            base_prefix = path[:t + 1]
        assert key == baseline
        for first, other in zip(base_prefix, path[:t + 1], strict=True):
            renamed = list(first)
            renamed[1], renamed[x] = renamed[x], renamed[1]
            assert tuple(renamed) == other and first[0] == other[0]
        gains.append(x)
    state, history, end = baseline
    assert set(gains) == set(range(k)) - set(row(state, Q))
    return {"k": k, "preparations": len(gains), "actual_next_leaf_gains": gains,
            "required_extra_fixed_length_bits": (len(gains) - 1).bit_length(),
            "pause_step": len(history) - 1, "common_pause_masks": state,
            "rank_history": [pair[-1] for pair in history], "common_endpoint_masks": end}


class StopAfterLeaf(BaseException):
    """Stop the intervention at its registered readout, outside archive error wrapping."""


def live_arm(k, x, spare, mode):
    stock = producer.replace_role
    result = {}

    def observed(cur, nodes, child, old, new, path):
        outer = nodes == NODES
        if outer and child == LEAF and "pause" in result:
            # Confirm the unchanged outer cross dispatched this real leaf call.
            dispatch = sys._getframe(1)
            assert (dispatch.f_code.co_name, dispatch.f_back.f_code.co_name) == ("replace", "cross")
            a = len(path) - 1
            stock(cur, nodes, child, old, new, path)
            result["args"] = (child, old, new)
            result["pre_leaf"] = tuple(path[a])
            result["first_leaf"] = edit(path[a], path[a + 1])
            result["prefix"] = tuple(tuple(s) for s in path[:a + 2])
            raise StopAfterLeaf
        stock(cur, nodes, child, old, new, path)
        if outer and child == Q and old == x and new == 0 and "pause" not in result:
            result["pause"] = len(path) - 1
            assert ranks(tuple(cur)) == (1, 3) and edit(path[-2], cur) == (Q, x, False)
            assert row(cur, LEAF) == (0,) and spare not in row(cur, Q)
            if mode == "resolve":
                stock(cur, nodes, Q, 0, spare, path)
            if mode == "sham":
                sites = [v for v in producer.vertices(nodes, Q) if cur[0] & (1 << v)]
                for v in sites:
                    cur[spare] |= 1 << v
                    path.append(cur[:])
                for v in reversed(sites):
                    cur[spare] &= ~(1 << v)
                    path.append(cur[:])

    producer.replace_role = observed
    try:
        producer.normalize(prepared(k, x), TREE, k, [2, 3], order=tuple(range(k)))
    except StopAfterLeaf:
        pass
    finally:
        producer.replace_role = stock
    assert result["first_leaf"] == (LEAF, x, True) and result["args"] == (LEAF, 0, x)
    assert row(result["pre_leaf"], LEAF) == (0,)
    for i, state in enumerate(result["prefix"]):
        parent, inner = ranks(state)
        assert abs(parent - 2) + abs(inner - 3) <= 1
        if i:
            edit(result["prefix"][i - 1], state)
    return result


def intervention(k):
    opportunities = 0
    example = None
    for x in range(1, k - 2):
        for spare in range(1, k - 2):
            if x == spare:
                continue
            arms = {mode: live_arm(k, x, spare, mode) for mode in ("untouched", "resolve", "sham")}
            base, resolve, sham = (arms[key] for key in ("untouched", "resolve", "sham"))
            pause = base["pause"]
            assert all(a["pause"] == pause and a["prefix"][:pause + 1] == base["prefix"][:pause + 1]
                       for a in arms.values())
            assert ranks(resolve["pre_leaf"]) == (2, 3)
            assert base["pre_leaf"] == sham["pre_leaf"] and ranks(sham["pre_leaf"]) == (1, 3)
            assert row(sham["pre_leaf"], LEAF) == row(resolve["pre_leaf"], LEAF)
            footprints = []
            for a in (resolve, sham):
                segment = a["prefix"][pause:-1]
                footprints.append([edit(s, t)[0] for s, t in zip(segment, segment[1:])])
            assert footprints[0] and footprints[0] == footprints[1]
            assert all(a["first_leaf"] == base["first_leaf"] for a in arms.values())
            if example is None:
                example = {"lost": x, "spare": spare, "pause_step": pause,
                           "intervened_sites": footprints[0],
                           "masks_before_leaf": {m: a["pre_leaf"] for m, a in arms.items()},
                           "first_leaf_edit": base["first_leaf"]}
            opportunities += 1
    return {"k": k, "matched_triples": opportunities, "example": example}


if __name__ == "__main__":
    factories = [score_factories(inner, k) for inner in (2, 3)
                 for k in (inner + 1, inner + 2)]
    families = [ambiguity_family(k) for k in (4, 5, 6, 7, 11, 19, 35)]
    controls = [intervention(k) for k in (5, 7, 11)]
    print(json.dumps({"factory_sweep": factories, "constructed": families,
                      "live_interventions": controls}, indent=2))
