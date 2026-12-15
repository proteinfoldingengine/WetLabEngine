"""Labeled Z11xZ11 momentum lift (E2-type) for multi-source PR169 histories; full KL for erasure of all singles and
pairs, on translation-orbit representatives of S. Codewords |X_k> = (1/11) sum_g chi_k(g) |T_g X>, X in {A,B}.
Leaf labels are KEPT (no relabeling superposition). Usage: python labeled_lift.py START STOP CAP_SECONDS OUTFILE"""
import json, sys, time, runpy, cmath, random
from itertools import product, combinations
from collections import Counter, defaultdict
import numpy as np
START,STOP,CAP,OUT=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
MODE=sys.argv[5] if len(sys.argv)>5 else 'pr169'
t0=time.time()
def log(*a): print(f'[{time.time()-t0:6.1f}s]',*a,file=sys.stderr,flush=True)
V=runpy.run_path('src/pr169_verify.py'); SHAPE=V['SHAPE']; point=V['point']
params=list(product((False,True),(-1,1),(-1,1),range(11),range(11)))
col=[frozenset(point(tx+sx*(y if sw else x),ty+sy*(x if sw else y)) for x,y in SHAPE) for sw,sx,sy,tx,ty in params]
N=121; G=list(product(range(11),range(11)))
def tchart(i,g): return point(i%11+g[0], i//11+g[1])
def tleaf(v,g):
    b,r=divmod(v,121); tx,ty=divmod(r,11); return b*121+((tx+g[0])%11)*11+(ty+g[1])%11
gof=lambda c:(c%11,c//11)
# verified in ../kl_noncommuting_readout_2026-12-06: tleaf/tchart is an exact symmetry of the original atlas
mv=json.load(open('minimal_vectors.json')); rel=[frozenset(t) for t in mv['relevant_types']]
first_copy={}
for v,h in enumerate(col): first_copy.setdefault(h,v)
VEC=[([first_copy[rel[i]] for i in pos],[first_copy[rel[i]] for i in neg]) for pos,neg in mv['directed_minimal_vectors']]
PR169=([a-1 for a in (41,217,278,454)],[a-1 for a in (91,157,338,404)])
for side in PR169:
    for v in side: assert 0 in col[v]
def canon(S): return min(tuple(sorted(tchart(i,g) for i in S)) for g in G)
reps3=sorted({canon((0,)+r) for r in combinations(range(1,N),2)}); assert len(reps3)==2380
SREPS=Counter(canon(S) for S in [(i,) for i in range(N)]+list(combinations(range(N),2)))  # 61 reps, mult sum 7381
def states(sources,vecs):
    """list of 242 states: (X, g) -> dict chart -> frozenset(removed leaves) (rows elsewhere = original)."""
    st=[]
    for X in (0,1):
        for g in G:
            d={}
            for s,vec in zip(sources,vecs):
                rem=frozenset(tleaf(tleaf(v,gof(s)),g) for v in vec[X])
                c=tchart(s,g); assert c not in d; d[c]=rem
                for v in rem: assert c in col[v]       # legal: chart holds the leaf; 24 other holders remain
            st.append(d)
    return st
def run_config(sources,vecs,kvecs=((0,0),)):
    st=states(sources,vecs)
    E=[frozenset(d) for d in st]
    # candidate off-diagonal compatible pairs: need |D_pq|<=2, and D_pq contains E_p ^ E_q
    near=[]
    for p in range(242):
        for q in range(242):
            if p!=q and len(E[p]^E[q])<=2:
                D=frozenset(c for c in E[p]|E[q] if st[p].get(c,frozenset())!=st[q].get(c,frozenset()))
                if len(D)<=2: near.append((p,q,D))
    res={}
    for kv in kvecs:
        amp=[cmath.exp(2j*cmath.pi*(kv[0]*g[0]+kv[1]*g[1])/11)/11 for g in G]*2
        agg=Counter(); leaks=Counter(); tmax=0; cmax=0
        for S,mult in SREPS.items():
            Sset=frozenset(S); keys={}
            def key(p): return keys.setdefault(tuple(st[p].get(c,frozenset()) for c in S),len(keys))
            terms=[(p,p) for p in range(242)]+[(p,q) for p,q,D in near if D<=Sset]
            for p,q in terms: key(p); key(q)
            d=len(keys); R={(a,b):np.zeros((d,d),complex) for a in (0,1) for b in (0,1)}
            for p,q in terms: R[(p//121,q//121)][key(p),key(q)]+=amp[p]*np.conj(amp[q])
            td=0.5*np.abs(np.linalg.eigvalsh(R[(0,0)]-R[(1,1)])).sum(); cn=np.linalg.svd(R[(0,1)],compute_uv=False).sum()
            dg=np.abs(np.diag(R[(0,0)]-R[(1,1)])).max()>1e-12
            if td<1e-12 and cn<1e-12: agg['pass']+=mult
            elif dg: agg['fail_diagonal']+=mult
            else: agg['fail_noncommuting_only']+=mult
            leaks[round(td*121)]+=mult; tmax=max(tmax,td); cmax=max(cmax,cn)
        res[str(kv)]=dict(counts=dict(agg),trace_distance_x121_histogram={str(k):v for k,v in sorted(leaks.items())},
                          max_trace_distance=round(tmax,12),max_cross_norm=round(cmax,12),offdiag_compatible_pairs=len(near))
    return res
if MODE=='covariance':
    random.seed(3); ok=True
    for _ in range(12):
        src=random.choice(reps3); st_res=None
        st=states(src,[PR169]*3)
        # compare a random S with its translate using a direct (non-orbit) recomputation
        S=tuple(sorted(random.sample(range(N),random.choice([1,2])))); h=random.choice(G); S2=tuple(sorted(tchart(i,h) for i in S))
        def leak(Sx):
            SREPS_bak=dict(SREPS); SREPS.clear(); SREPS[Sx]=1
            r=run_config(src,[PR169]*3); SREPS.clear(); SREPS.update(SREPS_bak); return r['(0, 0)']
        a,b=leak(S),leak(S2); ok&=(a['counts']==b['counts'] and a['max_trace_distance']==b['max_trace_distance'])
    print(json.dumps(dict(translation_covariance_spotcheck_12=bool(ok)))); sys.exit()
with open(OUT,'a') as f:
    for i in range(START,min(STOP,len(reps3))):
        if time.time()-t0>CAP: log('CAP at',i); break
        src=reps3[i]
        if MODE=='pr169': vecs=[PR169]*3; kv=((0,0),(1,0),(2,7)) if i<20 else ((0,0),)
        else:
            combo=json.loads(MODE); vecs=[VEC[k] for k in combo]; kv=((0,0),)
        r=run_config(src,vecs,kv)
        f.write(json.dumps(dict(index=i,sources=src,mode=MODE,result=r))+'\n'); f.flush()
        if i%100==0: log('done',i,r['(0, 0)']['counts'])
    log('STOP reached at', i)
