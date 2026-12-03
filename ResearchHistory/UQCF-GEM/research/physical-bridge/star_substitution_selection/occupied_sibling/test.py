"""Follow one incoming role from its parent acquisition through two sibling gains."""
from collections import Counter
from functools import lru_cache
from importlib.util import spec_from_file_location, module_from_spec
from itertools import permutations
from pathlib import Path
import gzip
import json
from hashlib import sha1
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "clearance_return_memory"))
from matched_calls import m9, run
from verifier import verify_nested
REPO = Path(sys.argv[1]).resolve()
BASE = "ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary"
SOURCE = REPO / BASE
CERT = "evidence/science/scientific/CERTIFICATE.json.gz"
# Git blobs at f6d4d792aa6ec1d7c058eeb21fa3a4de267dacb8.
for filename,digest in {
    "producer.py":"0501a1b32c0a660646ff95ecbb8a37a8f2e04b80",
    "feasibility.py":"9e995e21c9a477034a2fd4be615e28a2551b0bf9",
    "cover.py":"7680cbacb22eac984f5377ad0b679e95b4632785",
    "coverage.py":"e90576a0285357f62ca2f9d9cac872b2a226e823",
    "verifier.py":"54e23706c170d0bb82c1b78161290145b6b99af7",
    CERT:"9dd2e4445bca36dfe59f10fc7b7debd1ee2bc81e",
}.items():
    raw=(SOURCE/filename).read_bytes()
    assert sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==digest
sys.path.insert(0,str(SOURCE))


def module(name, filename):
    spec = spec_from_file_location(name, SOURCE/filename)
    mod = module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


stock = module("archived_four_producer","producer.py")
verifier = module("archived_four_verifier","verifier.py")
BINARY = ((),())
TREE = (BINARY,)*4
Q = [3,2,2,2,2]
NODES = stock.layout(TREE)


def columns(rows,k):
    return [sum(1<<v for v,row in enumerate(rows) if z in row) for z in range(k)]


def table(masks,n):
    return [[z for z,m in enumerate(masks) if (m>>v)&1] for v in range(n)]


def edited_site(before,after):
    bit, = [a^b for a,b in zip(before,after) if a!=b]
    assert bit.bit_count()==1
    return bit.bit_length()-1


def chains(path,parent,tips,z):
    """Require uninterrupted custody at the parent and the first tip, since genuine gains."""
    col = [masks[z] for masks in path]
    parent_gain = None
    births = {}
    hits = []
    for step,(before,after) in enumerate(zip(col,col[1:]),1):
        if before==after:
            continue
        change = before^after
        assert change.bit_count()==1
        v = change.bit_length()-1
        gain = bool(after & change)
        if v==parent:
            parent_gain = step if gain else None
            births = {}
        if v not in tips:
            continue
        if not gain:
            births.pop(v,None)
        elif parent_gain is not None:
            for sibling,t0 in births.items():
                if sibling!=v and before & (1<<sibling):
                    hits.append(dict(role=z,parent_gain=parent_gain,first_gain=t0,first_tip=sibling,
                                     second_gain=step,second_tip=v))
            births[v] = step
    return hits


def release(path,event,parent):
    z = event["role"]
    t,u = event["first_tip"],event["second_tip"]
    for i in range(event["second_gain"]+1,len(path)):
        if any(not path[i][z] & (1<<s) for s in (t,u)):
            return dict(frame=i,lost_at=t if not path[i][z] & (1<<t) else u,
                        c_at_parent=bool(path[i][z] & (1<<parent)))
    return None


@lru_cache(None)
def profile(masks):
    return tuple(verifier.profile_check(TREE,len(masks),list(masks)))


def check_path(path,expected):
    assert path[-1]==expected and profile(tuple(path[0]))==tuple(Q)==profile(tuple(path[-1]))
    for old,new in zip(path,path[1:]):
        assert sum((a^b).bit_count() for a,b in zip(old,new))==1
        assert sum(abs(a-b) for a,b in zip(profile(tuple(new)),Q))<=1


def campaign():
    doc = json.load(gzip.open(SOURCE/CERT))
    checked = verifier.verify(doc)
    counts = Counter()
    example = None
    for rec in doc["records"]:
        if rec["identity"][0]!="N":
            continue
        _,name,q,k,perm,mode=rec["identity"]
        tree=stock.TREES[name]
        census=stock.normalize(rec["start"],tree,k,q)
        assert census==rec["path"]
        counts["replayed"]+=1
        nodes=stock.layout(tree)
        matches=[]
        for v in nodes[0]:
            if len(nodes[v])!=2 or any(nodes[t] for t in nodes[v]):
                continue
            for z in range(k):
                if census[0][z] & (1<<v):
                    continue
                matches.extend((v,e) for e in chains(census,v,nodes[v],z))
        if matches:
            counts["calls_with_parent_and_both_tip_gains"]+=1
            counts["chains"]+=len(matches)
            if q[0]==3:
                counts["rank_three_calls_with_chain"]+=1
                if example is None:
                    v,e=matches[0]
                    example=dict(identity=rec["identity"],parent=v,chain=e,release=release(census,e,v))
    return dict(whole_certificate=checked["status"],counts=dict(counts),rank_three_example=example)


