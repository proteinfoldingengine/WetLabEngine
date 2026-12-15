from pathlib import Path
from hashlib import sha1
from itertools import product
import importlib.util
path=Path(__file__).resolve().parents[1]/'kl_leaf_access/stock/atomic.py'
raw=path.read_bytes()
assert sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='c10ac57f988a439144e21898bd2b33ece0838a9b'
spec=importlib.util.spec_from_file_location('atomic',path)
a=importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)
def withdrawal(p,s,i,x):
    try:
        return a.atomic(p,s,i,x)
    except ValueError as exc:
        assert str(exc)=='same union'
        return None
def after(d):
    return tuple(map(tuple,d['after']))
def verify(k,records):
    assert len(records)==2**k
    assert len({w for w,t,L in records})==2**k
    assert len({t for w,t,L in records})==1
    assert len({L for w,t,L in records})==2**k
    expected={tuple(2*j+1+b for j,b in enumerate(bits)):
              tuple(2*j+2-b for j,b in enumerate(bits))
              for bits in product((0,1),repeat=k)}
    assert {w:L for w,t,L in records}==expected
def reject(f):
    try: f()
    except AssertionError: return
    raise AssertionError('control passed')
for k in range(1,9):
    p=(-1,)+(0,)*(2*k)
    row=tuple(range(2*k+1))
    records=[]
    for word in product(*[(i,i+1) for i in range(1,2*k,2)]):
        s=(row,row)
        trace=[]
        for x in word:
            d=withdrawal(p,s,0,x)
            s=after(d)
            assert s[1]==row
            trace.append((s[1],tuple(map(len,s)),4*len(set(s[0])^set(s[1])),
                          *(d[z] for z in ('index','tau_before','tau_after','h_before','h_after','delta_h','trigger'))))
        L=tuple(x for x in row[1:] if withdrawal(p,s,1,x))
        records.append((word,tuple(trace),L))
    verify(k,records)
    reject(lambda: verify(k,records[:-1]))
    reject(lambda: verify(k,records[:-1]+records[:1]))
    reject(lambda: verify(k,[(records[0][0],records[0][1],())]+records[1:]))
    print('pairs',k,'words',len(records),'transcripts',len({t for w,t,L in records}),'legal sets',len({L for w,t,L in records}))
p=(-1,)+(0,)*18
init=((0,2,4,5),(0,1,2,3,4,5),(0,1,3,*range(6,11)),(0,2,3,*range(11,19)))
for word in ((1,2),(3,4)):
    s=init
    for x in word: s=after(withdrawal(p,s,1,x))
    legal=[]
    for x in s[2][1:]:
        full=withdrawal(p,s,2,x)
        matches=[]
        for j in (0,1,3):
            pair=withdrawal(p,(s[2],s[j]),0,x)
            if pair:
                assert full and after(pair)==(after(full)[2],s[j])
                matches.append(j)
        assert bool(matches)==bool(full)
        if full: legal.append((x,matches))
    print('word',word,'C legal and witnesses',legal)
p=(-1,0)
s=((0,1),(0,1))
old=withdrawal(p,s,1,1)
assert old and withdrawal(p,s,0,1)
new=after(withdrawal(p,s,0,1))
assert new[1]==s[1] and withdrawal(p,new,1,1) is None
assert set(after(old)[1])|set(new[0])=={0}
print('stale acceptance would lose leaf 1, fresh check rejects')

p=(-1,0,0,0,0)
count=certs=triggers=heights=0
example=None
for masks in product(range(1,8),repeat=4):
    s=tuple((0,)+tuple(x for x,m in enumerate(masks,1) if m&(1<<i)) for i in range(3))
    whole=set()
    embedded=set()
    for i,row in enumerate(s):
        for x in row[1:]:
            full=withdrawal(p,s,i,x)
            if full: whole.add((i,x,after(full)))
            for j in range(3):
                if j==i: continue
                pair=withdrawal(p,(row,s[j]),0,x)
                if not pair: continue
                certs+=1
                z=list(s)
                z[i],z[j]=after(pair)
                embedded.add((i,x,tuple(z)))
                assert full
                if full['trigger']!=pair['trigger']:
                    triggers+=1
                    if example is None: example=(s,i,x,j,full['trigger'],pair['trigger'])
                heights+=any(full[key]!=pair[key] for key in ('h_before','h_after'))
    assert whole==embedded
    count+=len(whole)
assert count==12348
print('transitions',count,'accepting pairs',certs,'trigger differences',triggers,'height differences',heights)
print('first trigger difference (rows,i,x,j,full,pair)',example)

# Post-hoc control from first trigger mismatch, preserve total union.
for middle in ((0,3,4),(0,3)):
    s=((0,1,2,4),middle,(0,4))
    full=withdrawal(p,s,0,4)
    assert full and full['trigger']==(middle==(0,3))
    print('fixed pair, middle',middle,'full trigger',full['trigger'])
