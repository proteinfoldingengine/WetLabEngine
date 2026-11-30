"""Independent reconstruction, direct single-bit checks, and falsification controls."""
import argparse
import hashlib
import itertools
import json
import math
from collections import Counter
from pathlib import Path
from skeleton import count as skeleton_count

HERE=Path(__file__).resolve().parent


def raw(depth,cover=False):
    individuals={f"L{i}.{j}":f"p{i}.{j}" for i in range(depth+1)
                 for j in range(3+int(i==depth))}
    rows={k:{v} for k,v in individuals.items()}
    for i in range(depth+1):
        rows["C"+str(i)]={"x"}|{x for v,x in individuals.items() if int(v[1:].split(".")[0])>=i}
    if cover:
        rows.pop("L0.0")
        rows["C0"].remove("p0.0")
        rows["C0"].update(("a","b","c"))
        rows["D"]=set("abcx")
        rows.update({"W."+x:{x} for x in "abcx"})
    return rows


def signature(t):
    return tuple(sorted(t.items()))


def blocks(rows,cap):
    # Exact cover: assign a disjoint child block to each possible internal site.
    labels=set().union(*rows.values())
    root,=[v for v in rows if rows[v]==labels]
    nonroot=set(rows)-{root}
    elig={v:sorted(w for w in nonroot if w!=v and rows[w]<=rows[v]) for v in rows}
    candidates=sorted((v for v in nonroot if len(elig[v])>=2),key=lambda v:(len(elig[v]),v))
    trees=set()
    def build(i,remaining,pairs):
        if len(remaining)>cap*(1+len(candidates)-i):
            return
        if i==len(candidates):
            if 2<=len(remaining)<=cap:
                t=dict(pairs+[(w,root) for w in remaining])
                for w in t:
                    trail=set()
                    while w in t:
                        if w in trail:
                            return
                        trail.add(w);w=t[w]
                trees.add(signature(t))
            return
        v=candidates[i]
        options=sorted(remaining.intersection(elig[v]))
        for size in (0,*range(2,min(cap,len(options))+1)):
            for group in itertools.combinations(options,size):
                build(i+1,remaining-set(group),pairs+[(w,v) for w in group])
    build(0,nonroot,[])
    return trees


def changed(rows,e):
    v,x,g=e
    assert (x in rows[v])!=g
    return dict(rows,**{v:rows[v]^{x}})


def direct_events(rows,t):
    universe=set().union(*rows.values())
    out=set()
    for v in t:
        for x in universe:
            e=(v,x,x not in rows[v])
            after=changed(rows,e)
            if after[v] and all(after[w]<=after[p] for w,p in t.items()):
                out.add(e)
    return out


def rank(children):
    complete=(1<<len(children))-1
    best={0:0}
    for label in set().union(*children):
        covers=sum(1<<i for i,r in enumerate(children) if label in r)
        for mask,size in tuple(best.items()):
            dest=mask|covers
            best[dest]=min(best.get(dest,len(children)+1),size+1)
    return best[complete]


def check_trace(start,trace,cap):
    rows=start.copy()
    all_trees=None
    for i,frame in enumerate(trace):
        t=frame["tree"]
        if len(rows)<=17:
            assert blocks(rows,cap)=={signature(t)}
        # Complete uniqueness certificate: every possible internal site must fill
        # cap slots. Repeatedly fill forced parents or force all remaining children.
        roots=[s for s in rows if all(r<=rows[s] for r in rows.values())]
        root,=roots
        internal={s for s in rows if sum(w!=s and r<=rows[s] for w,r in rows.items())>=2}
        assert len(rows)-1==cap*len(internal)
        todo={v for v in rows if v!=root}
        proven={}
        while todo:
            options={v:{u for u in internal if u!=v and rows[v]<=rows[u] and list(proven.values()).count(u)<cap} for v in todo}
            todo_before=len(todo)
            for v,opts in options.items():
                assert opts
                if len(opts)==1:
                    proven[v]=next(iter(opts));todo.remove(v)
            if len(todo)==todo_before:
                for u in sorted(internal):
                    left=cap-list(proven.values()).count(u)
                    eligible=[v for v in todo if u in options[v]]
                    assert left<=len(eligible)
                    if left and len(eligible)==left:
                        for v in eligible:
                            proven[v]=u;todo.remove(v)
                        break
            assert len(todo)<todo_before
        assert t==proven and (all_trees is None or t==all_trees)
        all_trees=t
        ev=direct_events(rows,t)
        losses=sorted(e for e in ev if not e[2])
        assert list(map(list,losses))==frame["losses"]
        if not losses:
            assert i==len(trace)-1 and "receipt" not in frame
            return
        e,=losses
        after=changed(rows,e)
        def profile(state):
            return {p:rank([state[v] for v,u in t.items() if u==p]) for p in set(t.values())}
        a,b=profile(rows),profile(after)
        p=t[e[0]]
        expected=dict(site=e[0],label=e[1],parent=p,local=[a[p],b[p]],global_cover=[max(a.values()),max(b.values())],
                      trigger=b[p]>a[p],delta=max(b.values())-max(a.values()))
        assert frame["receipt"]==expected
        rows=after
    raise AssertionError("incomplete loss sequence")


