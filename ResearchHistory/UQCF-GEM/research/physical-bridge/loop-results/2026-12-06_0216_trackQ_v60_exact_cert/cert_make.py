"""Producer of exact rational dual certificates for the Qv60 LP (uses HiGHS only to propose duals;
the certificate is accepted only by cert_verify.py in exact Fraction arithmetic)."""
import sys, json, itertools
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
C = itertools.combinations
WIDTHS = [(4,2,1),(3,3,1),(3,2,2),(3,3,2),(4,3,2),(4,3,3),(5,3,2)]

def core_of(sizes):
    groups=[];s=0
    for n in sizes: groups.append(list(range(s,s+n))); s+=n
    core={frozenset(e) for g in groups for e in C(g,3)}
    for j in range(3):
        for e in C(groups[j],2):
            for z in groups[(j+1)%3]: core.add(frozenset((*e,z)))
    return core

def propose(sizes, maxden):
    k=sum(sizes); core=core_of(sizes)
    T=[frozenset(t) for t in C(range(k),3)]; P=list(C(range(k),2)); Q=list(C(range(k),4))
    A=np.array([[1.0 if set(p)<=t else 0.0 for t in T] for p in P])
    b=np.array([sum(1 for t in core if set(p)<=t) for p in P],float)
    Qm=np.array([[1.0 if t<=set(q) else 0.0 for t in T] for q in Q])
    c=np.array([-1.0 if t not in core else 0.0 for t in T])
    r=linprog(c,A_ub=-Qm,b_ub=-np.ones(len(Q)),A_eq=A,b_eq=b,bounds=(0,1),method='highs-ds')
    assert r.status==0
    lam=r.eqlin.marginals; mu=r.ineqlin.marginals; nu=r.upper.marginals
    out=[]
    for sl,sm,sn in itertools.product([1,-1],repeat=3):
        out.append((sl,sm,sn,lam,mu,nu))
    return r,out,P,Q,T

def frac(v,maxden): return Fraction(float(v)).limit_denominator(maxden)

if __name__=="__main__":
    import cert_verify as V
    certs={}
    for s in WIDTHS:
        r,cands,P,Q,T=propose(s,1)
        found=None
        for maxden in (10,100,1000,10000,100000):
            for sl,sm,sn,lam,mu,nu in cands:
                cert={'sizes':list(s),
                      'lambda':{f"{p[0]},{p[1]}":str(sl*frac(v,maxden)) for p,v in zip(P,lam) if frac(v,maxden)!=0},
                      'mu':{",".join(map(str,q)):str(sm*frac(v,maxden)) for q,v in zip(Q,mu) if frac(v,maxden)!=0},
                      'nu':{",".join(map(str,sorted(t))):str(sn*frac(v,maxden)) for t,v in zip(T,nu) if frac(v,maxden)!=0}}
                res=V.check_cert(cert)
                if res['ok']:
                    found=(maxden,sl,sm,sn,cert,res);break
            if found:break
        print(s,'raw_obj',r.fun,'->',('CERT maxden=%d signs=%s bound=%s'%(found[0],found[1:4],found[5]['bound'])) if found else 'NO EXACT CERT FROM ROUNDING',flush=True)
        if found: certs[str(s)]=found[4]
    json.dump(certs,open('exact_certificates.json','w'),indent=1,sort_keys=True)
