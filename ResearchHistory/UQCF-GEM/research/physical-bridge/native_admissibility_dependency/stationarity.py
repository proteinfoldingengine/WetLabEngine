"""Finite audit of proposals and empty histories. Use Python 3.10+, assertions on."""
from collections import Counter
from hashlib import sha1,sha256
from itertools import product,combinations
from pathlib import Path
import importlib.util
import contextlib,io
import numpy as np
path=Path(__file__).resolve().parents[1]/'kl_leaf_access/stock/atomic.py'
data=path.read_bytes()
pin='c10ac57f988a439144e21898bd2b33ece0838a9b'
def checkpin(raw):
    assert sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==pin
checkpin(data)
spec=importlib.util.spec_from_file_location('atomic',path)
a=importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)

def inputs(star):
    if star:
        yield (-1,0,0,0,0),3
    else:
        for n in range(1,6):
            for q in product(*(range(i) for i in range(1,n))):
                for k in range(1,5):
                    yield (-1,)+q,k

def producer(star):
    for p,k in inputs(star):
        views=a.legal(p)
        choices=product(views,repeat=k) if star else combinations(views,k)
        for s in choices:
            if set().union(*s)==set(range(len(p))):
                yield p,s

def independent(star):
    for p,k in inputs(star):
        full=(1<<k)-1
        for other in product(range(1,full+1),repeat=len(p)-1):
            masks=(full,)+other
            if any(masks[j]&~masks[p[j]] for j in range(1,len(p))): continue
            codes=tuple(sum(1<<j for j,h in enumerate(masks) if (h>>i)&1) for i in range(k))
            if not star and any(x>=y for x,y in zip(codes,codes[1:])): continue
            s=tuple(tuple(j for j in range(len(p)) if code&(1<<j)) for code in codes)
            yield (p,s),masks

def expected(p,s,masks):
    ans={}
    for x in range(1,len(p)):
        if masks[x].bit_count()<2: continue
        children=[j for j,v in enumerate(p) if v==x]
        siblings=[j for j,v in enumerate(p) if v==p[x]]
        covers=[m for m in range(1,1<<len(s)) if all(m&masks[j] for j in siblings)]
        tau=min(map(int.bit_count,covers))
        for i in range(len(s)):
            bit=1<<i
            if not masks[x]&bit or any(masks[j]&bit for j in children): continue
            forced=all(m&masks[x]==bit for m in covers if m.bit_count()==tau)
            z=tuple(tuple(v for v in row if (k,v)!=(i,x)) for k,row in enumerate(s))
            ans[i,x]=(z,forced)
    return ans

def actual(p,s):
    empty=a.factor(p,s,s)
    assert empty['steps']==[] and empty['before']==empty['after']==list(map(list,s))
    assert empty['h_before']==empty['h_after']
    assert all(not a.trigger(p,s,s,v) for v in range(len(p)) if v in p)
    ans={}
    for i,row in enumerate(s):
        for x in row[1:]:
            try: rec=a.atomic(p,s,i,x)
            except ValueError as exc:
                assert str(exc) in ('non-leaf','same union')
                continue
            z=tuple(map(tuple,rec['after']))
            assert z!=s and rec['index']==i and rec['leaf']==x
            assert (rec['tau_after']>rec['tau_before'])==rec['trigger']
            ans[i,x]=(z,rec['trigger'])
    return ans

def verify(records,expected):
    assert len(records)==len(expected)==len(dict(records)) and dict(records)==expected
def reject(f):
    try: f()
    except AssertionError: return
    raise AssertionError('control escaped')
def must_progress(available,events):
    assert not available or events

for star in (True,False):
    c=Counter()
    records=[]
    for key in producer(star):
        p,s=key
        options=actual(p,s)
        cert=tuple(sorted(options.items()))
        records.append((key,cert))
        c['states']+=1
        c['empty_allowed']+=1
        c['enabled']+=bool(options)
        c['unique']+=len(options)==1
        c['moves']+=len(options)
        t=sum(v for z,v in options.values())
        c['trigger_moves']+=t
        c['any_trigger']+=bool(t)
        c['unique_and_trigger']+=t==1==len(options)
        c['all_trigger_nonempty']+=bool(t and t==len(options))
        if options: reject(lambda:must_progress(options,[]))
        else: must_progress(options,[])
    check={key:tuple(sorted(expected(*key,m).items())) for key,m in independent(star)}
    verify(records,check)
    reject(lambda:verify(records[:-1],check))
    reject(lambda:verify(records[:-1]+records[:1],check))
    reject(lambda:verify([(records[0][0],('wrong',))]+records[1:],check))
    print('star' if star else 'rooted',dict(sorted(c.items())))
    print('certificate',sha256(repr(sorted(records)).encode()).hexdigest())
reject(lambda:checkpin(data+b' '))
p=(-1,0,0,1)
s=((0,1,2),(0,1,3))
z=((0,2),(0,1,3))
assert actual(p,s)=={(0,1):(z,True)}
assert actual(p,z)=={}
f=a.factor(p,s,z)
assert len(f['steps'])==1 and (f['h_before'],f['h_after'])==(1,2)
print('unique trigger example',s,'same endpoint steps',a.factor(p,s,s)['steps'],'changed',z,'cover',f['h_before'],f['h_after'])
for i,x in [(1,1),(0,2)]:
    try: a.atomic(p,s,i,x)
    except ValueError as exc: assert str(exc)==('non-leaf' if i else 'same union')
    else: raise AssertionError('invalid withdrawal')
p=(-1,0,0,0,0)
s=((0,1,2,3,4),(0,1,2,3),(0,3,4))
m=actual(p,s)
assert len(m)==9 and sum(v for z,v in m.values())==4
assert (1,1) not in actual(p,m[0,1][0]) and (0,1) not in actual(p,m[1,1][0])
print('conflict example',len(m),'choices, 4 trigger, both x withdrawals mutually exclude, zero steps accepted')
with contextlib.redirect_stdout(io.StringIO()):
    import reversible as r
Q=r.inverse
b=r.ket((3,3),0)
y=Q@b
assert r.err(Q.T@Q-r.I)<1e-12 and abs(b@y)<1e-12
for sign in [1,-1]:
    w=(b+sign*y)/r.root
    assert abs(w@w-1)<1e-12 and r.err(Q@w-sign*w)<1e-12
    rho=np.outer(w,w)
    assert r.err(Q@rho@Q.T-rho)<1e-12
    assert abs(sum(t*t for t,(s,e) in zip(w,r.D) if s in r.T)-.5)<1e-12
    assert abs(b@rho@y-sign*.5)<1e-12
    print('reflection eigenvalue',sign,'terminal weight 1/2, ready double weight 1/2, coherence',sign*.5)
for s in r.T:
    assert r.err(Q@r.ket(s,0)-r.ket(s,0))<1e-12
print('ready double maps to orthogonal output, four ready terminal controls fixed')
