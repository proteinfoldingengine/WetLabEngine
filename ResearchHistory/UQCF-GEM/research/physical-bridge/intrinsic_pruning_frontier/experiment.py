"""Joint label/tree symmetries, archived atomic deletion, and explicit finite enumeration."""
import argparse
import gzip
import hashlib
import itertools
import json
import math
import sys
from collections import Counter
from functools import cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARCH = HERE.parent/"one_loss_remote_receiver_geometry"
STUDY = HERE.parent/"receiver_next_edit_memory"
sys.path.insert(0,str(ARCH/"atomic"))
import engine
import verify as receipt_checker

PINS = {
    STUDY/"results/native.json": "6fa4f100cac309cb333caf4e8786ce95993b6d0771516ad848df83ef3160d5f2",
    ARCH/"results/remote_atomic_receipts.json.gz": "3ca77adc1cc8c675466e84ebbd178fc160c2903600ff399edd68c9f08ff7e61b",
    ARCH/"atomic/engine.py": "6502835186740c437b636cb08a63a446614b196df5dc1ca50a0c7ba07e4f6260",
    ARCH/"atomic/verify.py": "8aa98fa05f473a10b81439e06aba4c20f5e97138262ae472dd191591d06fd670",
}


def inputs():
    for path,digest in PINS.items():
        assert hashlib.sha256(path.read_bytes()).hexdigest() == digest
    old = json.loads((STUDY/"results/native.json").read_bytes())
    fixture = json.loads(gzip.decompress((ARCH/"results/remote_atomic_receipts.json.gz").read_bytes()))
    names, parents = [], []
    def visit(node, parent):
        site = len(names)
        names.append(node[0])
        parents.append(parent)
        for child in node[1]:
            visit(child,site)
    visit(fixture["tree"],-1)
    decode = lambda key: tuple((int(old[key],16) >> (7*i)) & 127 for i in range(len(names)))
    return old,names,tuple(parents),fixture["uncut"]["palette"],decode("fork_hex"),decode("reunion_hex")


def children(parents):
    return [[v for v in range(1,len(parents)) if parents[v]==u] for u in range(len(parents))]


def view_columns(rows,k):
    return [[v for v,row in enumerate(rows) if row & (1<<j)] for j in range(k)]


def legal_native(rows,parents):
    return rows[0] == 127 and all(rows) and all(not rows[v] & ~rows[parents[v]] for v in range(1,len(rows)))


def replace(rows,site,slot):
    return rows[:site]+(rows[site] ^ (1<<slot),)+rows[site+1:]


def profile(rows,parents):
    cols = view_columns(rows,7)
    return [engine.tau_at(parents,cols,v) for v,kids in enumerate(children(parents)) if kids]


def legal_sets(old,rows,parents):
    observed = profile(rows,parents)
    raw, current, retained = [],[],[]
    for v in range(len(rows)):
        for j in range(7):
            after = replace(rows,v,j)
            if not legal_native(after,parents):
                continue
            code = 7*v+j
            raw.append(code)
            new = profile(after,parents)
            if sum(abs(a-b) for a,b in zip(new,observed)) <= 1:
                current.append(code)
            if sum(abs(a-b) for a,b in zip(new,old["target"])) <= 1:
                retained.append(code)
    assert current == raw
    assert retained == sorted(x["code"] for x in old["admissible_first_edits_without_endpoint"])
    shortest = sorted(x["code"] for x in old["first"] if x["status"]=="witness")
    return observed,[raw,retained,shortest]


def symmetry(rows,parents,target,goal,candidates):
    kids = children(parents)
    internal = [v for v,c in enumerate(kids) if c]
    colors = dict(zip(internal,target or []))
    end = goal or tuple(0 for _ in rows)
    def signatures(bits,extra,mark=None):
        sig = [None]*len(bits)
        for v in reversed(range(len(bits))):
            sig[v] = (bits[v],extra[v],colors.get(v,0),v==mark,tuple(sorted(sig[c] for c in kids[v])))
        return sig
    identity = signatures(rows,end)
    kernel = math.prod(math.factorial(n) for cs in kids for n in Counter(identity[c] for c in cs).values())
    pointed = {}
    for v in range(len(rows)):
        pointed.setdefault(signatures(rows,end,v)[0],[]).append(v)
    orbits = {code:set() for code in candidates}
    label_actions = []
    for perm in itertools.permutations(range(7)):
        trans = {m:sum(1<<perm[j] for j in range(7) if m&(1<<j)) for m in set(rows)|set(end)}
        bits = [trans[m] for m in rows]
        extra = [trans[m] for m in end]
        if signatures(bits,extra)[0] != identity[0]:
            continue
        label_actions.append(perm)
        images = [pointed[signatures(bits,extra,v)[0]] for v in range(len(rows))]
        for code,orbit in orbits.items():
            site,j = divmod(code,7)
            orbit.update(7*w+perm[j] for w in images[site])
    groups = sorted({tuple(sorted(o)) for o in orbits.values()})
    assert sorted(c for g in groups for c in g) == sorted(candidates)
    return dict(order=kernel*len(label_actions),site_kernel=kernel,label_permutations=label_actions,
                orbits=groups,fixed=[g[0] for g in groups if len(g)==1])


