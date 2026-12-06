"""Exact full-table returns in unmodified recursive stock calls."""
import json
from v1653_stock_arrival_pair import binary, leaf, producer, verifier, edit_stream
from v1653_live_frame import origin_states


def fixture(depth):
    tree = binary
    for _ in range(depth):
        tree = (tree, leaf, leaf, leaf)
    profile = [1] * depth + [2]
    width, initial, target = verifier.model(tree, profile, 2)
    assert width == 2 and initial == target
    children, _, _ = verifier.topology(tree)
    sides = [children[site][1:] for site in reversed(range(depth))]
    return tree, profile, initial, sides


def predicted_edit(frame, initial, sides, completed):
    """Analytical decoder. Called only on snapshots after the stock run has ended."""
    ordinal = completed + 1
    if ordinal == 1 << len(sides):
        assert frame == initial
        return None
    level = (ordinal & -ordinal).bit_length() - 1
    a, b, c = sides[level]
    added = frame[1] ^ initial[1]
    stage = {0:(a,True), 1<<a:(b,True), (1<<a)|(1<<b):(c,True),
             (1<<a)|(1<<b)|(1<<c):(a,False), (1<<b)|(1<<c):(b,False),
             1<<c:(c,False)}
    site, gain = stage[added]
    return site, 1, gain


def audit(depth):
    tree, profile, initial, sides = fixture(depth)
    path = producer.normalize(initial, tree, 2, profile)
    assert verifier.path_check(tree, 2, profile, path, initial, initial) == 0
    assert verifier.path_check(tree, 2, profile, [initial], initial, initial) == 0
    edits = edit_stream(path)
    custody = origin_states(tree, path)
    visits = [i for i, frame in enumerate(path) if frame == initial]
    assert len(edits) == 6 * (2**depth - 1)
    assert visits == list(range(0, len(path), 6))
    assert all(custody[i] == custody[0] for i in visits)
    assert all(site in set().union(*sides) and role == 1 for site, role, gain in edits)
    assert all(custody[i][role][site] == 0 for i,(site,role,gain) in enumerate(edits) if not gain)
    # Include stopping explicitly. The stock worker receives no extra memory.
    outcomes = {edits[i] for i in visits[:-1]} | {None}
    assert outcomes == {(row[0], 1, True) for row in sides} | {None}
    completed = 0
    for i, frame in enumerate(path):
        if i and frame == initial:
            completed += 1
        assert predicted_edit(frame, initial, sides, completed) == (edits[i] if i < len(edits) else None)
    common = 0
    if depth >= 3:
        common = 6 * (2**(depth-2) - 1)
        first, second = common, 6 * (2**(depth-1) - 1)
        assert path[:first+1] == path[second-common:second+1]
        assert custody[:first+1] == custody[second-common:second+1]
        assert edits[first] != edits[second]
    return dict(depth=depth, sites=4*depth+3, primitive_edits=len(edits),
                identical_full_visits=len(visits), distinct_next_edits=len(outcomes)-1,
                minimum_extra_bits_for_complete_trace=depth,
                matched_preceding_edits_at_two_nonterminal_visits=common if depth>=3 else None)


if __name__ == "__main__":
    print(json.dumps([audit(d) for d in range(1,11)], indent=2))
