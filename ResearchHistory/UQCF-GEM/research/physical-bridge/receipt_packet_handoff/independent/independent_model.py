"""Independent finite reconstruction for the receipt-to-M1 diagnostic.

This module imports no original producer, verifier, or primary replay.  It uses
bit-mask subset enumeration for the occurrence receipts and a closed-form
derivation of the three-root route.  Its declared universe is exactly the six
permutations of three indexed views, with two occurrence arms per permutation.
No scientific execution was performed while this file was being prepared.
"""

from itertools import permutations

PARENTS = [-1, 0, 0, 0, 1, 1]
ARMS = {
    "active": {"before": [1, 23, 47], "source": 2},
    "quiet": {"before": [5, 23, 43], "source": 0},
}
LEAF = 2
CHILDREN = [1, 2, 3]


def decode(mask, width=6):
    return [v for v in range(width) if mask & (1 << v)]


def encode(row):
    return sum(1 << v for v in row)


def reindex(old, permutation):
    """permutation[i] is the new address of original view i."""
    out = [None] * len(old)
    for i, value in enumerate(old):
        out[permutation[i]] = value
    return out


def union_of(masks, selected=None):
    result = 0
    for i, mask in enumerate(masks):
        if selected is None or selected & (1 << i):
            result |= mask
    return result


def minimum_witnesses(masks, children_mask):
    if children_mask == 0:
        return [0]
    witnesses = []
    minimum = len(masks) + 1
    # This exhausts masks of indexed views, not producer cover witnesses.
    for selected in range(1, 1 << len(masks)):
        if union_of(masks, selected) & children_mask != children_mask:
            continue
        width = selected.bit_count()
        if width < minimum:
            minimum, witnesses = width, [selected]
        elif width == minimum:
            witnesses.append(selected)
    if not witnesses:
        raise ValueError("uncovered child set")
    return witnesses


def children_mask(parents, masks, parent):
    union = union_of(masks)
    return sum(
        1 << child
        for child in range(1, len(parents))
        if parents[child] == parent and union & (1 << child)
    )


def local_cover(parents, masks, parent):
    kids = children_mask(parents, masks, parent)
    return minimum_witnesses(masks, kids)[0].bit_count()


def global_cover(parents, masks):
    return max([1] + [local_cover(parents, masks, v) for v in range(len(parents))])


def legal_views(parents, masks):
    return all(
        mask & 1
        and mask < (1 << len(parents))
        and all(
            not mask & (1 << v) or mask & (1 << parents[v])
            for v in range(1, len(parents))
        )
        for mask in masks
    )


def receipt(permutation, arm):
    spec = ARMS[arm]
    return atomic_from(permutation, spec["before"], spec["source"], LEAF)


def atomic_from(permutation, original_masks, original_source, leaf):
    before = reindex(original_masks, permutation)
    index = permutation[original_source]
    assert legal_views(PARENTS, before)
    assert before[index] & (1 << leaf)
    assert not any(
        PARENTS[v] == leaf and before[index] & (1 << v)
        for v in range(1, len(PARENTS))
    )
    after = before.copy()
    after[index] &= ~(1 << leaf)
    assert legal_views(PARENTS, after)
    assert union_of(before) == union_of(after)
    parent = PARENTS[leaf]
    kids = children_mask(PARENTS, before, parent)
    minima = minimum_witnesses(before, kids)
    lost_all_old_minima = bool(minima) and all(
        union_of(after, selected) & kids != kids for selected in minima
    )
    hb, ha = global_cover(PARENTS, before), global_cover(PARENTS, after)
    return {
        "version": "16.26",
        "genesis": "v16.26-common-genesis",
        "parents": PARENTS,
        "before": [decode(mask) for mask in before],
        "after": [decode(mask) for mask in after],
        "index": index,
        "leaf": leaf,
        "parent": parent,
        "tau_before": minima[0].bit_count(),
        "tau_after": local_cover(PARENTS, after, parent),
        "h_before": hb,
        "h_after": ha,
        "delta_h": ha - hb,
        "trigger": lost_all_old_minima,
    }