def check_records(rows,records,renamed=True):
    table={tuple(r["first"]):r for r in records}
    t0,=blocks(rows,4);initial=direct_events(rows,dict(t0))
    assert table.keys()==initial and len(table)==len(records)
    for e,row in table.items():
        after=changed(rows,e)
        trees=blocks(after,4)
        recorded={signature(t) for t in row["trees"]}
        assert recorded==trees and len(recorded)==len(row["trees"])
        obs=[direct_events(after,dict(t)) for t in trees]
        for mode,menu in [("exists",set.union(*obs)),("every",set.intersection(*obs)),
                          ("carried",direct_events(after,dict(t0)))]:
            assert row[mode]==list(map(list,sorted(x for x in menu-initial if x[0]!=e[0])))
    if renamed:
        # Re-execute the published decoder under unrelated site and label names.
        from study import event_lists
        vs=sorted(rows)
        xs=sorted(set().union(*rows.values()))
        sm={v:f"renamed-site-{len(vs)-i:02d}" for i,v in enumerate(vs)}
        lm={v:f"renamed-label-{len(xs)-i:02d}" for i,v in enumerate(xs)}
        other={sm[v]:frozenset(lm[x] for x in rows[v]) for v in reversed(vs)}
        def rel(e):
            return sm[e[0]],lm[e[1]],e[2]
        transformed={tuple(row["first"]):row for row in event_lists(other)}
        assert set(transformed)=={rel(e) for e in initial}
        for e,r in table.items():
            new=transformed[rel(e)]
            expected={tuple(sorted((sm[v],sm[p]) for v,p in t.items())) for t in r["trees"]}
            assert {signature(t) for t in new["trees"]}==expected
            for key in ("exists","every","carried"):
                assert set(map(tuple,new[key]))=={rel(x) for x in r[key]}


def star_menus(rows):
    labels=set().union(*rows.values())
    root,=[v for v,row in rows.items() if row==labels]
    star={v:root for v in rows if v!=root}
    possible=direct_events(rows,star)
    universal=possible.copy()
    # Every possible parent edge is realized by a singleton reattachment.
    # Retain precisely the edits which survive each such counterexample.
    for v in star:
        for p in star:
            if p!=v and rows[v]<=rows[p]:
                t=dict(star);t[v]=p
                if len(rows)<=17:
                    universal.intersection_update(direct_events(rows,t))
                    continue
                # Relative to the star, a gain at v can be blocked at its new
                # parent; a loss at p can be blocked by its new child v.
                universal.difference_update((v,x,True) for x in labels-rows[p])
                universal.difference_update((p,x,False) for x in rows[v])
                assert rows[v]<=rows[t[v]] and t[p]==root
    return possible,universal


def check_unbounded(data):
    assert data["initial_tree_count"]=={"second_already_legal":648,"second_new":648}
    original=raw(2)
    # Strict rows at the start give independent supersets as parent choices.
    options={v:{p for p in original if rows<original[p]} for v,rows in original.items() if v!="C0"}
    assert math.prod(map(len,options.values()))==1296 and options["C2"]=={"C0","C1"}
    assert [r["depth"] for r in data["runs"]]==list(range(2,9))
    for run in data["runs"]:
        d=run["depth"];s=raw(d)
        assert len(run["trace"])==d+1
        for i,frame in enumerate(run["trace"]):
            a,b=star_menus(s)
            assert [len(a),len(b)]==[frame["possible_count"],frame["universal_count"]]
            loss=sorted(e for e in b if not e[2])
            expect=[] if i==d else [(f"C{d-i}","x",False)]
            assert loss==expect and list(map(list,loss))==frame["universal_losses"]
            if d==2:
                for mode,(key,menu) in enumerate((("possible_responses",a),("universal_responses",b))):
                    by={tuple(e):new for e,new in frame[key]}
                    assert by.keys()==menu and len(by)==len(frame[key])
                    for e,q in by.items():
                        other=star_menus(changed(s,e))[mode]
                        assert q==list(map(list,sorted(y for y in other-menu if y[0]!=e[0])))
            if loss:
                s=changed(s,loss[0])


