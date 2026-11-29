"""Independent endpoint formula, causal rule, full fork audit and mutation controls."""
import argparse
import gzip
import hashlib
import itertools
import json
import math
from collections import Counter
from copy import deepcopy
from functools import cache
from pathlib import Path
from graph_check import Incidence
from depth_check import verify_depth

HERE = Path(__file__).resolve().parent


def hash_row(digest,row):
    digest.update((json.dumps(row,separators=(",",":"))+"\n").encode())


def child_table(p):
    return [[v for v,parent in enumerate(p) if parent==i] for i in range(len(p))]


def cover_profile(s,p,k):
    result = []
    for children in child_table(p):
        if children:
            result.append(min(mask.bit_count() for mask in range(1,1<<k)
                              if all(mask&s[v] for v in children)))
    return result


def moves(s,p,k):
    children = child_table(p)
    events = set()
    for v in range(1,len(p)):
        for j in range(k):
            bit = 1<<j
            if not s[v]&bit:
                if s[p[v]]&bit:
                    events.add((v,j,True))
            elif s[v]!=bit and all(not s[c]&bit for c in children[v]):
                events.add((v,j,False))
    return events


def advance(s,e):
    v,j,gain = e
    assert bool(s[v] & (1<<j)) != gain
    result = list(s)
    result[v] ^= 1<<j
    return tuple(result)


def local_response(s,p,e):
    v,j,gain = e
    if gain:
        return [(w,j,True) for w,parent in enumerate(p) if parent==v]
    u = p[v]
    bit = 1<<j
    if u != 0 and s[u] != bit and not any(s[w]&bit for w,parent in enumerate(p) if parent==u and w!=v):
        return [(u,j,False)]
    return []


def canonical_endpoints(s,p,k):
    kids = child_table(p)
    leaves = [i for i,c in enumerate(kids) if i and not c]
    ancestors = []
    for v in range(len(s)):
        chain = set()
        while v>=0:
            chain.add(v)
            v=p[v]
        ancestors.append(chain)
    ends = {}
    for labels in itertools.product(*([j for j in range(k) if s[v]&(1<<j)] for v in leaves)):
        end = [0]*len(s)
        for v,j in zip(leaves,labels):
            for u in ancestors[v]:
                end[u] |= 1<<j
        end[0] = s[0]
        surplus = [(v,j) for v,row in enumerate(s) for j in range(k) if row & ~end[v] & (1<<j)]
        hooks = [sum(j==l and v in ancestors[w] for w,l in surplus) for v,j in surplus]
        count,remainder = divmod(math.factorial(len(surplus)),math.prod(hooks))
        assert not remainder and tuple(end) not in ends
        ends[tuple(end)] = count
    return ends


def starting_rows(p,k):
    def extend(prefix):
        i = len(prefix)
        if i==len(p):
            yield prefix
        else:
            for val in range(1,(1<<k)):
                if not val & ~prefix[p[i]]:
                    yield from extend(prefix+(val,))
    return extend(((1<<k)-1,))


def check_small(small,causal):
    digest,causal_digest = hashlib.sha256(),hashlib.sha256()
    summary,csum,hist = Counter(),Counter(),Counter()
    by_size = []
    for n in range(1,5):
        for k in range(1,4):
            sub = Counter()
            for rest in itertools.product(*(range(i) for i in range(1,n))):
                p = (-1,)+rest
                sub["trees"] += 1
                for s in starting_rows(p,k):
                    ends = canonical_endpoints(s,p,k)
                    hash_row(digest,[p,k,s,sorted(ends.items())])
                    sub["states"]+=1
                    sub["endpoint_pairs"]+=len(ends)
                    sub["paths"]+=sum(ends.values())
                    events = sorted(moves(s,p,k))
                    responses = [(e,local_response(s,p,e)) for e in events]
                    hash_row(causal_digest,[p,k,s,responses])
                    csum["states"]+=1
                    csum["first_moves"]+=len(events)
                    for e,new in responses:
                        csum["new_responses"]+=len(new)
                        hist[("gain" if e[2] else "loss",len(new))]+=1
            by_size.append(dict(sites=n,labels=k,**sub))
            summary.update(sub)
    assert small == dict(totals=dict(summary),by_size=by_size,sha256=digest.hexdigest())
    assert causal == dict(totals=dict(csum),histogram=[[s,n,c] for (s,n),c in sorted(hist.items())],
                          sha256=causal_digest.hexdigest())


def anchors(fork):
    path = HERE.parent/"receiver_next_edit_memory/results/native.json"
    fixture = HERE.parent/"one_loss_remote_receiver_geometry/results/remote_atomic_receipts.json.gz"
    assert hashlib.sha256(path.read_bytes()).hexdigest()=="6fa4f100cac309cb333caf4e8786ce95993b6d0771516ad848df83ef3160d5f2"
    assert hashlib.sha256(fixture.read_bytes()).hexdigest()=="3ca77adc1cc8c675466e84ebbd178fc160c2903600ff399edd68c9f08ff7e61b"
    native = json.loads(path.read_bytes())
    archive = json.loads(gzip.decompress(fixture.read_bytes()))
    nodes = [(archive["tree"],-1)]
    names,parents = [],[]
    while nodes:
        node,parent = nodes.pop()
        site = len(names)
        names.append(node[0]);parents.append(parent)
        nodes.extend((child,site) for child in reversed(node[1]))
    assert fork["names"] == names and fork["parents"] == parents and fork["palette"] == archive["uncut"]["palette"]
    assert fork["target"] == native["target"]
    for key,field in [("fork_hex","start"),("reunion_hex","goal")]:
        assert sum(mask<<(7*v) for v,mask in enumerate(fork[field])) == int(native[key],16)
    return native