def constellation():
    case = next(c for c in m9(None) if c["identity"][1]["h"]==2 and c["identity"][1]["q"]==3)
    full, errors = run(case)
    assert not errors
    nodes=full["nodes"]
    start=full["nested_path"][0]
    roots=nodes[0]
    old=[v for v in roots if start[v]!=start[0]]
    redundant=[v for v in roots if v not in old]
    focal,=[v for v in old if all(set(start[v]).isdisjoint(start[w]) for w in old if v!=w)]
    B=set(start[focal])
    D,={tuple(sorted(set.union(*(set(start[t]) for t in nodes[v])))) for v in redundant}
    c,=set(start[0])-B-set(D)
    k=len(start[0])
    assert len(old)==4 and len(redundant)==2
    assert not chains([columns(f,k) for f in full["nested_path"]],focal,nodes[focal],c)
    try:
        stock.normalize(columns(start,k),(BINARY,)*6,k,[3]+[2]*6)
    except stock.ConstructionFailure as e:
        assert str(e.original)=="scope"
    else:
        raise AssertionError("six-parent input unexpectedly admitted")
    return full,old,focal,redundant,c,k


def panel():
    full,old,focal,redundant,c,k=constellation()
    nodes=full["nodes"]
    start=full["nested_path"][0]
    counts,by_slot,stats=Counter(),Counter(),Counter()
    example=None
    default=None
    verified_ends={}
    for parent_order in permutations(old):
        mapped=[0]+[s for v in parent_order for s in [v]+nodes[v]]
        source=columns([start[v] for v in mapped],k)
        assert {mapped[s] for s in NODES[0]}==set(old)
        v=mapped.index(focal)
        for order in permutations(range(k)):
            trace=[]
            try:
                path=stock.normalize(source,TREE,k,Q,order,trace)
            except stock.ConstructionFailure as e:
                counts["refused: "+str(e.original)]+=1
                continue
            if order not in verified_ends:
                _,_,end=verifier.model(TREE,Q,k)
                canonical=[0]*k
                for j,z in enumerate(order):
                    canonical[z]=end[j]
                verified_ends[order]=canonical
            check_path(path,verified_ends[order])
            counts["verified"]+=1
            found={z:chains(path,v,NODES[v],z) for z in set(start[0])-set(start[focal])}
            if any(found.values()):
                counts["any_incoming_role_shared"]+=1
            if parent_order==tuple(old) and order==tuple(range(k)):
                default=dict(frames=len(path),initial_c=c,any_roles=[z for z,seq in found.items() if seq],
                             original_c_chains=found[c])
            if not found[c]:
                continue
            counts["original_c_shared"]+=1
            by_slot[parent_order.index(focal)]+=1
            for e in found[c]:
                r=release(path,e,v)
                assert r is not None
                stats["chains"]+=1
                stats["second_holder_keeps_c_at_return"]+=bool(path[-1][c] & (1<<e["second_tip"]))
                stats["first_holder_keeps_c_at_return"]+=bool(path[-1][c] & (1<<e["first_tip"]))
                stats["c_at_parent_at_return"]+=bool(path[-1][c] & (1<<v))
                if example is None:
                    expanded=[]
                    for state in path:
                        frame=[s[:] for s in start]
                        for i,row in enumerate(table(state,len(mapped))):
                            frame[mapped[i]]=row
                        expanded.append(frame)
                    assert not verify_nested(expanded,nodes,full["targets"],k)
                    def site_event(i):
                        t,=[t for t,(a,b) in enumerate(zip(expanded[i-1],expanded[i])) if a!=b]
                        z,=set(expanded[i-1][t])^set(expanded[i][t])
                        return [i,t,z,"+" if z in expanded[i][t] else "-"]
                    ephys=dict(e,first_tip=mapped[e["first_tip"]],second_tip=mapped[e["second_tip"]])
                    first_loss=next((i for i in range(e["first_gain"]+1,e["second_gain"]) if
                        expanded[i][focal]!=expanded[i-1][focal] and
                        set(expanded[i][focal]) < set(expanded[i-1][focal])),None)
                    example=dict(parent_order=parent_order,palette=order,focal=focal,c=c,
                        chain=ephys,physical_edits=[site_event(i) for i in (e["parent_gain"],e["first_gain"],e["second_gain"],r["frame"])],
                        intermediate_parent_loss=site_event(first_loss) if first_loss is not None else None,
                        rows_at_second=[expanded[e["second_gain"]][i] for i in [focal]+nodes[focal]],
                        all_parents_at_second=[expanded[e["second_gain"]][i] for i in nodes[0]],
                        ranks_at_second=profile(tuple(path[e["second_gain"]])),steps=len(path)-1,
                        final_focal=[expanded[-1][i] for i in [focal]+nodes[focal]],
                        trace=trace,embedded_path_verified=True)
    return dict(original_c=c,physical_focal=focal,physical_tips=nodes[focal],redundant=redundant,
                default=default,counts=dict(counts),success_by_focal_slot=dict(by_slot),
                chain_counts=dict(stats),example=example)


if __name__=="__main__":
    print(json.dumps(dict(archive=campaign(),panel=panel()),indent=2,sort_keys=True))