def check_original(d):
    p=HERE.parent/"intrinsic_pruning_frontier/results/fork.json"
    assert hashlib.sha256(p.read_bytes()).hexdigest()=="8136d5a7bc0ccfa463f0eb87b0d8f4b50823b321ab32549986753479eba7eb51"
    obj=json.loads(p.read_bytes())
    rows={s:{x for j,x in enumerate(obj["palette"]) if row & 2**j} for s,row in zip(obj["names"],obj["start"])}
    assert skeleton_count({s:frozenset(row) for s,row in rows.items()})==d["counts"]
    for arm,expect in [("forward",[True,False]),("reverse",[False,True]),("neither",[False,False])]:
        w=d["witnesses"][arm];t=w["tree"]
        assert set(t)==set(rows)-{"G"} and all(rows[v]<=rows[p] for v,p in t.items())
        assert all(n in (2,3,4) for n in Counter(t.values()).values())
        for node in t:
            trail=set()
            while node in t:
                assert node not in trail
                trail.add(node);node=t[node]
            assert node=="G"
        before=direct_events(rows,t)
        truth=[]
        for v,p in [("U","H"),("H","U")]:
            e=(v,6,False); q=(p,6,False)
            truth.append(e in before and q not in before and q in direct_events(changed(rows,e),t))
        assert truth==expect==w["orientations"]


def reject(f):
    try:
        f()
    except AssertionError:
        return
    raise ValueError("corruption accepted")


def main(folder):
    for file,sha in {
        "PLAN.md":"fe3bb297cc37621227f0d03398aa1786cb0f87e96316a7b5c8ffdf73c102a5bf",
        "UNBOUNDED_PLAN.md":"5aa22c4ef2c6e5c7592ad932f834f1cb6d6d50a33c586c91689d47899373fa04",
        "COVER_PLAN.md":"6b038725be52283dc2aad398aa784d1ca5ded300bb279499a8f320d1d6caa007",
        "../one_loss_remote_receiver_geometry/atomic/engine.py":"6502835186740c437b636cb08a63a446614b196df5dc1ca50a0c7ba07e4f6260",
        "../one_loss_remote_receiver_geometry/atomic/verify.py":"8aa98fa05f473a10b81439e06aba4c20f5e97138262ae472dd191591d06fd670",
    }.items():
        assert hashlib.sha256((HERE/file).read_bytes()).hexdigest()==sha
    get=lambda n:json.loads((folder/(n+".json")).read_text())
    original=get("original");check_original(original)
    bad=dict(original,counts={**original["counts"],"U_enables_H":original["counts"]["U_enables_H"]+1})
    reject(lambda:check_original(bad))
    depth=get("depth")
    assert [r["depth"] for r in depth]==list(range(2,9))
    for run in depth:
        n=run["depth"]; trace=run["trace"]
        assert len(trace)==n+1 and [t["losses"] for t in trace]==[[[f"C{i}","x",False]] for i in range(n,0,-1)]+[[]]
        check_trace(raw(n),trace,4)
    rows=raw(2); records=get("moves")
    check_records(rows,records)
    control=get("cap_five")
    trees=blocks(rows,5)
    assert len(control)==len(trees) and {signature(r["tree"]) for r in control}==trees
    for r in control:
        assert r["losses"]==list(map(list,sorted(e for e in direct_events(rows,r["tree"]) if not e[2])))
    omit=[dict(records[0],trees=records[0]["trees"][1:]),*records[1:]]
    reject(lambda:check_records(rows,omit,False))
    wrong=[dict(records[0],exists=[["wrong","x",True]]),*records[1:]]
    reject(lambda:check_records(rows,wrong,False))
    check_unbounded(get("unbounded"))
    c=get("cover");r=raw(2,True)
    assert c["rows"]=={v:sorted(row) for v,row in r.items()}
    check_trace(r,c["trace"],4)
    check_records(r,c["records"])
    pos,univ=star_menus(r)
    assert c["no_degree"]["possible"]==list(map(list,sorted(pos)))
    assert c["no_degree"]["universal"]==list(map(list,sorted(univ)))
    t=c["no_degree"]["blocker"]
    assert set(t)==set(r)-{"C0"} and all(r[v]<=r[p] for v,p in t.items())
    assert all(p=="C0" or (p in t and t[p]=="C0") for p in t.values())
    assert ("C2","x",False) not in direct_events(r,t)
    print("Two independent 24-site counts agree. Complete small tree sets, signed responses, replayed receipts, degree-free controls and renamings verified.")
    print("Rejected altered orientation count, missing completion and substituted response.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    p=argparse.ArgumentParser()
    p.add_argument("folder",type=Path)
    main(p.parse_args().folder)
