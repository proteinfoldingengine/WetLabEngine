"""Bind transfers selected by unique live holdings to the original finite campaign."""
from collections import Counter
from functools import lru_cache
from itertools import permutations, product
import gzip
import hashlib
import json

from replay import STOCK, encode, hitting_rank
from producer import normalize
from verifier import canonical, path_valid

CERT = "f2de35e7f7fea13621c332cae71dbdc69da63cf8dd806827601fa90b07145a25"
LEAVES = ("X","Y","Z")


def count_cycles(p):
    seen = set()
    cycles = 0
    for i in range(len(p)):
        if i in seen:
            continue
        cycles += 1
        while i not in seen:
            seen.add(i)
            i = p[i]
    return cycles


def archive():
    data = (STOCK/"evidence/science/scientific/CERTIFICATE.json.gz").read_bytes()
    assert hashlib.sha256(data).hexdigest() == CERT
    entry, = (e for e in json.loads(gzip.decompress(data))["entries"] if (e["m"],e["k"]) == (3,4))
    graph = entry["graph"]
    indices = {tuple(s): i for i,s in enumerate(graph["states"])}
    target = indices[canonical(3,4,3)]

    @lru_cache(None)
    def check(rows):
        state = tuple(1 + sum(1 << (i+1) for i,v in enumerate(rows) if v & (1 << j)) for j in range(4))
        idx = indices[state]
        rec = entry["normalizations"][idx]
        assert rec["state"] == idx and rec["q"] == 3
        assert path_valid(rec["path"],idx,target,graph,3,0)
        path = normalize(state,3,4,3)
        assert path == [graph["states"][j] for j in rec["path"]]
        frames = [tuple(sum(1 << k for k,c in enumerate(frame) if c & (1 << (v+1)))
                        for v in range(3)) for frame in path]
        assert all(hitting_rank(tuple(sorted(rs)),4) == 3 for rs in frames)
        assert all(sum((v^w).bit_count() for v,w in zip(a,b)) == 1 for a,b in zip(frames,frames[1:]))
        # The prelude only canonicalizes labels absent from the first q palette slots.
        boundary = next(n for n,rs in enumerate(frames) if set(rs) == {1,2,4})
        assert (len(frames) - 1 - boundary) % 6 == 0
        entry_assignment = tuple(v.bit_length()-1 for v in frames[boundary])
        events = []
        for step in range(boundary,len(frames)-1,6):
            part = frames[step:step+7]
            start,end = part[0],part[-1]
            i,j = (next(s for s in range(3) if part[t][s] != part[t+1][s]) for t in (0,2))
            target_label = 1 << i
            assert [x for x,v in enumerate(start) if v == target_label] == [j]
            assert i != j and end[i] == target_label and end[j] == start[i]
            wanted = [list(start) for _ in range(7)]
            for t,val in enumerate((start[i],start[i]|8,8,8,8,8|target_label,target_label)):
                wanted[t][i] = val
            for t,val in enumerate((start[j],start[j],start[j],start[j]|start[i],start[i],start[i],start[i])):
                wanted[t][j] = val
            assert part == [tuple(v) for v in wanted]
            events.append((i,j,start[i].bit_length()-1,step))
        assert len(events) == 3-count_cycles(entry_assignment)
        return idx, boundary, entry_assignment, tuple(events), tuple(frames[-1])
    return check


def physical(checked, sites, labels):
    idx,boundary,assignment,events,end = checked
    return {"record":idx,"loop_entry_frame":boundary,
            "entry":[next("abcd"[labels[v]] for i,v in enumerate(assignment) if sites[i]==j) for j in range(3)],
            "transfers":[{"actor":LEAVES[sites[i]],"receiver":LEAVES[sites[j]],
                          "sent":"abcd"[labels[k]],"sought":"abcd"[labels[i]],"start_frame":frame}
                         for i,j,k,frame in events]}


def main():
    check = archive()
    starts = ((2,1,4),(2,4,1))
    counts = Counter()
    per_leaf = Counter()
    examples = {}
    for sites,labels in product(permutations(range(3)),permutations(range(4))):
        pair = [check(encode(s,sites,labels)) for s in starts]
        p,q = (physical(x,sites,labels) for x in pair)
        a,b = (p["transfers"],q["transfers"])
        assert pair[0][-1] == pair[1][-1]
        assert abs(len(a)-len(b)) == 1
        counts["matched_orders"] += 1
        counts["first_arm_more" if len(a)>len(b) else "second_arm_more"] += 1
        counts["an_arm_starts_the_loop_complete"] += min(len(a),len(b))==0
        if a and b:
            x,y = a[0],b[0]
            if (x["actor"],x["sent"],x["sought"]) == (y["actor"],y["sent"],y["sought"]):
                counts["same_first_actor_and_labels_different_receiver"] += x["receiver"]!=y["receiver"]
        for name in LEAVES:
            per_leaf[name] += [e["sent"] for e in a if e["receiver"]==name] != [
                e["sent"] for e in b if e["receiver"]==name]
        if sites==(0,1,2) and labels==(0,1,2,3):
            assert a[0]["actor"] == b[0]["actor"] == "X"
            assert a[0]["sent"] == b[0]["sent"] == "b"
            assert [a[0]["receiver"],b[0]["receiver"]] == ["Y","Z"]
            assert b[1]["receiver"] == "Z" and b[1]["sought"] == b[0]["sent"]
            examples["matched_first_actor"] = [p,q]
    # A three-cycle with an incoming label subsequently sent on to an untouched third site.
    original = physical(check((4,1,2)),(0,1,2),(0,1,2,3))
    assert [(t["actor"],t["receiver"],t["sent"]) for t in original["transfers"]] == [
        ("X","Y","c"),("Y","Z","c")]
    examples["receiver_becomes_next_actor"] = original
    return {"archive_sha256":CERT,"domain":{"leaves":3,"palette":4,"cover_rank":3},
            "counts":dict(counts),"different_sequence_of_incoming_labels":dict(per_leaf),
            "distinct_archive_records_verified":check.cache_info().currsize,
            "examples":examples}


if __name__=="__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))
