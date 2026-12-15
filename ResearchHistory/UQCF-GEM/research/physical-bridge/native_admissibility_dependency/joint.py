"""Run with Python 3.10+ and assertions enabled."""
from itertools import permutations, product
from collections import Counter
from functools import cache
from hashlib import sha1
from pathlib import Path
import importlib.util
path=Path(__file__).resolve().parents[1]/'kl_leaf_access/stock/atomic.py'
raw=path.read_bytes()
assert sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='c10ac57f988a439144e21898bd2b33ece0838a9b'
spec=importlib.util.spec_from_file_location('atomic',path)
a=importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)
p=(-1,0,0,0,0)
I=range(3)
X=range(4)
def rows(s):
    return tuple((0,)+tuple(x+1 for x in X if s[x]>>i&1) for i in I)
@cache
def reach(s):
    out={s}
    r=rows(s)
    for i in I:
        for x in r[i][1:]:
            try: z=a.atomic(p,r,i,x)['after']
            except ValueError as err:
                assert str(err)=='same union'
                continue
            t=tuple(sum(1<<j for j in I if y+1 in z[j]) for y in X)
            assert sum(m.bit_count() for m in t)==sum(m.bit_count() for m in s)-1
            out.update(reach(t))
    return out
actions=[(tuple(sum(1<<pi[i] for i in I if m>>i&1) for m in range(8)),px)
         for pi in permutations(I) for px in permutations(X)]
def act(s,g):
    m,px=g
    return tuple(m[s[x]] for x in px)
def rules(s):
    r=list(map(set,rows(s)))
    return tuple(tuple(sum(1<<i for i in I if x+1 in r[i] and
        not any(x+1 in r[j] and (r[i]<r[j] if small else r[i]>r[j]) for j in I))
        for x in X) for small in (True,False))
states=list(product(range(1,8),repeat=4))
policies={s:rules(s) for s in states}
counts=Counter()
total=compete=unsafe=0
for s in states:
    ends=set(product(*[[v for v in range(1,8) if v&m==v] for m in s]))
    assert ends==reach(s)
    total+=len(ends)
    group=[g for g in actions if act(s,g)==s]
    fixed={t for t in ends if all(act(t,g)==t for g in group)}
    for t in fixed-{s}:
        dual=tuple(m^v if m!=v else m for m,v in zip(s,t))
        assert dual in fixed-{s,t}
    counts[len(fixed)-1]+=1
    left,right=policies[s]
    assert left in fixed and right in fixed
    assert (left==s)==(right==s)
    assert (left!=right)==(left!=s)
    compete+=left!=right
    for g in actions:
        assert policies[act(s,g)]==(act(left,g),act(right,g))
    naive=tuple(m if m.bit_count()==1 else 0 for m in s)
    assert (naive in ends)==(len(ends)==1)
    unsafe+=naive not in ends
assert counts[1]==0 and total==19**4
print('states',len(states),'endpoints including idle',total)
print('no nonidle fixed endpoint',counts[0],'unique',counts[1],'multiple',len(states)-counts[0])
print('inclusion rules disagree',compete,'naive unsafe',unsafe)
print('nonidle fixed endpoint counts -> states',sorted(counts.items()))
