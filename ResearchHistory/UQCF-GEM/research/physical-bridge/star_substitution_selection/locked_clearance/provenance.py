"""Attribute primitive edits, composing native local-to-parent maps into physical sites."""
import gzip
import hashlib
import json
import linecache
import sys
from collections import Counter, defaultdict
from pathlib import Path

from archive import motifs, signature

src = Path(sys.argv[1]).resolve()
hashes = {"producer.py":"be2e9d565127a97a5c40b8dc90b4c7e317001e738e240edfaf994f08b2adbc17",
          "verifier.py":"c470ae1fc854465d088157c2ea95e81d9a5ade25fd18122ef224e61cb314b6bc",
          "coverage.py":"af32c777264d094f044727d581fafe90d37b2888f69e68e42ad9499b18244c67"}
for name,digest in hashes.items():
    assert hashlib.sha256((src/name).read_bytes()).hexdigest() == digest
sys.path.insert(0,str(src))
import producer
import verifier
certificate = src/"evidence/science/scientific/CERTIFICATE.json.gz"
assert hashlib.sha256(certificate.read_bytes()).hexdigest() == "374769815047dbfeebf14cc73b628ca4510dc385075cfb67e440b5a20533f0b9"


def bindings(frame):
    chain = []
    while frame:
        if frame.f_code is producer._normalize.__code__:
            chain.append(frame)
        frame = frame.f_back
    return chain


def physical(chain, label, site):
    for outer in chain[1:]:
        loc = outer.f_locals
        label, site = loc["labels"][label], loc["vs"][site]
    return label, site


def original(case,tree):
    events, anchors = [], []
    replace_frames = {}
    def observe(f,event,fn):
        if event != "c_return" or getattr(fn,"__name__",None) != "append":
            return
        loc = f.f_locals
        obj = getattr(fn,"__self__",None)
        chain = bindings(f)
        if not chain:
            return
        if f.f_code is producer._normalize.__code__ and obj is loc.get("trace") and obj[-1]["kind"] == "anchor":
            role,parent = physical(chain,obj[-1]["label"],0)
            anchors.append((len(events),parent,role))
        if obj is not loc.get("path"):
            return
        caller = f.f_back
        if f.f_code.co_name == "change" and f.f_code.co_filename == producer.__file__:
            j,v = physical(chain,loc["j"],loc["c"])
            sign = "+" if loc["add"] else "-"
        elif f.f_code is producer.replace_role.__code__:
            sign = "+" if "|=" in linecache.getline(producer.__file__,f.f_lineno) else "-"
            j,v = physical(chain,loc["y" if sign=="+" else "x"],loc["v"])
        else:
            return
        extra = {}
        if f.f_code is producer.replace_role.__code__:
            token = replace_frames.setdefault(f,len(replace_frames))
            x,root = physical(chain,loc["x"],loc["child"])
            y,_ = physical(chain,loc["y"],loc["child"])
            extra = dict(invocation=token,source=x,destination=y,operand_root=root,
                         used=[physical(chain,0,v)[1] for v in loc["used"]])
        _,base = physical(chain,0,0)
        events.append(dict(label=j,site=v,sign=sign,primitive=f.f_code.co_name,
                           caller=caller.f_code.co_name,caller_line=caller.f_lineno,frame_root=base,**extra))
    prior = sys.getprofile()
    try:
        sys.setprofile(observe)
        spec = case["spec"]
        path = producer.normalize(case["start"],tree,spec["k"],spec["q"])
    finally:
        sys.setprofile(prior)
    assert path == case["path"] and len(events) == len(path)-1
    for a,b,ev in zip(path,path[1:],events):
        j,v = ev["label"],ev["site"]
        expect = a[:]
        assert (bool(expect[j] & (1<<v))) == (ev["sign"]=="-")
        expect[j] ^= 1<<v
        assert expect == b
    return events,anchors


