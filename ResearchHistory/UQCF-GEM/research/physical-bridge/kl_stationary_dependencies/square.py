"""All-source replay and stationary Boolean constraints, standard library only."""
from pathlib import Path
from hashlib import sha1
from itertools import product
from collections import Counter
import runpy,io,contextlib
if not __debug__: raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
old=root/'kl_stationarity/audit.py'
def blob(f):
    r=f.read_bytes()
    return sha1(b'blob '+str(len(r)).encode()+b'\0'+r).hexdigest()
assert blob(old)=='81a00b4be900f66e04b6fb957ff3195014a2e5cf'
b=io.StringIO()
with contextlib.redirect_stdout(b):
    z=runpy.run_path(str(old))
assert b.getvalue().encode()==old.with_suffix('.txt').read_bytes()
a,cases,show,edits,child=[z[x] for x in ('a','cases','show','edits','child')]
op=a['atomic']
def build(p,r,x,k):
    i,v=x['index'],x['leaf']
    par=p[v]
    assert x['trigger'] and k!=i and v in r[k]
    add={j for j in r[i] if j and p[j]==par and j not in r[k]}
    assert add
    def rich(E):
        return r[:k]+(tuple(sorted(set(r[k])|set(E))),)+r[k+1:]
    # Inclusion minimal witness. Ordering used only for reporting one example.
    assert not op(p,rich(add),i,v)['trigger']
    for w in sorted(add):
        if not op(p,rich(add-{w}),i,v)['trigger']:
            add.remove(w)
    assert add
    t=rich(add)
    assert a['h'](p,t)==x['h_before']
    first=op(p,t,i,v)
    assert first['tau_before']==first['tau_after']==x['tau_before']
    for w in sorted(add):
        other=op(p,t,k,w)
        both=op(p,child(first),k,w)
        reverse=op(p,child(other),i,v)
        assert first['parent']==other['parent']==par
        assert child(both)==child(reverse)
        assert [u['trigger'] for u in (first,other,both,reverse)]==[False,False,True,True]
        assert [u['delta_h'] for u in (first,other,both,reverse)]==[0,0,x['delta_h'],x['delta_h']]
        assert (child(other)==r)==(len(add)==1)
    return len(add),k,tuple(sorted(add)),t
def witnesses(p,r,x):
    return [build(p,r,x,k) for k,y in enumerate(r) if k!=x['index'] and x['leaf'] in y]
C=Counter()
size=Counter()
for _,p in a['shapes'](5):
    for r in a['covers'](p):
        for x in edits(p,r):
            C['moves']+=1
            if not x['trigger']:continue
            C['triggers']+=1
            C['raise']+=x['delta_h']
            w=witnesses(p,r,x)
            C['alternative holders']+=len(w)
            size[min(w)[0]]+=1
print('Pinned audit reproduced. Counts:',sorted(C.items()))
print('Witness sizes using the specified reduction order:',sorted(size.items()))
print('ID | original row,vertex | witness row | added siblings | expanded chart | pivot')
detail=Counter()
for j,(p,r,m) in enumerate(cases,1):
    for x in m:
        n,k,add,t=min(witnesses(p,r,x))
        assert len(set(t))==len(t)
        assert t[x['index']]==r[x['index']]
        assert all(not e['delta_h'] for e in edits(p,t))
        # Check minimum number of added vertices in a single other row,
        # retaining the same old h and old parent cover and distinct rows.
        for u,row in enumerate(r):
            if u==x['index']:continue
            for y in a['legal'](p):
                if y in r or not set(row)<set(y) or len(y)-len(row)>=n:continue
                d=op(p,r[:u]+(y,)+r[u+1:],x['index'],x['leaf'])
                assert d['trigger'] or d['h_before']!=x['h_before'] or d['tau_before']!=x['tau_before']
        detail[n]+=1
        print('%02d'%j,(x['index'],x['leaf']),k,add,show(t),add[0])
assert detail=={1:20,2:2}
print('20 charts, 22 moves. Minimum added sibling counts:',sorted(detail.items()))
print('PASS')
