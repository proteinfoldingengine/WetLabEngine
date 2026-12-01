"""Enumerate induced copies of the seven-site receiver in the frozen v16.52 certificate."""
import gzip
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

leaf = ()
star = (leaf, leaf, leaf)
a = (star, leaf, leaf)
shapes = {"A": a, "F": (star, star, leaf), "G": (star, star, star),
          "H": (a, star, (leaf, leaf)), "J": ((star, leaf), (leaf, star), star)}


def motifs(shape):
    children = []
    def walk(subtree):
        v = len(children)
        children.append([])
        children[v] = [walk(t) for t in subtree]
        return v
    walk(shape)
    found = []
    for parent, cs in enumerate(children):
        for receiver in cs:
            siblings = [v for v in cs if v != receiver]
            tips = children[receiver]
            if len(siblings) == 2 and len(tips) == 3 and all(not children[v] for v in siblings + tips):
                found.append((parent, receiver, *tips, *siblings))
    return found


def signature(path_state, nodes):
    parent, r, t0, t1, t2, s, d = [
        frozenset(i for i, z in enumerate(path_state) if z >> v & 1) for v in nodes
    ]
    if len(r) != 2 or len(t0) != 1 or t0 != t1 or t0 != t2 or not t0 <= r:
        return None
    b, = r - t0
    c, = t0
    if len(s) != 1 or len(d) != 1:
        return None
    for src, ref in ((s,d),(d,s)):
        if src == {b} and ref.isdisjoint(r):
            return (b, c, next(iter(ref)))
    return None


def main():
    cert = Path(sys.argv[1])
    digest = hashlib.sha256(cert.read_bytes()).hexdigest()
    assert digest == "374769815047dbfeebf14cc73b628ca4510dc385075cfb67e440b5a20533f0b9"
    cases = json.loads(gzip.decompress(cert.read_bytes()))["cases"]
    assert len(cases) == 7236
    regions = {k: motifs(shape) for k, shape in shapes.items()}
    counts = Counter()
    departures = Counter()
    witnesses = {}
    for case_id, case in enumerate(cases):
        path = case["path"]
        assert path and path[0] == case["start"]
        counts["cases"] += 1
        counts["states_all_shapes"] += len(path)
        any_hit = False
        for nodes in regions[case["spec"]["tree"]]:
            counts["eligible_case_regions"] += 1
            counts["eligible_state_regions"] += len(path)
            previous = None
            for i, raw in enumerate(path):
                key = signature(raw, nodes)
                if key is not None:
                    any_hit = True
                    counts["matching_states"] += 1
                    if i == 0 or previous != key:
                        counts["initial_matches" if i == 0 else "proper_arrivals"] += 1
                        witnesses.setdefault("initial" if i == 0 else "arrival",
                                             dict(case_id=case_id, index=i, state=raw, nodes=nodes, roles=key))
                    if i == len(path)-1:
                        counts["matched_path_ends"] += 1
                    elif signature(path[i+1], nodes) != key:
                        counts["departures"] += 1
                        changes = [(j, (x^y).bit_length()-1, int(y>x)) for j,(x,y)
                                   in enumerate(zip(raw,path[i+1])) if x != y]
                        assert len(changes) == 1
                        j, v, add = changes[0]
                        site = ("parent","receiver","tip","tip","tip","sibling","sibling")[nodes.index(v)]
                        role = dict(zip(key, "bcd")).get(j,"other")
                        departures[f"{site} {'gains' if add else 'loses'} {role}"] += 1
                previous = key
        counts["matching_cases"] += any_hit
    print(json.dumps(dict(certificate_sha256=digest, regions=regions, counts=counts,
                          departure_edits=departures, witnesses=witnesses), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
