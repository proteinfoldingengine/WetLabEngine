"""Conditional unknown-ray reference capacity, frozen scope 55e598f36ef02c54739f944065d14666e205919d."""
from fractions import Fraction as F
from itertools import product, permutations
from functools import lru_cache
from pathlib import Path
import hashlib, json
import numpy as np
P=Path(__file__).resolve().parent
raw=(P/'weak_ray.py').read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='1fb8d150a2e1373a094346dcceb8886e7b37ae65'
import weak_ray as stock
TOL=1e-10
counts=dict(exact_grid=0,threshold_checks=0,normalization_checks=0,negative_full_interior=0,negative_tail=0,admitted_tail=0,admitted_full=0,matrix_cases=0,symmetry_expectations=0,tail_matrix_checks=0,full_matrix_checks=0,negative_matrix_checks=0,stock_branches=0,covariance_checks=0,mixed_grid=0,mixed_stock_cases=0)
resid=0.
def check(a,b):
    global resid
    v=float(np.max(np.abs(np.asarray(a)-np.asarray(b))));resid=max(resid,v);assert v<TOL,v

def tail(d,e,a):return F(d-1,d)**(d-1)*(1+e*(a-F(1,d)))
def dens(d,e,a,t):return 1-e+d*e*(t*a+(1-t)*(1-a)/(d-1))
def ev(p0,p1,m):return p1,((m+1)*p0-p1)/m

def exact(d,m,e):
    p,q=ev(tail(d,e,0),tail(d,e,1),m)
    f0=ev(dens(d,e,0,F(0)),dens(d,e,1,F(0)),m)
    f1=ev(dens(d,e,0,F(1)),dens(d,e,1,F(1)),m)
    tb=0<=p<=1 and 0<=q<=1;fb=min(*f0,*f1)>=0
    assert tb==(e<=F(d*m,d+m));assert fb==(e<=F(m,m+d))
    for x,y in zip(f0,f1):assert (1-F(1,d))*x+F(1,d)*y==1
    counts['normalization_checks']+=2
    if not fb:
        assert f0[1]>0 and f1[1]<0
        root=f0[1]/(f0[1]-f1[1]);t=(1+root)/2
        assert 0<t<1 and ev(dens(d,e,0,t),dens(d,e,1,t),m)[1]<0
        counts['negative_full_interior']+=1
    if not tb:assert q<0;counts['negative_tail']+=1
    return tb,fb

for d,m,e in product(range(2,9),range(1,9),(F(0),F(1,10),F(1,4),F(1,2),F(3,4),F(9,10),F(1))):
    tb,fb=exact(d,m,e);counts['exact_grid']+=1;counts['admitted_tail']+=tb;counts['admitted_full']+=fb
for d,m in product(range(2,9),range(1,9)):
    for threshold in (F(d*m,d+m),F(m,m+d)):
        for e in (threshold-F(1,10000),threshold,threshold+F(1,10000)):
            if 0<=e<=1:exact(d,m,e);counts['threshold_checks']+=1

@lru_cache(None)
def sym(d,n):
    N=d**n;basis=np.arange(N).reshape((d,)*n);out=np.zeros((N,N))
    for p in permutations(range(n)):out[np.arange(N),basis.transpose(p).reshape(-1)]+=1
    out/=len(list(permutations(range(n))))
    check(out@out,out);check(out.T,out)
    return out

def tensor(r,m,s):
    out=np.array([[1]],complex)
    for _ in range(m):out=np.kron(out,r)
    return np.kron(out,s)

def comp(r):
    b=[]
    for x in np.eye(len(r),dtype=complex):
        v=x-r*np.vdot(r,x)
        for u in b:v-=u*np.vdot(u,v)
        n=np.linalg.norm(v)
        if n>1e-10:b.append(v/n)
    assert len(b)==len(r)-1
    return b

def stock_slice(r,s,e,t):
    v=0.
    for q in comp(r):
        for sign in (-1,1):
            Q=stock.projector(np.sqrt(t)*r+sign*np.sqrt(1-t)*q)
            z,_=stock.branch_update(s,Q,float(e));counts['stock_branches']+=1;v+=z
    return v/(2*(len(r)-1))

rng=np.random.default_rng(333331)
def random_case(d):
    r=rng.normal(size=d)+1j*rng.normal(size=d);r/=np.linalg.norm(r)
    x=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));s=x@x.conj().T;s/=np.trace(s)
    return r,s