def archived_moves(rows,parents,k):
    before = view_columns(rows,k)
    for v in range(len(rows)):
        for j in range(k):
            try:
                receipt = engine.atomic(parents,before,j,v)
            except ValueError:
                continue
            delta,trigger = receipt_checker.verify_atomic(receipt)
            after = replace(rows,v,j)
            assert view_columns(after,k) == receipt["after"]
            yield after,dict(site=v,slot=j,trigger=trigger,global_change=delta,
                             local_before=receipt["tau_before"],local_after=receipt["tau_after"],
                             global_before=receipt["h_before"],global_after=receipt["h_after"])


def fork_dag(rows,parents):
    records = {}
    @cache
    def walk(s):
        if len(records)>=50000:
            raise RuntimeError("Unresolved: reached fork state budget")
        hits = Counter()
        edges = []
        records[s] = edges
        for after,receipt in archived_moves(s,parents,7):
            edges.append(dict(after=after,**receipt))
            hits.update(walk(after))
        return hits if edges else Counter({s:1})
    ends = walk(rows)
    return dict(states=[dict(rows=s,edges=e) for s,e in sorted(records.items())],
                terminals=[dict(rows=s,paths=n) for s,n in sorted(ends.items())])


def compact_bytes(record):
    return (json.dumps(record,separators=(",",":"))+"\n").encode()


def small_census():
    counts = Counter()
    digest = hashlib.sha256()
    by_size = []
    for n in range(1,5):
        for k in range(1,4):
            subtotal = Counter()
            for other in itertools.product(*(range(i) for i in range(1,n))):
                p = (-1,)+other
                @cache
                def descend(s):
                    ends = Counter()
                    for after,receipt in archived_moves(s,p,k):
                        ends.update(descend(after))
                    return ends or Counter({s:1})
                subtotal["trees"] += 1
                for rest in itertools.product(range(1,1<<k),repeat=n-1):
                    s = ((1<<k)-1,)+rest
                    if any(s[v] & ~s[p[v]] for v in range(1,n)):
                        continue
                    ends = descend(s)
                    digest.update(compact_bytes([list(p),k,list(s),[[list(e),c] for e,c in sorted(ends.items())]]))
                    subtotal["states"] += 1
                    subtotal["endpoint_pairs"] += len(ends)
                    subtotal["paths"] += sum(ends.values())
                descend.cache_clear()
            counts.update(subtotal)
            by_size.append(dict(sites=n,labels=k,**subtotal))
    return dict(totals=dict(counts),by_size=by_size,sha256=digest.hexdigest())


def main(folder):
    old,names,parents,palette,rows,end = inputs()
    measured,sets = legal_sets(old,rows,parents)
    modes = [("holdings",None,None),("retained",old["target"],None),("endpoint",old["target"],end)]
    groups = {key:symmetry(rows,parents,q,e,edits) for (key,q,e),edits in zip(modes,sets)}
    result = dict(names=names,parents=parents,palette=palette,start=rows,goal=end,
                  measured=measured,target=old["target"],symmetry=groups,pruning=fork_dag(rows,parents))
    small = small_census()
    folder.mkdir(parents=True,exist_ok=True)
    for name,obj in [("fork",result),("small",small)]:
        (folder/(name+".json")).write_text(json.dumps(obj,sort_keys=True,indent=2)+"\n")
    for name,g in groups.items():
        print(name,g["order"],[len(o) for o in g["orbits"]],g["fixed"])
    print("Pruning",len(result["pruning"]["states"]),result["pruning"]["terminals"])
    print("Small census",small["totals"])


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("output",type=Path)
    main(p.parse_args().output)
