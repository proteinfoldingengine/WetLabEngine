"""Exploratory event-likelihood audit, frozen by 7d2098b67bee7f18ccfb17d6ff71e3421e6d8b1a."""
from fractions import Fraction as F
from itertools import product, combinations
from pathlib import Path
import hashlib,json
import numpy as np
P=Path(__file__).resolve().parent
raw=(P/'weak_ray.py').read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='1fb8d150a2e1373a094346dcceb8886e7b37ae65'
import weak_ray as stock
TOL=1e-10
ETAS=(F(1,4),F(1,2),F(3,4))
counts=dict(words=0,events=0,sequential_calls=0,kraus_word_products=0,groups=0,multilast_groups=0,last_pair_checks=0,different_alpha_pairs=0,equal_alpha_pairs=0,fresh_action_comparisons=0,general_cases=0,inverse_reconstructions=0,future_word_checks=0,quadrature_branch_calls=0,focus_frame_checks=0)
resid=0.
def check(a,b):
    global resid
    z=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
    resid=max(resid,z);assert z<TOL,z

def coeff(d,e):return 1+(d-1)*e,1-e
def from_z(d,e,z):
    A,B=coeff(d,e);return A*(z-B)/((A-B)*z)
def tail(d,e,alpha):return F(d-1,d)**(d-1)*(1+e*(alpha-F(1,d)))

def exact(d,e,prior,w):
    A,B=coeff(d,e);r=A/B
    c=[w.count(i) for i in range(d)]
    v=[prior[i]*r**c[i] for i in range(d)];s=sum(v)
    state=[x/s for x in v]
    c[w[-1]]-=1
    prev=sum(prior[i]*r**c[i] for i in range(d))
    return B**len(w)*s,state,B*s/prev

def stockword(rho,qs,e,w):
    state=rho.copy();weight=1.;K=np.eye(len(rho),dtype=complex)
    for i in w:
        z,state=stock.branch_update(state,qs[i],float(e));weight*=z;K=stock.kraus(qs[i],float(e))@K;counts['events']+=1
        check(z,float(z));check(np.trace(qs[i]@state).real,float(from_z(len(rho),float(e),z)))
    counts['kraus_word_products']+=1
    sw,ss=stock.sequential_update(rho,[qs[i] for i in w],float(e));counts['sequential_calls']+=1
    check(weight,sw);check(state,ss)
    return weight,state,K,z

