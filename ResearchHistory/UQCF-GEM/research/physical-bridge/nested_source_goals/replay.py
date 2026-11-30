"""Test the physical target computed inside an unchanged v16.53 recursive call."""
from collections import Counter
from functools import lru_cache
from itertools import permutations, product
from math import factorial
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
STOCK = HERE.parents[2] / "demos" / "v16.53-four-child-boundary"
sys.path.insert(0, str(STOCK))
import producer
import verifier


def preparation(bottom, sources, orders, palette):
    """Allocate a preorder tree and encode physical holdings as the worker's columns."""
    q = len(bottom)
    depth = len(sources)
    sites = {}
    rows = []
    def vertex(name, labels):
        sites[name] = len(rows)
        rows.append(frozenset(labels))
    def build(level):
        if level == depth:
            vertex("receiver", range(q))
            tips = orders[-1]
            for i in tips:
                vertex(("tip",i), [bottom[i]])
            return tuple(() for i in tips)
        width = q + depth-level
        vertex(("parent",level), range(width))
        children = []
        for role in orders[level]:
            if role == 0:
                children.append(build(level+1))
            else:
                value = sources[level] if role == 1 else [width-1]
                vertex(("source" if role == 1 else "spectator",level), value)
                children.append(())
        return tuple(children)
    tree = build(0)
    columns = [sum(1<<i for i,row in enumerate(rows) if color in row) for color in palette]
    return tree, columns, sites


@lru_cache(None)
def canonical(tree, profile, k):
    return verifier.model(tree,list(profile),k)[2]


def decode(columns, labels, site_ids):
    return tuple(tuple(sorted(color for col,color in zip(columns,labels) if col & (1<<site)))
                 for site in site_ids)


def run(bottom, sources, orders, palette, prepared=None):
    tree,start,sites = prepared if prepared is not None else preparation(bottom,sources,orders,palette)
    q = len(bottom)
    profile = verifier.profile_check(tree,len(palette),start)
    assert profile == [2]*len(sources)+[q]
    code = producer.normalize.__code__
    active = []
    found = []
    anchors = []
    def observe(frame, event, value):
        if frame.f_code is not code:
            return
        if event == "call":
            if not active:
                labels = tuple(palette)
            else:
                parent = frame.f_back.f_locals
                labels = tuple(active[-1][j] for j in parent["labels"])
            active.append(labels)
        elif event == "return":
            labels = active.pop()
            raw = frame.f_locals
            if raw["t"] == ((),)*q and raw["q"] == [q]:
                tips = orders[-1]
                ids = [1+tips.index(i) for i in range(q)]
                found.append((labels,tuple(decode(fr,labels,ids) for fr in value)))
        return
    previous = sys.getprofile()
    sys.setprofile(observe)
    try:
        path = producer.normalize(start,tree,len(palette),profile,trace=anchors)
    finally:
        sys.setprofile(previous)
    end = canonical(tree,tuple(profile),len(palette))
    peak = verifier.path_check(tree,len(palette),profile,path,start,end)
    (goals,local), = found
    # All earlier sibling calls are singleton leaves. Compare with the global primitive path.
    ids = [sites["tip",i] for i in range(q)]
    if prepared is None:
        assert tuple(decode(p,palette,ids) for p in path[:len(local)]) == local
    else:
        # A tagged sibling visited earlier can be trimmed outside the receiver.
        word = []
        for state in path:
            snap = decode(state,palette,ids)
            if not word or word[-1] != snap:
                word.append(snap)
        assert tuple(word[:len(local)]) == local
    visits = orders[-1]
    assert local[-1] == tuple((goals[visits.index(i)],) for i in range(q))
    return goals,local,tuple(path[-1]),peak


def first_and_tail(local, bottom, order, sought):
    i = order[0]
    j = bottom.index(sought)
    n = 0 if i == j else 4
    start = tuple((v,) for v in bottom)
    assert local[0] == start
    if n:
        a = bottom[i]
        current = list(start)
        for frame,(site,row) in enumerate(((i,sorted((a,sought))),(i,[sought]),
                                         (j,sorted((a,sought))),(j,[a])),1):
            current[site] = tuple(row)
            assert local[frame] == tuple(current)
    return local[:n+1],local[n:]