def check_dag(fork):
    p,s = tuple(fork["parents"]),tuple(fork["start"])
    dag = fork["pruning"]
    records = {tuple(r["rows"]):r["edges"] for r in dag["states"]}
    assert len(records)==len(dag["states"])
    seen = set()
    internal = sorted(set(p[1:]))
    @cache
    def visit(state):
        seen.add(state)
        old = cover_profile(state,p,7)
        losses = {e for e in moves(state,p,7) if not e[2]}
        reported = records[state]
        assert losses == {(r["site"],r["slot"],False) for r in reported} and len(losses)==len(reported)
        paths = Counter()
        for r in reported:
            e = (r["site"],r["slot"],False)
            nxt = advance(state,e)
            assert list(nxt)==r["after"]
            new = cover_profile(nxt,p,7)
            coord = internal.index(p[e[0]])
            assert [old[coord],new[coord]]==[r["local_before"],r["local_after"]]
            assert all(a==b for i,(a,b) in enumerate(zip(old,new)) if i!=coord)
            assert r["trigger"] == (new[coord]>old[coord])
            assert [max(old),max(new),max(new)-max(old)] == [r["global_before"],r["global_after"],r["global_change"]]
            paths.update(visit(nxt))
        return paths or Counter({state:1})
    ends = visit(s)
    assert seen == records.keys() and ends==canonical_endpoints(s,p,7)
    assert dag["terminals"] == [dict(rows=list(e),paths=c) for e,c in sorted(ends.items())]


def check_fork_causal(fork,causal):
    p = tuple(fork["parents"])
    expected = []
    for row in fork["pruning"]["states"]:
        s = tuple(row["rows"])
        responses, singles, hist = [],[],Counter()
        for e in sorted(moves(s,p,7)):
            new = local_response(s,p,e)
            after = advance(s,e)
            assert set(new) == {b for b in moves(after,p,7)-moves(s,p,7) if b[0]!=e[0]}
            responses.append([list(e),[list(b) for b in new]])
            hist[str(len(new))]+=1
            if len(new)==1:
                second, = new
                profiles = [cover_profile(state,p,7) for state in (s,after,advance(after,second))]
                singles.append(dict(first=list(e),second=list(second),profiles=profiles))
        expected.append(dict(rows=list(s),events=responses,histogram=dict(hist),one_response=singles))
    assert expected==causal["fork_states"]


def reject(check):
    try:
        check()
    except (AssertionError,KeyError):
        return
    raise RuntimeError("Corrupt certificate was accepted")


def main(folder):
    plan_hashes = {
        "PLAN.md":"dc8b87d7adb52dc999bd66a2305ef3f0fe8b0d4c532160ba4392971c1da6d2b0",
        "CAUSAL_PLAN.md":"e2bb77f049893e5ad386b416c3712c72fc4366070e75463008f9665f95fd5de7",
        "DEPTH_PLAN.md":"a8ffe7df9d6a53f8a203711c6bb58b9e191ddafd57cbc5ea6f31d45b3672693c",
    }
    for name,digest in plan_hashes.items():
        assert hashlib.sha256((HERE/name).read_bytes()).hexdigest()==digest
    fork,small,causal = [json.loads((folder/(name+".json")).read_text()) for name in ("fork","small","causal")]
    depth = json.loads((folder/"depth.json").read_text())
    verify_depth(depth)
    native = anchors(fork)
    p,s = tuple(fork["parents"]),tuple(fork["start"])
    measured = cover_profile(s,p,7)
    assert fork["measured"]==measured
    legal = moves(s,p,7)
    raw = {7*v+j for v,j,g in legal}
    limited = set()
    for e in legal:
        new = cover_profile(advance(s,e),p,7)
        assert sum(abs(x-y) for x,y in zip(measured,new))<=1
        if sum(abs(x-y) for x,y in zip(fork["target"],new))<=1:
            limited.add(7*e[0]+e[1])
    assert limited == {r["code"] for r in native["admissible_first_edits_without_endpoint"]}
    shortest = {r["code"] for r in native["first"] if r["status"]=="witness"}
    assert set(fork["symmetry"]) == {"holdings","retained","endpoint"}
    for name,q,end,edits in [("holdings",None,None,raw),("retained",fork["target"],None,limited),
                             ("endpoint",fork["target"],fork["goal"],shortest)]:
        graph = Incidence(p,s,q,end)
        group = fork["symmetry"][name]
        graph.verify(group,edits)
        if name=="endpoint":
            bad = deepcopy(group)
            bad["orbits"][0].pop()
            reject(lambda:graph.verify(bad,edits))
    check_dag(fork)
    check_fork_causal(fork,causal)
    check_small(small,causal["small"])
    for field in ("rows","paths"):
        bad = deepcopy(fork)
        terminal = bad["pruning"]["terminals"][0]
        if field=="rows":
            terminal["rows"] = list(s)
        else:
            terminal["paths"]+=1
        reject(lambda:check_dag(bad))
    bad = deepcopy(causal)
    seed = next(r for r in bad["fork_states"] if r["rows"]==list(s))
    seed["one_response"][0]["second"][0] = seed["one_response"][0]["first"][0]
    reject(lambda:check_fork_causal(fork,bad))
    bad_depth = deepcopy(depth)
    bad_depth[-1]["path_count"] -= 1
    reject(lambda:verify_depth(bad_depth))
    print("Validated exact groups and all orbit images, complete pruning DAG and causal edit tables.")
    print("Endpoint and hook-length certificates match all 1,052 indexed states; local response identity matches all 6,094 first moves.")
    print("Verified all 16 depth fixtures; rejected false orbit, terminal, path count, different-site response and duplicated-spine count.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    parser=argparse.ArgumentParser()
    parser.add_argument("folder",type=Path)
    main(parser.parse_args().folder)