def holds(raw,v):
    return frozenset(j for j,z in enumerate(raw) if z>>v&1)


def main():
    groups = {key:defaultdict(dict) for key in ("full_tree","full_tree_targets","local_ordered_roles_targets")}
    tally, examples, directions = Counter(),{},Counter()
    cases = json.loads(gzip.decompress(certificate.read_bytes()))["cases"]
    for ident,case in enumerate(cases):
        spec,path = case["spec"],case["path"]
        tree = verifier.SHAPES[spec["tree"]]
        for nodes in motifs(tree):
            p,r,*rest = nodes
            tips = rest[:3]
            for i,raw in enumerate(path):
                key = signature(raw,nodes)
                if key is None:
                    continue
                b,c,d = key
                _,start,end = verifier.model(tree,spec["q"],spec["k"],spec["permutation"],spec["mode"])
                assert case["failure"] is None
                verifier.path_check(tree,spec["k"],spec["q"],path,start,end)
                events,anchors = original(case,tree)
                prev,nxt = events[i-1],events[i]
                def name(ev):
                    site = ("parent","receiver","tip","tip","tip","sibling","sibling")[nodes.index(ev["site"])] if ev["site"] in nodes else "outside"
                    return f"{site}{ev['sign']}{dict(zip(key,'bcd')).get(ev['label'],'other')}"
                branch = name(nxt)
                def count(tag):
                    tally[f"{branch} | {tag}"] += 1
                directions[f"{name(prev)} then {branch}"] += 1
                internal = verifier.topology(tree)[2]
                indices = [internal.index(v) for v in (p,r)]
                pair = tuple(spec["q"][u] for u in indices)
                now = verifier.profile_check(tree,spec["k"],raw)
                after = verifier.profile_check(tree,spec["k"],path[i+1])
                assert tuple(now[u] for u in indices)==(2,1)
                count(f"target {pair}, after {tuple(after[u] for u in indices)}")
                count(f"outgoing {nxt['primitive']} via {nxt['caller']}:{nxt['caller_line']}")
                count(f"shape {spec['tree']}")
                def uniform(s,y):
                    return all(holds(s,v)=={y} for v in tips)
                active = [a for a in anchors if a[0]<=i and a[1]==p]
                count("local anchor already read" if active else "no local anchor yet")
                full_b = next((j for j in range(i+1,len(path)) if uniform(path[j],b)),None)
                if full_b is not None:
                    count("ever uniform b after")
                    if all(uniform(s,b) for s in path[full_b:]):
                        count("uniform b stays after first arrival")
                if uniform(end,b):
                    count("ends uniform b")
                if uniform(end,c):
                    count("ends uniform c")
                if any(c not in holds(s,r) for s in path[i+1:]):
                    count("root later loses c")
                if [name(e) for e in events[i:i+6]] == ["tip+b"]*3+["tip-c"]*3 and uniform(path[i+6],b):
                    count("immediate six-write transfer")
                record=dict(case=ident,hit=i,spec=spec,state=raw,nodes=nodes,roles=key,
                            previous=prev,next=nxt,local_anchors=[a for a in anchors if a[1]==p],
                            next_six=events[i:i+6],first_uniform_b=full_b,endpoint=end)
                examples.setdefault(branch,record)
                field = tuple(tuple(sorted(holds(raw,v))) for v in nodes)
                values = [(spec["tree"],tuple(raw)),(spec["tree"],tuple(raw),tuple(spec["q"])),(field,pair,key)]
                for table,k in zip(groups.values(),values):
                    table[k].setdefault(branch,record)
    result={}
    for name,table in groups.items():
        both=[v for v in table.values() if len(v)>1]
        result[name]=dict(total_groups=len(table),mixed=len(both),example=both[0] if both else None)
    print(json.dumps(dict(census=tally,incoming_to_outgoing=directions,groups=result,examples=examples),
                     indent=2,sort_keys=True))


if __name__ == "__main__":
    main()
