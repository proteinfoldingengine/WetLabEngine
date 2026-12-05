"""Run unchanged v16.52 over physical presentations. All observations use returned states."""
from collections import Counter
from itertools import permutations, product
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
DEMOS = HERE.parents[2] / "demos"
if not DEMOS.is_dir():
    DEMOS = HERE.parent / "demos"
sys.path.insert(0, str(DEMOS / "v16.52-recursive-ternary-composition"))
import producer
import verifier

OUTER = (1, 2, 5)
SOURCE = (3, 4)
ANCHOR = (6, 7, 8)
RANK = {0: 3, 2: 1, 5: 2}


def preparation(outer, source, anchor, palette, remote):
    rows = [set(palette), {remote}, {0, 1}, {0}, {0}, {3, 4}, {3}, {3}, {4}]
    children = {0: outer, 2: source, 5: anchor}
    sites, ranks = [], []

    def visit(site):
        sites.append(site)
        if site in RANK:
            ranks.append(RANK[site])
        return tuple(visit(child) for child in children.get(site, ()))

    tree = visit(0)
    start = [sum(1 << i for i, site in enumerate(sites) if j in rows[site]) for j in palette]
    return tree, sites, ranks, start


def delta(a, b):
    [(role, bit)] = [(role, x ^ y) for role, (x, y) in enumerate(zip(a, b)) if x != y]
    assert bit.bit_count() == 1
    return role, bit.bit_length() - 1, bool(b[role] & bit)


def joint_word(path, mask):
    out = []
    for frame in path:
        state = tuple(x & mask for x in frame)
        if not out or out[-1] != state:
            out.append(state)
    return out


def evaluate(outer, source, anchor, palette, remote, detail=False):
    tree, sites, ranks, start = preparation(outer, source, anchor, palette, remote)
    k = len(palette)
    path = producer.normalize(start, tree, k, ranks)
    end = verifier.model(tree, ranks, k)[2]
    peak = verifier.path_check(tree, k, ranks, path, start, end)
    # Only original path is executed above. First read in this family is at entry
    # to child 5, immediately after normalization/trimming of preceding siblings.
    before_anchor = outer[:outer.index(5)]
    # Prior siblings: leaf 1 is already compact. Binary source has exactly two
    # expansions, two trims at its tips, then one outer source trim.
    boundary = 5 if 2 in before_anchor else 0
    def row(frame, site):
        return sorted(palette[j] for j, mask in enumerate(frame) if mask & (1 << sites.index(site)))
    assert [row(path[boundary], v) for v in (6, 7, 8)] == [[3], [3], [4]]
    edits = [delta(a, b) for a, b in zip(path, path[1:])]
    edits = [(palette[j], sites[i], add) for j, i, add in edits]
    if boundary:
        assert all(v in (2, 3, 4) for _, v, _ in edits[:5])
        assert edits[4][1:] == (2, False)
    trimmed = (1, 2, False) in edits[:boundary]
    retained = 1 in row(end, 2)
    flags = int(trimmed) + 2 * int(retained)
    if flags != 3:
        return flags, None
    cut = edits.index((1, 2, False)) + 1
    ret = edits.index((1, 2, True), cut) + 1
    guard = path[ret - 1]
    local = [row(guard, v) for v in (2, 3, 4)]
    assert local == [[remote]] * 3
    target, donor = palette.index(1), palette.index(remote)
    vacant = sorted(palette[j] for j, mask in enumerate(guard) if mask == 1)
    helper = []
    producer.replace_role(guard[:], producer.layout(tree), sites.index(2), donor, target, helper)
    assert len(helper) == 6 and helper == path[ret:ret + 6]
    assert all(row(frame, v) == [1] for frame in path[ret+5:] for v in (2, 3, 4))

    # Remove both source-bit events but preserve the complete intervening history.
    source_bit = 1 << sites.index(2)
    assert all(frame[target] == 1 for frame in path[cut:ret])
    middle = [frame[:] for frame in path[cut+1:ret]]
    for frame in middle:
        frame[target] |= source_bit
    alternate = path[:cut] + middle + path[ret+1:]
    assert all(frame[target] & source_bit for frame in alternate)
    alternate_peak = verifier.path_check(tree, k, ranks, alternate, start, end)
    non_source = ((1 << len(sites)) - 1) ^ source_bit
    assert peak == alternate_peak and joint_word(path, non_source) == joint_word(alternate, non_source)
    codes = bytes(2 * (9 * j + v) + int(add) for j, v, add in edits).hex()
    record = dict(cut=cut, first_anchor_after=boundary, readd=ret, donor=remote, vacant=vacant,
                  peak=peak, edits=codes)
    if detail:
        record['guard_rows'] = [row(guard, v) for v in range(9)]
        record['tip3_word'] = [list(palette[j] for j, z in enumerate(s) if z)
                               for s in joint_word(path, 1 << sites.index(3))]
        record['alternatives'] = []
        for child in OUTER:
            for old in row(guard, child):
                frames = []
                producer.replace_role(guard[:], producer.layout(tree), sites.index(child),
                                      palette.index(old), target, frames)
                assert all(verifier.profile_check(tree, k, f) == ranks for f in [guard] + frames)
                assert all(sum((x ^ y).bit_count() for x, y in zip(a, b)) == 1
                           for a, b in zip([guard]+frames, frames))
                record['alternatives'].append([child, old, [v for v in range(9)
                                                      if v and 1 in row(frames[-1], v)]])
    return flags, record


def main():
    flags, positives = [], []
    for outer, source, anchor, pal in product(permutations(OUTER), permutations(SOURCE),
                                               permutations(ANCHOR), permutations(range(5))):
        flag, record = evaluate(outer, source, anchor, pal, 2)
        if record is not None:
            record['case'] = len(flags)
            positives.append(record)
        flags.append(flag)
    controls = [evaluate(OUTER, SOURCE, ANCHOR, tuple(range(k)), remote, True)[1]
                for k, remote in ((5, 2), (6, 2), (6, 5))]
    return dict(flags=bytes(flags).hex(), counts=dict(Counter(flags)), positives=positives, reference_and_pair=controls)


if __name__ == "__main__":
    print(json.dumps(main(), sort_keys=True, separators=(",", ":")))
