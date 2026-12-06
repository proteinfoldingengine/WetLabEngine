"""Verify one prepared M1 unique-cover contrast against pinned stock code."""
from collections import Counter
from hashlib import sha1
from itertools import combinations, permutations
import json
from pathlib import Path
import sys

ARCHIVE=Path(sys.argv[1])
for name, digest in (
    ("model.py", "a4a6407990c36084ab3b6e8e7da9022a4f9d63a8"),
    ("mechanisms.py", "ab3541cba29d5e1ebd4fe6c56128daf020c1a81f"),
    ("verifier.py", "e19999dfd46cd134d8191a59da7b8bf2cdb74b43"),
):
    b=(ARCHIVE/name).read_bytes()
    assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==digest
sys.path.insert(0,str(ARCHIVE))
from mechanisms import produce
from verifier import item, verify_record

A=[{0,1,2},{0,3,4},{1,4,5},{1,2,6},{0,1,3},{0,5,6}]
B=A[:-1]+[{2,3,5}]

def overlap(rows):
    return [[len(a&b) for b in rows] for a in rows]

def covers(rows,n):
    return [set(p) for p in combinations(range(7),n) if all(set(p)&r for r in rows)]

def degrees(rows):
    return sorted(sum(i in r for r in rows) for i in range(7))

def endpoint(rows, x, y):
    return [sorted(row|{x} if y in row else row) for row in rows]

assert overlap(A)==overlap(B)
assert degrees(A)!=degrees(B)
counts=Counter()
transient_census=Counter()
examples={}
for rank in permutations(range(7)):
    for name,base,original_pair in [("A",A,(0,1)),("B",B,(1,3))]:
        rows=[{rank[x] for x in row} for row in base]
        assert not covers(rows,1)
        assert covers(rows,2)==[{rank[i] for i in original_pair}]
        x,y=sorted(rank[i] for i in original_pair)
        case=item("M1","layers",7,[3]*6,1,rows,{"peak":2})
        record=produce(case)
        assert not verify_record(case,record)
        path=record["path"]
        assert (path[0],path[-1])==(endpoint(rows,x,y),endpoint(rows,y,x))
        assert all(covers([set(r) for r in state],1) for state in path)
        assert len(record["facts"]["layers"])==1
        start=tuple(sorted(rows[0]))
        enriched=tuple(sorted(rows[0]|{rank[3]}))
        left,right=tuple(path[0][0]),tuple(path[-1][0])
        direction="none" if name=="A" else "gains" if rank[1]<rank[3] else "loses"
        assert (left,right)==((start,start) if direction=="none" else (start,enriched) if direction=="gains" else (enriched,start))
        counts[name+"_"+direction]+=1
        back={j:i for i,j in enumerate(rank)}
        transient=tuple(sorted({back[v] for state in path for v in state[0] if v not in rows[0]}))
        assert (3 in transient)==(name=="B")
        transient_census[f"{name}_{transient}"]+=1
        if rank==tuple(range(7)):
            examples[name]={"record":record,"first_receiver":list(path[0][0]),"last_receiver":list(path[-1][0])}
            if name=="B":
                from copy import deepcopy
                bad=deepcopy(record)
                bad["path"][-1][0].remove(3)
                assert verify_record(case,bad)
assert counts=={"A_none":5040,"B_gains":2520,"B_loses":2520}
order=[0,5,2,3,4,1]
rank=[2,3,4,0,1,5,6]
adverse_rows=[{rank[x] for x in A[i]} for i in order]
adverse_case=item("M1","layers",7,[3]*6,1,adverse_rows,{"peak":2})
adverse=produce(adverse_case)
assert not verify_record(adverse_case,adverse)
assert rank[3] not in adverse["path"][0][0] and rank[3] not in adverse["path"][-1][0]
assert any(rank[3] in v[0] for v in adverse["path"])
print(json.dumps({"counts":dict(counts),"labels_seen_beyond_start":dict(transient_census),"overlap_both":overlap(A),
 "degree_A":degrees(A),"degree_B":degrees(B),"examples":examples,
 "rejects_receiver_endpoint_erasure":True,"row_priority_adverse":{"order":order,"rank":rank,"receiver_path":[r[0] for r in adverse["path"]]}},sort_keys=True,indent=2))
