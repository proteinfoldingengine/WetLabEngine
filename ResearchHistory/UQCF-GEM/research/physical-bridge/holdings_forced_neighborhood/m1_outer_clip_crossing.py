"""Single exploratory witness; not a preregistered campaign."""
from hashlib import sha256
from pathlib import Path
import sys
archive = Path(sys.argv[1])
for n,h in {"model.py":"3c01f1f348d1d9bc4a4b4ad6b501d41db24b02e54cfe8cd394eeac80152bbee7","mechanisms.py":"6a54d4fbb6d26b7f07e08e62e42afabaeb45b12995a5686ec25d13942f85dbdb","verifier.py":"19f3cb383e3976a72285ad30a0cd5a52a74b4b7f2e9a86653a2f8ecfbaaac150"}.items():
    assert sha256((archive/n).read_bytes()).hexdigest() == h, n
sys.path.insert(0, str(archive.resolve()))
import model, mechanisms, verifier, json
from itertools import combinations
def state(bits):
 return tuple(frozenset(i for i in range(5) if m>>i&1) for m in bits)
def masks(s):
 return [sum(1<<i for i in r) for r in s]
def brute(s):
 for n in range(1,6):
  for c in combinations(range(5),n):
   if all(set(c)&r for r in s):return c
start=state([2,4,12,21,8])
case=verifier.item("M1","layers",5,[1]*5,2,start,{"peak":3})
stock=mechanisms.produce(case)
errors=verifier.verify_record(case,stock)
assert not errors, errors
raw=list(map(model.state,stock["facts"]["original_path"]))
assert [masks(x) for x in raw]==[[2,6,14,23,8],[2,6,14,21,8],[2,6,12,21,8],[2,4,12,21,8],[2,12,12,21,8],[2,12,12,29,8]]
alt=raw[:]; alt[1]=state([2,6,12,21,8])
assert all(brute(x)==model.cover(x) for x in raw+alt)
assert list(map(brute,raw))==list(map(brute,alt))
assert model.cover(raw[1])==(0,1,3)
assert [[i for i,(a,b) in enumerate(zip(q,model.shadow(q))) if a!=b] for q in [raw[1],alt[1]]]==[[0,1,2],[0,1]]
p,q=model.clip(raw,2),model.clip(alt,2)
assert list(map(model.plain,p[0]))==stock["path"]
assert len(p[0])==18 and len(q[0])==16
assert all(brute(a) and len(brute(a))==2 for a in p[0]+q[0])
assert p[0][0]==q[0][0] and p[0][-1]==q[0][-1]
assert all(sum(len(a^b) for a,b in zip(x,y))==1 for z in [p[0],q[0]] for x,y in zip(z,z[1:]))
assert [i for i,x in enumerate(p[0]) if 0 in x[2]]==[3,4]
assert not any(0 in x[2] for x in q[0])
print(json.dumps(dict(covers=list(map(brute,raw)),stock_len=len(p[0]),mask_len=len(q[0]),stock_receiver_has_0=[i for i,x in enumerate(p[0]) if 0 in x[2]],endpoint=[masks(p[0][0]),masks(p[0][-1])],verifier=errors)))
