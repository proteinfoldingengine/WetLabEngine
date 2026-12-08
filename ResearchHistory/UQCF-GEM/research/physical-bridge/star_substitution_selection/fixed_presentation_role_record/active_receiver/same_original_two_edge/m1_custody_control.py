"""Stock M1 receiver equivalence with and without semantic 3 at the named row W."""
from collections import Counter
from hashlib import sha1
from itertools import combinations, permutations
import json
from pathlib import Path
import sys

archive=Path(sys.argv[1])
for name,digest in (
    ("model.py","a4a6407990c36084ab3b6e8e7da9022a4f9d63a8"),
    ("mechanisms.py","ab3541cba29d5e1ebd4fe6c56128daf020c1a81f"),
    ("verifier.py","e19999dfd46cd134d8191a59da7b8bf2cdb74b43"),
):
    b=(archive/name).read_bytes()
    assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==digest
sys.path.insert(0,str(archive))
from mechanisms import produce
from verifier import item,verify_record

B=[{0,1,2},{0,3,4},{1,4,5},{1,2,6},{0,1,3},{2,3,5}]
C=[B[i] for i in (0,1,5,3,4,2)]
palette=set(range(7))
pairs=list(map(set,combinations(range(7),2)))
def covers(rows):
    return [a for a in pairs if all(a&row for row in rows)]
def matrix(rows):
    return [[len(u&v) for v in rows] for u in rows]
def support_signature(rows):
    return tuple(sorted(sum(1<<i for i,row in enumerate(rows) if x in row) for x in range(7)))
G=matrix(B)
assert matrix(C)==G and covers(B)==covers(C)==[{1,3}]
assert 3 in B[5] and 3 not in C[5]
assert covers(B[:5])==[{0,1},{1,3},{1,4}]
assert covers(C[:5])==[{0,2},{1,3},{2,3}]
assert covers([row for i,row in enumerate(C) if i!=2])==covers(B[:5])
# Exhaust all matched rows with fixed R, active palette and W lacking 3.
# The backtracking only prunes a failed necessary pairwise constraint.
opts=list(map(set,combinations(range(7),3)))
def fill(prefix):
    i=len(prefix)
    if i==6:
        if set.union(*prefix)==palette and covers(prefix)==[{1,3}]:
            yield prefix
        return
    for row in opts:
        if (i!=5 or 3 not in row) and all(len(row&old)==G[i][j] for j,old in enumerate(prefix)):
            yield from fill(prefix+[row])
solutions=list(fill([B[0]]))
by_distance=Counter(sum(x!=y for x,y in zip(B,rows)) for rows in solutions)
assert by_distance=={2:1,3:2,4:3,5:6}
assert [rows for rows in solutions if sum(x!=y for x,y in zip(B,rows))==2]==[C]
orbit={support_signature([B[i] for i in order]) for order in permutations(range(6))}
assert all(support_signature(rows) in orbit for rows in solutions)

census=Counter()
examples={}
for rank in permutations(range(7)):
    actual=[]
    for base in (B,C):
        rows=[{rank[x] for x in row} for row in base]
        definition=item("M1","layers",7,[3]*6,1,rows,{"peak":2})
        rec=produce(definition)
        assert not verify_record(definition,rec)
        path=rec["path"]
        actual.append([t[0] for t in path])
        if rank==tuple(range(7)) and base is C:
            assert next(i for i,v in enumerate(path) if 3 in v[0])==1
            assert next(i for i,v in enumerate(path) if 3 in v[5])==3
        r=tuple(sorted(rows[0]))
        assert {tuple(path[0][0]),tuple(path[-1][0])}=={r,tuple(sorted(rows[0]|{rank[3]}))}
    tag="same" if actual[0]==actual[1] else "different"
    census[tag]+=1
    examples.setdefault(tag,{"rank":rank,"receiver_histories":actual})
assert census=={"same":1680,"different":3360}
assert examples["same"]["rank"]==tuple(range(7))
assert examples["same"]["receiver_histories"][0]==[[0,1,2]]+[[0,1,2,3]]*5
print(json.dumps({"indexed_receiver_census":dict(census),"fixture_counts_by_distance":dict(by_distance),
 "pairwise_matrix":G,"w_holds_3":[True,False],"examples":examples},sort_keys=True,indent=2))
