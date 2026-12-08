"""Replay the M4 source-context write, source reset, and receiver re-use."""
from hashlib import sha1
from itertools import permutations
import json
from pathlib import Path
import sys
archive=Path(sys.argv[1])
for file,digest in (("model.py","a4a6407990c36084ab3b6e8e7da9022a4f9d63a8"),
    ("mechanisms.py","ab3541cba29d5e1ebd4fe6c56128daf020c1a81f"),
    ("verifier.py","e19999dfd46cd134d8191a59da7b8bf2cdb74b43")):
    b=(archive/file).read_bytes()
    assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==digest
sys.path.insert(0,str(archive))
from mechanisms import produce
from verifier import item,verify_record

R,W,H,I,E,G=range(6)
A=[{0,4,5},{1,2,3},{0,1,4,6},{0,1,4,6},{2,3,5,8},{4,6,7}]
B=A[:];B[W]={1,2,4}
floors=[3,3,4,4,4,3]
ops=[(0,1),(1,6),(0,3)]
identity=tuple(range(9))

def run(rows,operations,f=floors,rank=identity):
    case=item("M4","clone_sequence",9,f,2,rows,{"operations":[[rank[i] for i in pair] for pair in operations]})
    record=produce(case)
    assert record["status"]=="PASS" and not verify_record(case,record)
    assert set(record["tau"])=={2}
    assert not record["facts"]["layers"]
    return record

def renamed(rows,rank):
    return [{rank[v] for v in row} for row in rows]

def path_pair(order,rank):
    ri,wi,ei,gi=(order.index(i) for i in (R,W,E,G))
    expected_r=[[{0,2,3},{0,2,3}],[{0,2,4},{0,2,5,8}]]
    summaries=[]; outside=[]
    for label,base in enumerate((A,B)):
        rows=renamed([base[i] for i in order],rank)
        check=run(rows,ops,[floors[i] for i in order],rank)
        k=check["facts"]["clones"];path=check["path"]
        rw,reset,probe=k
        assert rw["slots"]==[ri] and reset["slots"]==[wi]
        rx,ry=renamed(expected_r[label],rank)
        assert set(path[rw["end"]][ri])==set(path[reset["end"]][ri])==rx
        assert set(path[reset["end"]][wi])==renamed([{1,4,7}],rank)[0]
        old=path[reset["end"]]
        outside.append([row for i,row in enumerate(old) if i!=ri])
        assert (ri in probe["slots"])==bool(label)
        if label:assert probe["slots"][0]==ri
        assert set(path[-1][ri])==ry
        wrote=any(row[ri]!=old[ri] for row in path[probe["start"]:probe["end"]+1])
        assert wrote==bool(label)
        assert all(set(state[ei])==rows[ei] and set(state[gi])==rows[gi] for state in path)
        cover={rank[2],rank[4]}
        assert all(set(row)&cover for state in path for row in state)
        summaries.append(dict(clones=k,source_and_receiver=[[v[wi],v[ri]] for v in path]))
    assert outside[0]==outside[1]
    return summaries

identity_rows=tuple(range(6))
example=path_pair(identity_rows,identity)
for order in permutations(range(6)):
    path_pair(order,identity)
for sub in permutations((0,1,3,6)):
    rank=list(identity)
    for x,y in zip((0,1,3,6),sub):rank[x]=y
    path_pair(identity_rows,tuple(rank))

common=[{0,2,3},{1,4,7},*A[2:]]
controls={}
for guard in ({0,2,3},{0,2,4},{0,2,5,8}):
    rows=[guard,*common[1:]]
    p=run(rows,[ops[-1]])
    slot=0 in p["facts"]["clones"][0]["slots"]
    writes=any(set(v[0])!=guard for v in p["path"])
    controls["".join(map(str,sorted(guard)))]=[slot,writes]
assert controls=={"023":[False,False],"024":[True,True],"0258":[True,False]}

# Duplicate demand: the first operation deduplicates equal source shapes.
# The receiver still obtains the same set, so no row-origin tag is added.
dup=run(A+[A[W]],[ops[0]],floors+[3])
assert dup["facts"]["clones"][0]["demands"]==[[0,2,3]]
assert dup["path"][-1][R]==[0,2,3]
print(json.dumps(dict(reference=example,row_order_pairs=720,label_order_pairs=24,
    direct_probe_controls=controls,duplicate_demand_does_not_tag_source=True),sort_keys=True,indent=2))
