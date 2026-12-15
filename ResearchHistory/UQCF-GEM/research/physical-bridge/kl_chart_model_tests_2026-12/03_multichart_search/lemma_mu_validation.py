"""Brute-force validation of kl_criterion.kl_E1 on small worlds WITH twin (duplicate) columns, the PR169 situation."""
import numpy as np, itertools, json, random, sys, time
from collections import Counter
sys.path.insert(0,'.')
from kl_criterion import kl_E1
from kl_checker import kl_partial_trace
def lift(W):
    n,M=W.shape; vecs=set(tuple(W[:,p].reshape(-1)) for p in itertools.permutations(range(M)))
    v=np.zeros(2**(n*M))
    for bits in vecs: v[int(''.join(map(str,bits)),2)]=1
    return v/np.linalg.norm(v)
def world(W): return Counter(frozenset(i for i in range(W.shape[0]) if W[i,m]) for m in range(W.shape[1]))
random.seed(1206); stats=Counter(); t0=time.time(); inst=0
while inst<24 and time.time()-t0<1500:
    n,M=3,4
    base=[]
    for _ in range(2):
        c=[random.randint(0,1) for _ in range(n)]
        if not any(c): c[0]=1
        base+= [c,c]
    Bs=np.array(base).T
    def edit():
        W=Bs.copy()
        for _ in range(random.randint(1,3)):
            i,m=random.randrange(n),random.randrange(M); W[i,m]=0
        return W
    A,B=edit(),edit()
    if world(A)==world(B): continue
    a,b=lift(A),lift(B)
    for k in range(1,n+1):
        for S in itertools.combinations(range(n),k):
            q=[i*M+v for i in S for v in range(M)]
            r=kl_partial_trace([a,b],[2]*(n*M),q)
            pred=kl_E1(world(A),world(B),S)
            if pred=='unresolved': stats['unresolved']+=1; continue
            ok=(pred=='pass')==r['kl_holds']
            if pred.startswith('fail_diag'): ok&=r['diagonal_readout_violation']
            if pred=='fail_noncommuting': ok&=r['noncommuting_only']
            stats['agree' if ok else 'DISAGREE']+=1; stats[pred]+=1
    inst+=1; print(inst, dict(stats), round(time.time()-t0), flush=True)
json.dump(dict(instances=inst, **stats), open('lemma_mu_validation.out.json','w'), indent=1)