rows=[];groups=[];focus=[]
for d,e,inp in product(range(2,5),ETAS,('uniform','linear')):
    prior=[F(1,d)]*d if inp=='uniform' else [F(i+1,d*(d+1)//2) for i in range(d)]
    rho=np.diag(list(map(float,prior)));qs=[stock.projector(v) for v in np.eye(d)]
    next_q=stock.projector(np.ones(d));by={}
    for n in range(1,5):
        for w in product(range(d),repeat=n):
            weight,state,K,z=stockword(rho,qs,e,w)
            ew,ev,ez=exact(d,e,prior,w)
            check(weight,float(ew));check(state,np.diag(list(map(float,ev))));check(z,float(ez));check(from_z(d,float(e),z),float(ev[w[-1]]))
            counts['words']+=1
            key=tuple(w.count(i) for i in range(d))
            group=by.setdefault(key,{})
            record=(weight,state,K,z,ew,ev,ez,w)
            if group:
                first=next(iter(group.values()));check(weight,first[0]);check(state,first[1]);check(K,first[2])
            if w[-1] in group:check(z,group[w[-1]][3])
            else:group[w[-1]]=record
            rows.append([d,str(e),inp,''.join(map(str,w)),str(ew),[str(x) for x in ev],str(ez),z])
    for key,group in sorted(by.items()):
        counts['groups']+=1
        if len(group)>1:counts['multilast_groups']+=1
        for i,j in combinations(sorted(group),2):
            x,y=group[i],group[j];ax,ay=x[5][i],y[5][j];zx,zy=x[6],y[6];A,B=coeff(d,e);h=F(d-1,d)**(d-1)
            assert (zx==zy)==(ax==ay)
            tv=abs(tail(d,e,ax)-tail(d,e,ay));assert tv==h*A*B/d*abs(1/zx-1/zy)
            counts['last_pair_checks']+=1;counts['different_alpha_pairs' if ax!=ay else 'equal_alpha_pairs']+=1
            p,u=stock.branch_update(x[1],next_q,float(e));q,v=stock.branch_update(y[1],next_q,float(e));counts['fresh_action_comparisons']+=1;check(p,q);check(u,v)
            groups.append([d,str(e),inp,key,i,j,str(zx),str(zy),str(tv)])

def comp(r):
    b=[]
    for v in np.eye(len(r),dtype=complex):
        v=v-r*np.vdot(r,v)
        for q in b:v-=q*np.vdot(q,v)
        n=np.linalg.norm(v)
        if n>1e-10:b.append(v/n)
    assert len(b)==len(r)-1
    return b

def slice_rays(r,t):
    for v in comp(r):
        for s in (-1,1):yield np.sqrt(t)*r+s*np.sqrt(1-t)*v

def predict(d,e,a,ts):
    p,q=a,1-a;A,B=coeff(d,e)
    for t in ts:
        u=t*p+(1-t)*q/(d-1);p,q=A*u,B*(p+q-u)
    return p+q,p/(p+q)

def backwards(d,e,a,ts,terminal):
    A,B=coeff(d,e);x,y=terminal
    for t in reversed(ts):
        s=(1-t)/(d-1);x,y=t*A*x+(1-t)*B*y,s*A*x+(1-s)*B*y
    return a*x+(1-a)*y

def future(d,e,sigma,r,a):
    data=[]
    for t in (.2,.8):
        p=m=0.;sub={u:[0.,0.] for u in (.25,.75)}
        for r1 in slice_rays(r,t):
            Q=stock.projector(r1);z,s1=stock.branch_update(sigma,Q,e);counts['quadrature_branch_calls']+=1
            w=z/(2*(d-1));p+=w;m+=w*np.trace(Q@s1).real
            for u in sub:
                for r2 in slice_rays(r1,u):
                    Q2=stock.projector(r2);z2,s2=stock.branch_update(s1,Q2,e);counts['quadrature_branch_calls']+=1
                    w2=w*z2/(2*(d-1));sub[u][0]+=w2;sub[u][1]+=w2*np.trace(Q2@s2).real
        for ts,den,pm in [((t,),p,m)]+[((t,u),x,y) for u,(x,y) in sub.items()]:
            b,c=predict(d,e,a,ts);check(b,den);check(c,pm/den);check(b,backwards(d,e,a,ts,(1.,1.)));check(pm,backwards(d,e,a,ts,(1.,0.)));counts['future_word_checks']+=1
            data.append([ts,den,pm/den])
    return data

rng=np.random.default_rng(328331);general=[]
for d,e,k in product(range(2,6),ETAS,range(8)):
    X=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));rho=X@X.conj().T;rho/=np.trace(rho)
    r=rng.normal(size=d)+1j*rng.normal(size=d);r/=np.linalg.norm(r);R=stock.projector(r)
    z,sigma=stock.branch_update(rho,R,float(e));a=from_z(d,float(e),z);check(a,np.trace(R@sigma).real);counts['general_cases']+=1
    inverse=[]
    for q in (r,comp(r)[0]):
        Q=stock.projector(q);K=stock.kraus(Q,float(e));J=np.linalg.inv(K);pre=J@sigma@J;norm=np.trace(pre).real;pre/=norm
        assert np.linalg.eigvalsh(pre).min()>-TOL
        zz,ss=stock.branch_update(pre,Q,float(e));counts['inverse_reconstructions']+=1;check(ss,sigma);check(zz,1/norm);check(from_z(d,float(e),zz),np.trace(Q@sigma).real)
        inverse.append([zz,float(np.trace(Q@sigma).real)])
    general.append([d,str(e),k,z,a,inverse,future(d,float(e),sigma,r,a)])

U=np.diag(np.exp(1j*np.array([.2,.7,1.1])))@ (np.fft.fft(np.eye(3))/np.sqrt(3))
for frame in (np.eye(3),U):
    qs=[stock.projector(frame[:,j]) for j in range(3)];rho=np.eye(3)/3
    results=[]
    for w in ((0,0,1),(0,1,0)):
        weight,state,K,z=stockword(rho,qs,F(1,2),w)
        ew,ev,ez=exact(3,F(1,2),[F(1,3)]*3,w);check(weight,float(ew));check(z,float(ez));check(state,frame@np.diag(list(map(float,ev)))@frame.conj().T)
        t=tail(3,F(1,2),ev[w[-1]]);results.append((weight,state,K,z));focus.append(dict(word=''.join(map(str,w)),frame='identity' if frame is not U else 'complex',weight=str(ew),last_density=str(ez),alpha=str(ev[w[-1]]),tail=str(t),future=future(3,.5,state,frame[:,w[-1]],float(ev[w[-1]]))))
    x,y=results;check(x[0],y[0]);check(x[1],y[1]);check(x[2],y[2]);assert abs(x[3]-y[3])>.5;counts['focus_frame_checks']+=1

result=dict(status='PASS',scope_commit='7d2098b67bee7f18ccfb17d6ff71e3421e6d8b1a',source_blob='1fb8d150a2e1373a094346dcceb8886e7b37ae65',counts=counts,maximum_residual=resid,focus=focus,rows=rows,groups=groups,general=general,native_bridge_status='NOT_DERIVED',external_review=False,github_execution=False)
raw=(json.dumps(result,sort_keys=True,separators=(',',':'))+'\n').encode();(P/'result.json').write_bytes(raw)
summary={k:v for k,v in result.items() if k not in ('rows','groups','general','focus')};summary['focus']=[{k:v for k,v in x.items() if k!='future'} for x in focus];summary['focus_gap']='8/63';summary['result_bytes']=len(raw);summary['result_sha256']=hashlib.sha256(raw).hexdigest();summary['result_git_blob']=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
(P/'summary.json').write_text(json.dumps(summary,indent=2,sort_keys=True)+'\n');print(json.dumps(summary,indent=2,sort_keys=True))
