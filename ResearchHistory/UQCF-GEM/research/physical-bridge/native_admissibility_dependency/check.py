"""Unreviewed exploratory audit of inherited v16.26 star withdrawal legality."""
from itertools import product
from pathlib import Path
from hashlib import sha1, sha256
import importlib.util
import json

BASE = Path(__file__).resolve().parent
STOCK = BASE.parent / "kl_leaf_access" / "stock" / "atomic.py"
raw = STOCK.read_bytes()
assert sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest() == "c10ac57f988a439144e21898bd2b33ece0838a9b"
spec = importlib.util.spec_from_file_location("stock", STOCK)
stock = importlib.util.module_from_spec(spec)
spec.loader.exec_module(stock)

def rows(masks):
    return tuple((0,) + tuple(l for l, m in enumerate(masks,1) if m & (1<<i)) for i in range(3))

def run(ys, e):
    i,l = e
    p = (-1,) + (0,) * (max(max(y) for y in ys))
    try:
        d = stock.atomic(p,ys,i,l)
    except ValueError as exc:
        assert str(exc) in ("leaf","same union"), str(exc)
        return None
    return tuple(tuple(y) for y in d["after"])

def events(n):
    return tuple(product(range(3), range(1,n+1)))

def native(ys, n):
    return {e:z for e in events(n) if (z:=run(ys,e)) is not None}

# Independent mask specification, not a check of supplied records.
def predicted(masks):
    return {(i,l): rows(tuple(m ^ (1<<i) if k==l else m for k,m in enumerate(masks,1)))
            for i,l in events(len(masks))
            if masks[l-1] & (1<<i) and masks[l-1].bit_count() >= 2}

def domain(masks):
    return len(masks)==4 and all(type(m) is int and 1<=m<=7 for m in masks)

def cert(masks, result):
    assert domain(masks)
    return (masks,tuple(sorted(result.items())))

def verify(records, expected):
    assert len(records)==len(expected)
    assert len({k for k,_ in records})==len(records)
    assert dict(records)==expected

all_masks=tuple(product(range(1,8), repeat=4))
actual={m:native(rows(m),4) for m in all_masks}
expected={m:predicted(m) for m in all_masks}
assert actual == expected
records=[cert(m,actual[m]) for m in all_masks]
expect={m:cert(m,expected[m])[1] for m in all_masks}
verify(records,expect)
controls=0
for bad in (records[:-1], records[:-1]+[records[0]], [( (0,1,1,1),records[0][1])]+records[1:],
            [(records[0][0],records[-1][1])]+records[1:]):
    try: verify(bad,expect)
    except AssertionError: controls+=1
    else: raise AssertionError("bad certificate accepted")
assert controls==4 and not domain((0,1,1,1))
checks=disabled=created=conditional_pairs=0
for m,res in actual.items():
    for (i,l),z in res.items():
        next_m=tuple(mask ^ (1<<i) if j==l else mask for j,mask in enumerate(m,1))
        assert z==rows(next_m)
        later=actual[next_m]
        removed=set(res)-set(later)
        added=set(later)-set(res)
        assert not added
        created+=len(added)
        for j,k in res:
            if (j,k)==(i,l): continue
            loss=(j,k) not in later
            assert loss == (k==l and m[l-1].bit_count()==2)
            checks+=1
            disabled+=loss
        # Newly created pairwise dependency: for a leaf with 3 holders,
        # the two surviving operations both remain legal but exclude each other.
        if m[l-1]==7:
            survivors=[e for e in later if e[1]==l]
            assert len(survivors)==2
            for j,k in survivors:
                further=list(next_m);further[k-1]^=1<<j
                other=next(e for e in survivors if e!=(j,k))
                assert other not in actual[tuple(further)]
            conditional_pairs+=1

def work(ys):
    ds={(i,j):4*len(set(ys[i])^set(ys[j])) for i in range(3) for j in range(i+1,3)}
    return tuple(ds.values()), tuple(e for e,v in ds.items() if v==min(ds.values()))

# All leaves globally retained; x=1,a=2,b=3.
s=((0,1,2),(0,1,2,3),(0,1,4,5,6,7))
t=run(s,(0,1)); u=run(t,(1,1)); v=run(t,(1,2))
assert all(z is not None for z in (t,u,v))
assert all(z[2]==s[2] for z in (t,u,v))
assert all(work(z)[1]==((0,1),) for z in (s,t,u,v))
assert all(set().union(*map(set,z))==set(range(8)) for z in (s,t,u,v))
assert run(s,(2,1)) and run(t,(2,1)) and run(v,(2,1))
assert run(u,(2,1)) is None

print(json.dumps(dict(
    source_sha=sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest(),
    states=len(actual), proposed=len(actual)*12,
    legal=sum(map(len,actual.values())),
    ordered_distinct_legal_pairs=checks, cross_event_disables=disabled,
    new_legal_after_deletion=created, created_two_holder_pairs=conditional_pairs,
    rejected_controls=controls,
    canonical_records_sha256=sha256(repr(records).encode()).hexdigest(),
    witness=[dict(rows=z, work=work(z)[0], minimum_edges=work(z)[1],
                  receiver_legal=sorted(e[1] for e in native(z,7) if e[0]==2))
             for z in (s,t,u,v)]
),sort_keys=True,indent=2))
