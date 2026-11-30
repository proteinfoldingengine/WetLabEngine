"""Trace tight swaps inside the unmodified registered worker."""
from collections import Counter
from itertools import product
from math import comb
from pathlib import Path
import json
import sys

BASE = Path(__file__).resolve().parent.parent / "closed_parent_receiver_record"
sys.path.insert(0, str(BASE))
from replay import mechanisms, universe, verifier
from model import Path as StockPath


def run(h, q, shift, reversal):
    count = 2 * comb(h + q - 2, h)
    case = universe.guard_case(h, q, count, shift, reversal, "M9")
    spans = []

    def observe(frame, event, arg):
        if frame.f_code is StockPath.swap_roots.__code__ and event in ("call", "return"):
            context = frame.f_locals
            assert frame.f_back.f_code is StockPath.reorder.__code__
            index = len(context["self"].vertices) - 1
            if event == "call":
                spans.append([index, None, context["i"], context["j"]])
            else:
                spans[-1][1] = index

    previous = sys.getprofile()
    sys.setprofile(observe)
    try:
        result = mechanisms.produce(case)
    finally:
        sys.setprofile(previous)
    assert not verifier.verify_record(case, result)
    return result, spans


def child_values(frame, ids):
    assert all(len(frame[i]) == 1 for i in ids)
    values = [frame[i][0] for i in ids]
    assert len(set(values)) == len(values)
    return values


def inspect(result, spans, h):
    path, nested, nodes = result["path"], result["nested_path"], result["nodes"]
    bounds = result["facts"]["parent_boundaries"]
    facts = result["facts"]["parent_record"]["facts"]
    assert facts["preliminary_path"] == path and not facts["layers"]
    leaves = [v for p in nodes[0] for v in nodes[p]]
    max_double = max(sum(len(f[v]) > 1 for v in leaves) for f in nested)
    assert max_double <= 1 and all(len(f[v]) in (1,2) for f in nested for v in leaves)
    examples = []
    for lo, hi, i, j in spans:
        a,b = (set(path[lo][z]) for z in (i,j))
        if len(a) != h or len(b) != h:
            continue
        xs,ys = sorted(a-b),sorted(b-a)
        assert xs and len(xs) == len(ys)
        assert set(path[hi][i]) == b and set(path[hi][j]) == a
        lower, upper = bounds[lo],bounds[hi]
        start = nested[lower]
        pair_ids = [nodes[nodes[0][z]] for z in (i,j)]
        left,right = (child_values(start, group) for group in pair_ids)
        matching = [(x,y,pair_ids[0][left.index(x)],pair_ids[1][right.index(y)]) for x,y in zip(xs,ys)]
        expected = []
        for v,w in [(i,j),(j,i)]:
            incoming = sorted(set(path[lo][w])-set(path[lo][v]))
            expected.extend((nodes[0][v], label, True) for label in incoming)
        for side in (0,1):
            parent = nodes[0][(i,j)[side]]
            for x,y,left_leaf,right_leaf in matching:
                old,new,leaf = (x,y,left_leaf) if side == 0 else (y,x,right_leaf)
                expected += [(leaf,new,True),(leaf,old,False),(parent,old,False)]
        observed = []
        for before,after in zip(nested[lower:upper],nested[lower+1:upper+1]):
            (v,z), = [(v,z) for v,(r,s) in enumerate(zip(before,after)) for z in set(r)^set(s)]
            observed.append((v,z,z in after[v]))
        assert observed == expected
        after = nested[upper]
        touched = [(l,y) for x,y,l,r in matching] + [(r,x) for x,y,l,r in matching]
        assert all(after[v] == [z] for v,z in touched)
        persistent = [v for v,z in touched if all(f[v] == [z] for f in nested[upper:])]
        both_persist = [[l,r] for x,y,l,r in matching if l in persistent and r in persistent]
        examples.append(dict(parent_rows=[i,j], parents=[nodes[0][i],nodes[0][j]],
                             parent_span=[lo,hi], nested_span=[lower,upper], start_rows=[sorted(a),sorted(b)],
                             matching=matching, persistent_leaves=persistent,
                             pairs_persisting=both_persist, total_steps=len(nested)-1))
    return examples,max_double


def main():
    counters, registered = Counter(), Counter()
    cases = []
    single = None
    for h,q in product((2,3),(3,4)):
        for shift,rev in product(range(2*comb(h+q-2,h)),(0,1)):
            result, spans = run(h,q,shift,rev)
            hits, peak = inspect(result,spans,h)
            local = Counter(cases=1, all_swap_calls=len(spans), tight_swaps=len(hits),
                            cases_with_tight_swaps=int(bool(hits)), reciprocating_leaf_pairs=0,
                            pairs_persisting_without_change=0)
            for hit in hits:
                m = len(hit["matching"])
                local["swaps_m"+str(m)] += 1
                local["reciprocating_leaf_pairs"] += m
                local["pairs_persisting_without_change"] += len(hit["pairs_persisting"])
                if m == 1 and single is None:
                    single = dict(case=[h,q,shift,rev], **hit)
            counters.update(local)
            if (shift,rev) == (1,1):
                registered.update(local)
                cases.append(dict(case=[h,q,shift,rev],hits=hits,max_nonsingleton_leaves=peak))
    return dict(panel=counters,registered=registered,registered_examples=cases,one_label_example=single)


if __name__ == "__main__":
    print(json.dumps(main(), indent=2, sort_keys=True))