def paired_panel():
    row_orders = tuple(permutations(range(3)))
    ident = tuple(range(3))
    p0 = tuple(range(5))
    panel = {(o,m,l,p0) for o,m,l in product(row_orders,repeat=3)}
    panel.update((ident,ident,l,p) for l,p in product(row_orders,permutations(range(5))))
    bottom = (2,0,1)
    counts = Counter()
    example = None
    for o,m,l,p in sorted(panel):
        orders = (o,m,l)
        a,b = [run(bottom,((s,),(0,)),orders,p) for s in (1,2)]
        assert (a[0],b[0]) == ((0,1,2),(0,2,1))
        assert a[2] == b[2]
        h1,t1 = first_and_tail(a[1],bottom,l,0)
        h2,t2 = first_and_tail(b[1],bottom,l,0)
        assert h1 == h2
        assert sorted([len(t1),len(t2)]) == [1,5]
        active = t1 if len(t1)==5 else t2
        actor,receiver = l[1],l[2]
        before = [r[0] for r in active[0]]
        tail_first = first_and_tail(active,before,(actor,receiver,l[0]),before[receiver])[0]
        assert tail_first == active
        counts["paired_presentations"] += 1
        counts["common_nonempty_first_transfer"] += len(h1)>1
        counts["source_b_continues"] += len(t1)>1
        counts["source_c_continues"] += len(t2)>1
        counts["peak_full_path_profile_defect"] = max(counts["peak_full_path_profile_defect"],a[3],b[3])
        if len(h1)>1 and l[1] == bottom.index(0):
            assert active[0][l[1]] == (bottom[l[0]],)
            assert active[-1][l[2]] == (bottom[l[0]],)
            assert all(fr[l[2]] == (bottom[l[2]],) for fr in h1)
            counts["first_receiver_forwards_to_untouched_third"] += 1
        if o==m==l==ident and p==p0:
            example = {"common_prefix":h1,"b_continuation":t1,"c_continuation":t2,
                       "terminal_after_full_outer_call":decode(a[2],p,[3,4,5])}
    return dict(counts),example


def law(bottom,anchors):
    q = len(bottom)
    ident3 = tuple(range(3))
    n = q+len(anchors)
    source_sets = tuple((a,) for a in anchors)
    words = set()
    for ep in permutations(range(q)):
        # Interleave the fresh spectator labels between the active colors.
        p = list(ep)
        for i in range(q,n):
            p.insert((i-q+1) % (len(p)+1),i)
        order = (ident3,)*len(anchors)+(tuple(range(q)),)
        word = run(bottom,source_sets,order,tuple(p))[0]
        newest = list(dict.fromkeys(reversed(anchors)))
        expected = tuple(newest+[v for v in ep if v not in newest])
        assert word == expected
        words.add(word)
    assert len(words) == factorial(q-len(set(anchors)))
    return {"anchors":anchors,"ambient_active_orders":factorial(q),"words":sorted(words)}


def controls():
    bottom = (2,0,1)
    orders = ((0,1,2),)*3
    unselected = set()
    tied = set()
    for ep in permutations(range(3)):
        p = ep+(3,4)
        unselected.add(run(bottom,((4,),(0,)),orders,p)[0])
        common = ((1,2),(0,))
        tree,start,sites = preparation(bottom,common,orders,p)
        check = verifier.profile_check(tree,5,start)
        for survivor in (1,2):
            newtree,end,_ = preparation(bottom,((survivor,),(0,)),orders,p)
            assert newtree == tree and verifier.profile_check(tree,5,end) == check
            assert sum((x^y).bit_count() for x,y in zip(start,end)) == 1
        tied.add(run(bottom,common,orders,p)[0])
    assert tied == unselected == {(0,1,2),(0,2,1)}
    return {"outer_overlap_moved_off_receiving_chain":sorted(unselected),
            "unresolved_outer_doubleton":sorted(tied),"one_loss_controls":"both legal at fixed measured profile"}


if __name__ == "__main__":
    counts,example = paired_panel()
    print(json.dumps({"scope":"constructed inputs to pinned v16.53", "panel":counts,"example":example,
          "controls":controls(),"target_law":[law((2,0,1),s) for s in ((0,),(0,0),(1,0),(0,1,0))]+
          [law((3,0,1,2),(2,1,0))]},indent=2,sort_keys=True))
