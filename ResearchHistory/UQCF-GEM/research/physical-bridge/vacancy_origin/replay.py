"""Factual and matched full invocations of the frozen historical worker."""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, permutations, product
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
DEMOS = HERE.parents[2] / "demos"
if not DEMOS.is_dir():
    DEMOS = HERE.parent / "demos"
sys.path.insert(0, str(DEMOS / "v16.52-recursive-ternary-composition"))
import producer as p
import verifier as v

OUTER, SOURCE, ANCHOR = (1,2,5), (3,4), (6,7,8)


def prepare(outer, source, anchor, pal, wide):
    k = len(pal)
    rows = ([set(range(k)), {3}, {0,1,2}, {0}, {1}, {4,5}, {4}, {4}, {5}] if wide else
            [set(range(k)), {2}, {0,1}, {0}, {0}, {3,4}, {3}, {3}, {4}])
    children = {0:outer, 2:source, 5:anchor}
    sites, ranks = [], []
    def visit(site):
        sites.append(site)
        if site in children:
            ranks.append({0:3, 2:2 if wide else 1, 5:2}[site])
        return tuple(visit(c) for c in children.get(site, ()))
    tree = visit(0)
    state = [sum(1 << i for i, site in enumerate(sites) if z in rows[site]) for z in pal]
    return tree, sites, ranks, state


def encode(path, sites, pal):
    codes = []
    for a, b in zip(path, path[1:]):
        [(z, bit)] = [(z, u ^ w) for z, (u, w) in enumerate(zip(a,b)) if u != w]
        assert bit.bit_count() == 1
        codes.append(2 * (9 * pal[z] + sites[bit.bit_length()-1]) + bool(b[z] & bit))
    return bytes(codes)


def site(e):
    return (e // 2) % 9


def tested(args, wide=False):
    outer, source, anchor, pal = args
    k = len(pal)
    tree, sites, ranks, start = prepare(*args, wide)
    target = 2 if wide else 1
    role = pal.index(target)
    source_bit = 1 << sites.index(2)
    end = v.model(tree, ranks, k)[2]
    path = p.normalize(start, tree, k, ranks)
    v.path_check(tree, k, ranks, path, start, end)
    edits = encode(path, sites, pal)
    # Before outer transport the child's literal root trim is its first own root edit.
    trim = next(i for i, e in enumerate(edits) if site(e) == 2)
    assert edits[trim] % 2 == 0
    cut_label = edits[trim] // 18
    phase = ('pre' if outer.index(2) < outer.index(5) else 'post') if cut_label == target else 'absent'
    if phase != 'pre':
        return phase, edits, None

    vacant = start[:]
    vacant[role] &= ~source_bit
    clean = p.normalize(vacant, tree, k, ranks)
    v.path_check(tree, k, ranks, clean, vacant, end)
    assert path[trim + 1:] == clean  # Earlier leaf has no primitive edits.
    clean_edits = encode(clean, sites, pal)
    retained = bool(end[role] & source_bit)
    matched_guard = None
    if retained:
        readd = next(i for i, e in enumerate(edits) if i > trim and e == 2*(9*target+2)+1)
        guard = path[readd]
        donor = pal.index(3 if wide else 2)
        frames = []
        p.replace_role(guard[:], p.layout(tree), sites.index(2), donor, role, frames)
        assert frames and frames == path[readd+1:readd+1+len(frames)]
        assert frames == clean[readd-trim:readd-trim+len(frames)]
        occupied = guard[:]
        occupied[role] |= source_bit
        assert v.profile_check(tree,k,occupied) == ranks
        kept = occupied[:]
        blocked = []
        try:
            p.replace_role(occupied, p.layout(tree), sites.index(2), donor, role, blocked)
        except ValueError as exc:
            assert str(exc) == 'role destination occupied' and occupied == kept and not blocked
        else:
            raise AssertionError('occupied control was accepted')
        matched_guard = dict(factual=readd, initially_vacant=readd-trim-1, writes=len(frames))
    return phase, edits, (clean_edits, matched_guard)


def summarize(table):
    counts, examples = Counter(), {}
    for word, classes in table.items():
        members = sorted(classes)
        counts['+'.join(members)] += 1
        for a,b in combinations(members,2):
            examples.setdefault(a+'+'+b, dict(cases=[classes[a],classes[b]], edits=word.hex()))
    return dict(classes=dict(counts), distinct=len(table), examples=examples)


def main():
    domain = product(permutations(OUTER), permutations(SOURCE), permutations(ANCHOR), permutations(range(5)))
    tables = {key:defaultdict(dict) for key in ('tip3','joint','all_sites')}
    counts = Counter()
    digest = sha256()
    examples = {}
    for i, args in enumerate(domain):
        phase, edits, match = tested(args)
        counts[phase] += 1
        digest.update(bytes([len(edits)]) + edits)
        tip = bytes(e for e in edits if site(e)==3)
        joint = bytes(e for e in edits if site(e)!=2)
        for key, word in [('tip3',tip),('joint',joint),('all_sites',edits)]:
            tables[key][word].setdefault(phase, i)
        if match is not None:
            clean, guard = match
            digest.update(bytes([len(clean)]) + clean)
            assert edits[5:] == clean and len(tip) >= 2
            counts['coalesced'] += 1
            counts['matched_returns'] += guard is not None
            if guard is not None and not examples:
                examples = dict(case=i, factual=edits.hex(), vacant=clean.hex(), guard=guard)
    args = (OUTER,SOURCE,ANCHOR,tuple(range(6)))
    phase, edits, (clean, guard) = tested(args,wide=True)
    assert phase=='pre' and edits[1:]==clean
    assert bytes(e for e in edits if site(e)!=2)==bytes(e for e in clean if site(e)!=2)
    return dict(digest=digest.hexdigest(), counts=dict(counts), narrow_example=examples,
                wide_example=dict(factual=edits.hex(),vacant=clean.hex(),guard=guard),
                partitions={key:summarize(rows) for key,rows in tables.items()})


if __name__=='__main__':
    print(json.dumps(main(),sort_keys=True,separators=(',',':')))