def factor_receipt(atomic):
    return {
        "version": "16.26",
        "genesis": "v16.26-common-genesis",
        "parents": atomic["parents"],
        "before": atomic["before"],
        "after": atomic["after"],
        "h_before": atomic["h_before"],
        "h_after": atomic["h_after"],
        "steps": [atomic],
    }


def project(rows):
    return [[i for i, row in enumerate(rows) if child in row] for child in CHILDREN]


def canonical(rows):
    return [sorted(row) for row in rows]


def roots(permutation):
    u, v = permutation[1], permutation[2]
    both = {u, v}
    return {
        "A": canonical([both, both, {v}]),
        "Z": canonical([both, {u}, {v}]),
        "B": canonical([both, both, both]),
        "E": canonical([both, {u}, both]),
    }


def root_tau(rows):
    """Exact hitting number by enumerating all subsets of the fixed palette."""
    encoded = [encode(row) for row in rows]
    legal = [
        selected
        for selected in range(8)
        if all(selected & row for row in encoded)
    ]
    if not legal:
        raise ValueError("unhittable root")
    return min(selected.bit_count() for selected in legal)


def root_path(permutation, q):
    """Closed form for this fixture, not an implementation of layers/clip."""
    r = roots(permutation)
    if q == 2:
        return [r["Z"]], [r["Z"]], []
    if q != 1:
        raise ValueError("outside frozen diagnostic cap domain")
    # The first shadow uses the smaller of the two indispensable holders.
    # If this is u, it gives E; if it is v, it gives A.  Joining opposite
    # endpoints adds the missing gain before removing the other incidence.
    reverse = permutation[1] < permutation[2]
    ends = (r["E"], r["A"]) if reverse else (r["A"], r["E"])
    return [ends[0], r["B"], ends[1]], [ends[0], r["Z"], ends[1]], [
        {"peak": 2, "before": 3, "after": 3}
    ]


def case(permutation, arm, validated=False, cap=None):
    atomic = receipt(permutation, arm)
    q = atomic["tau_before"] if cap is None else cap
    params = {"kind": "layers", "q": q}
    choice = {}
    if validated:
        params.update({"k": 3, "a": [1, 1, 1]})
        choice["peak"] = atomic["tau_after"]
    return {"identity": ["M1", params, project(atomic["after"]), choice]}


def certificate(permutation, arm, validated=False, cap=None):
    c = case(permutation, arm, validated, cap)
    q = c["identity"][1]["q"]
    path, original, layers = root_path(permutation, q)
    return {
        "identity": c["identity"],
        "status": "PASS",
        "path": path,
        "tau": [root_tau(vertex) for vertex in path],
        "facts": {"original_path": original, "layers": layers},
        "events": [],
    }


def full_root_overlay(original_views, root_state):
    """An analysis-only lift, never evidence of original live adoption."""
    masks = [encode(row) for row in original_views]
    for i in range(len(masks)):
        for child, owners in zip(CHILDREN, root_state):
            if i in owners:
                masks[i] |= 1 << child
            else:
                masks[i] &= ~(1 << child)
    if not legal_views(PARENTS, masks):
        raise ValueError("root overlay broke ancestor closure")
    return [decode(mask) for mask in masks]


def universe_keys():
    return [
        {"arm": arm, "permutation": list(permutation)}
        for permutation in permutations(range(3))
        for arm in ARMS
    ]


def strict_equal(actual, expected, where="$"):
    """Reject integer/boolean substitution and unrecognized or missing fields."""
    if type(actual) is not type(expected):
        raise ValueError(f"{where}: type {type(actual).__name__} != {type(expected).__name__}")
    if isinstance(expected, dict):
        if set(actual) != set(expected):
            raise ValueError(f"{where}: dictionary keys differ")
        for key in expected:
            strict_equal(actual[key], expected[key], f"{where}.{key}")
    elif isinstance(expected, list):
        if len(actual) != len(expected):
            raise ValueError(f"{where}: list lengths differ")
        for i, (got, wanted) in enumerate(zip(actual, expected)):
            strict_equal(got, wanted, f"{where}[{i}]")
    elif actual != expected:
        raise ValueError(f"{where}: value differs")