for d,m,e in product(range(2,5),range(1,4),(F(1,4),F(1,2),F(3,4),F(1))):
    if d**(m+1)>256:continue
    S=sym(d,m+1);I=np.eye(len(S));V=np.kron(sym(d,m),np.eye(d)) if m>1 else I
    W=V-S;check(W@W,W);check(S@W,0)
    tb,fb=exact(d,m,e)
    ep,em=map(float,ev(tail(d,e,0),tail(d,e,1),m))
    E=ep*S+em*W
    for _ in range(4):
        r,s=random_case(d);R=stock.projector(r);a=np.trace(R@s).real;J=tensor(R,m,s)
        ps=np.trace(S@J).real;check(ps,(1+m*a)/(m+1));counts['symmetry_expectations']+=1;counts['matrix_cases']+=1
        if tb:check(np.trace(E@J).real,float(tail(d,float(e),a)));counts['tail_matrix_checks']+=1
        for t in (F(1,10),F(1,3),F(4,5)):
            z=stock_slice(r,s,e,float(t));check(z,float(dens(d,float(e),a,float(t))))
            if fb:
                c,b=map(float,ev(dens(d,e,0,t),dens(d,e,1,t),m))
                check(np.trace((c*S+b*W)@J).real,z);counts['full_matrix_checks']+=1
        # Rejected responses: exhibit an actual vector on the allowed reference-symmetric space.
        if not tb or not fb:
            v=r
            for _ in range(m-1):v=np.kron(v,r)
            v=np.kron(v,comp(r)[0]);v=W@v;v/=np.linalg.norm(v)
            if not tb:check(np.vdot(v,E@v).real,em);assert em<0;counts['negative_matrix_checks']+=1
            if not fb:
                f0=ev(dens(d,e,0,F(0)),dens(d,e,1,F(0)),m)[1];f1=ev(dens(d,e,0,F(1)),dens(d,e,1,F(1)),m)[1]
                t=(1+f0/(f0-f1))/2;c,b=map(float,ev(dens(d,e,0,t),dens(d,e,1,t),m))
                check(np.vdot(v,(c*S+b*W)@v).real,b);assert b<0;counts['negative_matrix_checks']+=1

# One independently prepared depolarized token; exact response conditions.
strengths=(F(1,4),F(1,2),F(3,4),F(1))
for d,s,e in product(range(2,9),strengths,strengths):
    eff=e/s
    p,q=ev(tail(d,eff,0),tail(d,eff,1),1)
    f0=ev(dens(d,eff,0,F(0)),dens(d,eff,1,F(0)),1);f1=ev(dens(d,eff,0,F(1)),dens(d,eff,1,F(1)),1)
    assert (0<=p<=1 and 0<=q<=1)==(eff<=F(d,d+1))
    assert (min(*f0,*f1)>=0)==(eff<=F(1,d+1));counts['mixed_grid']+=1
for d,s,e in product(range(2,5),strengths,strengths):
    r,carrier=random_case(d);R=stock.projector(r);_,token=stock.branch_update(np.eye(d)/d,R,float(s));counts['stock_branches']+=1
    check(token,(1-float(s))*np.eye(d)/d+float(s)*R)
    J=np.kron(token,carrier);S=sym(d,2);a=np.trace(R@carrier).real;f=np.trace(token@carrier).real
    check(np.trace(S@J).real,(1+f)/2)
    ep,em=map(float,ev(tail(d,e/s,0),tail(d,e/s,1),1))
    # Formal effect is physical only in admitted cases.
    check(np.trace((ep*S+em*(np.eye(d*d)-S))@J).real,float(tail(d,float(e),a)));counts['mixed_stock_cases']+=1

# PR333 focus: same carrier, different last event. Check two frames without using z.
d=3;e=F(1,2);carrier=np.diag([16/21,4/21,1/21]);U=np.diag(np.exp(1j*np.array([.2,.7,1.1])))@ (np.fft.fft(np.eye(3))/np.sqrt(3));focus=[]
for frame in (np.eye(d),U):
    s=frame@carrier@frame.conj().T;out=[]
    for i in (1,0):
        R=stock.projector(frame[:,i]);J=np.kron(R,s);S=sym(d,2);ep,em=map(float,ev(tail(d,e,0),tail(d,e,1),1));value=np.trace((ep*S+em*(np.eye(d*d)-S))@J).real
        expected=(F(26,63),F(34,63))[len(out)];check(value,float(expected));out.append(str(expected));counts['covariance_checks']+=1
    focus.append(out)
result=dict(status='PASS',scope_commit='55e598f36ef02c54739f944065d14666e205919d',stock_blob='1fb8d150a2e1373a094346dcceb8886e7b37ae65',counts=counts,max_residual=resid,focus=focus,focus_tail_gap='8/63',qutrit_half_strength_min_tail_copies=1,qutrit_half_strength_min_full_copies=3,native_bridge_status='NOT_DERIVED',external_review=False,github_execution=False)
(P/'result.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n');print(json.dumps(result,sort_keys=True,indent=2))
