"""Local minimum covers predict which packets preserve a frozen rank profile."""
from collections import Counter
from itertools import combinations, permutations
import json

from cut_precedence import PRIOR_SIX, case, clone_verifier, completions, holdings, masks
from cut_precedence import normalize, preparations, produce, serializations, try_stale_profile, verifier


def cover_pairs(rows):
    labels = sorted(set.union(*(set(r) for r in rows)))
    for k in range(1,len(labels)+1):
        covers = [c for c in combinations(labels,k) if all(row.intersection(c) for row in rows)]
        if covers:
            return {pair for c in covers for pair in combinations(c,2)}
    raise ValueError('empty child holdings')


def run_packet(rows, names, palette, target, source):
    rank = {x:i for i,x in enumerate(palette)}
    request = case('M1','packet',len(palette),[1]*len(rows),2,
                   [sorted(rank[x] for x in rows[n]) for n in names],[rank[target],rank[source]])
    record = produce(request)
    assert record['status']=='PASS' and not clone_verifier.verify_record(request,record)
    after = {n:frozenset(palette[i] for i in row) for n,row in zip(names,record['path'][-1])}
    assert after == {n:r|{target} if source in r else r for n,r in rows.items()}
    return after,len(record['path'])-1


def six_site():
    tree, = completions(PRIOR_SIX,4)
    prepared = preparations(PRIOR_SIX,tree)
    forbidden = {}
    for site,rows in prepared.items():
        local = [cover_pairs([rows[c] for c,p in tree if p==parent]) for parent in ('R','X')]
        forbidden[site] = set.union(*local)
    assert forbidden == {'Y':{(0,1)},'Z':{(0,2)}}
    classifications = {}
    detail = {}
    matched = 0
    for shape,names in serializations(tree):
        for palette in permutations(sorted(PRIOR_SIX['R'])):
            # The two nontrivial crossing examples are fully replayed on every
            # presentation; the other pairs are exhaustively replayed at reference.
            pairs = permutations(palette,2) if matched==0 else [(1,0),(2,0)]
            direct = {}
            for site,rows in prepared.items():
                target = verifier.profile_check(shape,len(palette),masks(rows,names,palette))
                direct[site] = normalize(rows,shape,names,palette,target)[0]
            for u,v in pairs:
                may_go_first = []
                for site,rows in prepared.items():
                    target = verifier.profile_check(shape,len(palette),masks(rows,names,palette))
                    post,edits = run_packet(rows,names,palette,u,v)
                    assert all(post[c] <= post[p] for c,p in tree)
                    new = verifier.profile_check(shape,len(palette),masks(post,names,palette))
                    compatible = target == new
                    assert compatible == (tuple(sorted((u,v))) not in forbidden[site])
                    if compatible:
                        normalize(post,shape,names,palette,target)
                    else:
                        try_stale_profile(post,shape,names,palette,target)
                    # The opposite order uses the same packet parameters and
                    # always passes in this fixture.
                    run_packet(direct[site],names,palette,u,v)
                    may_go_first.append(compatible)
                    if (u,v) in ((1,0),(2,0)):
                        assert edits>0
                        if matched==0:
                            detail[f'{u} from {v}, cut {site}'] = dict(edits=edits,profile_after=new)
                if matched==0:
                    classifications[(u,v)] = tuple(may_go_first)
                else:
                    assert classifications[(u,v)] == tuple(may_go_first)
            matched += 1
    assert matched==1440 and len(classifications)==20
    return dict(forbidden_unordered={s:sorted(v) for s,v in forbidden.items()},
                counts_both_Y_only_Z_only_neither=[sum(v==key for v in classifications.values())
                                                   for key in [(True,True),(True,False),(False,True),(False,False)]],
                examples=detail,paired_presentations_for_two_examples=matched)


def all_four_label_families():
    """Independent finite check using bit sets of child rows and of candidate covers."""
    # Every nonempty subset of four labels is a possible child row. A bit in
    # a family represents one such row; repeated rows do not affect a cover.
    rows = range(1,16)
    family_count = 1 << 15
    hits = [sum(1<<(r-1) for r in rows if r & cover) for cover in range(16)]
    ranks = [0]*family_count
    minimum = [()] * family_count
    for family in range(1,family_count):
        covers = [c for c in rows if family & ~hits[c] == 0]
        ranks[family] = min(c.bit_count() for c in covers)
        minimum[family] = tuple(c for c in covers if c.bit_count()==ranks[family])
    totals = Counter()
    for u,v in permutations(range(4),2):
        pair = (1<<u)|(1<<v)
        single = [1 << (((r | (1<<u)) if r & (1<<v) else r) - 1) for r in rows]
        transformed = [0]*family_count
        for family in range(1,family_count):
            bit = family & -family
            transformed[family] = transformed[family^bit] | single[bit.bit_length()-1]
            loss = ranks[family] - ranks[transformed[family]]
            assert loss == int(any(c & pair == pair for c in minimum[family]))
            totals[loss] += 1
    assert sum(totals.values()) == 393204
    return dict(families=family_count-1,rank_kept=totals[0],rank_dropped_one=totals[1])


if __name__=='__main__':
    print(json.dumps(dict(six_site=six_site(),four_label=all_four_label_families()),
                     sort_keys=True,indent=2))
