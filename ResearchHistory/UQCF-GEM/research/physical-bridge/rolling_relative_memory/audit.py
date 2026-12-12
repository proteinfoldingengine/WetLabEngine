"""Unchanged weak-ray branches versus a two-mass forward and Heisenberg backward audit."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import hashlib,json,sys
import numpy as np
ROOT=Path(__file__).resolve().parent
raw=(ROOT/'weak_ray.py').read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='1fb8d150a2e1373a094346dcceb8886e7b37ae65'
import weak_ray as stock
TS=(F(1,5),F(1,2),F(4,5)); ETAS=(F(1,4),F(1,2),F(3,4)); TOL=1e-10

def words(n):
    for k in range(n+1):yield from product(TS,repeat=k)

def start(d,e):return ( (1+(d-1)*e)/d, (d-1)*(1-e)/d )
def forward(d,e,w):
    p,q=start(d,e)
    for t in w:
        u=t*p+(1-t)*q/(d-1)
        p,q=(1+(d-1)*e)*u,(1-e)*(p+q-u)
    return p,q

def reverse(d,e,w,terminal):
    x,y=terminal
    for t in reversed(w):
        A=(1+(d-1)*e)*x; B=(1-e)*y
        s=(1-t)/(d-1)
        x,y=t*A+(1-t)*B,s*A+(1-s)*B
    p,q=start(d,e)
    return p*x+q*y

def mean(d,e,w):
    p,q=forward(d,e,w);return p/(p+q)
def tail(d,e,alpha):return F(d-1,d)**(d-1)*(1+e*(alpha-F(1,d)))
def pack(w):return ','.join(map(str,w))

exact=[];counts={'exact_words':0,'exact_future_ratios':0,'gap_factorizations':0,'neutral_resets':0,'derivative_checks':0}
for d,e in product(range(2,6),ETAS):
    rows=[]
    for w in words(5):
        p,q=forward(d,e,w);z=p+q
        assert z==reverse(d,e,w,(F(1),F(1))) and p==reverse(d,e,w,(F(1),F(0)))
        counts['exact_words']+=1
        a=p/z
        fs=[]
        for t in TS:
            # Direct conditional prediction; independent backwards total ratio.
            u=t*a+(1-t)*(1-a)/(d-1); Z=1-e+d*e*u
            assert Z==reverse(d,e,w+(t,),(F(1),F(1)))/z
            fs.append(str(Z));counts['exact_future_ratios']+=1
        rows.append([pack(w),str(z),str(a),*fs])
    for left,right in product(list(words(2)),repeat=2):
        # T is affine in overlap; integral against normalized Beta equals T(E t).
        joined=reverse(d,e,left+(F(1,d),)+right,(F(1),F(1)))
        assert joined==sum(forward(d,e,left))*sum(forward(d,e,right))
        counts['gap_factorizations']+=1
    for w in words(3):
        assert mean(d,e,w+(F(1,d),))==start(d,e)[0]
        counts['neutral_resets']+=1
    for t in (*TS,F(1,d)):
        for x in (F(0),F(1,5),F(1,2),F(4,5)):
            y=x+F(1,10)
            def f(a):
                u=t*a+(1-t)*(1-a)/(d-1)
                return (1+(d-1)*e)*u/(1-e+d*e*u)
            # Exact finite difference sign and coefficient (fractional linear map).
            den=lambda a:1-e+d*e*(t*a+(1-t)*(1-a)/(d-1))
            assert (f(y)-f(x))*den(x)*den(y)==(1+(d-1)*e)*(1-e)*(d*t-1)*(y-x)/(d-1)
            counts['derivative_checks']+=1
    exact.append({'d':d,'eta':str(e),'rows':rows})

focus=[]
for t in (F(1,5),F(4,5)):
    w=(t,F(3,4));a=mean(3,F(1,2),w)
    focus.append({'word':pack(w),'alpha':str(a),'tail':str(tail(3,F(1,2),a))})
assert focus[0]['tail']!=focus[1]['tail']
focus_gap=abs(F(focus[1]['tail'])-F(focus[0]['tail']))

# Full state trajectories, not the twirled state or two-mass update.
# For each fixed overlap, equally weighted signed orthogonal complement vectors
# have the exact conditional first moment; reverse effects are linear in Q.
def complement(r):
    out=[]
    for e in np.eye(len(r),dtype=complex):
        v=e-r*np.vdot(r,e)
        for u in out:v-=u*np.vdot(u,v)
        norm=np.linalg.norm(v)
        if norm>1e-10:out.append(v/norm)
    assert len(out)==len(r)-1
    return out

def replay(d,e,allowed,U):
    e0=np.eye(d,dtype=complex)[:,0];R=stock.projector(U@e0)
    w,rho=stock.branch_update(np.eye(d)/d,R,float(e));calls=1
    accum={():[w,w*float(np.trace(R@rho).real)]}
    def visit(r,state,weight,prefix):
        nonlocal calls
        if len(prefix)==len(allowed):return
        basis=complement(r)
        for t in allowed[len(prefix)]:
            key=prefix+(t,);v=accum.setdefault(key,[0.,0.])
            for b in basis:
                for s in (-1,1):
                    nxt=np.sqrt(float(t))*r+s*np.sqrt(1-float(t))*b
                    Q=stock.projector(U@nxt)
                    z,updated=stock.branch_update(state,Q,float(e));calls+=1
                    q=weight*z/(2*(d-1))
                    v[0]+=q;v[1]+=q*float(np.trace(Q@updated).real)
                    visit(nxt,updated,q,key)
    visit(e0,rho,w,())
    rows=[];err=0.
    for key,(z,m) in sorted(accum.items(),key=lambda x:(len(x[0]),x[0])):
        p,q=forward(d,e,key);a=p/(p+q)
        residual=max(abs(z-float(p+q)),abs(m/z-float(a)))
        err=max(err,residual)
        assert residual<TOL,(d,str(e),key,z,m/z,p,q)
        rows.append([pack(key),z,m/z])
    return rows,calls,err

replays=[];total_calls=0;maxerr=0.
for d,e in product(range(2,5),ETAS):
    rows,calls,err=replay(d,e,[TS]*3,np.eye(d));total_calls+=calls;maxerr=max(maxerr,err)
    assert len(rows)==40
    replays.append({'d':d,'eta':str(e),'rows':rows,'calls':calls,'residual':err})
U=np.fft.fft(np.eye(3))/np.sqrt(3); U=np.diag(np.exp(1j*np.array([.2,.7,1.1])))@U
focus_replays=[]
for frame in (np.eye(3),U):
    rows,calls,err=replay(3,F(1,2),[(F(1,5),F(4,5)),(F(3,4),)],frame)
    total_calls+=calls;maxerr=max(maxerr,err)
    focus_replays.append({'rows':rows,'calls':calls,'residual':err})
assert all(np.allclose(a[1:],b[1:],atol=TOL,rtol=0) for a,b in zip(focus_replays[0]['rows'],focus_replays[1]['rows']))
summary={'status':'PASS','scope_commit':'f079a518a8d69608bef48606e0be6b48d07c787a','source_git_blob':'1fb8d150a2e1373a094346dcceb8886e7b37ae65','counts':counts,'stock_words':sum(len(x['rows']) for x in replays),'focus_stock_words':sum(len(x['rows']) for x in focus_replays),'stock_branch_calls':total_calls,'max_numeric_residual':maxerr,'focus':focus,'focus_tail_gap':str(focus_gap),'focus_tail_gap_decimal':float(focus_gap),'native_bridge_status':'NOT_DERIVED','external_review':False,'github_execution':False}
result={'summary':summary,'exact':exact,'stock':replays,'focus_replays':focus_replays}
(ROOT/'result.json').write_text(json.dumps(result,sort_keys=True,separators=(',',':'))+'\n')
(ROOT/'summary.json').write_text(json.dumps(summary,indent=2,sort_keys=True)+'\n')
print(json.dumps(summary,indent=2,sort_keys=True))
