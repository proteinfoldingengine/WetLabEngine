"""Search over multi-source legal withdrawal histories (PR169 rules) for pairs (A,B) whose E1 lift satisfies full
Knill-Laflamme for erasure of every single chart and every pair of charts. Read-only; writes JSON + log here.
Legal edit (src/pr169_replay.py L45 'assert union(start)==FULL', L92-94 withdrawal only while other holders remain;
src/pr169_RESULT.md L32): a chart withdraws one copy of a leaf it holds; every leaf keeps >=1 holder."""
import json, sys, time, runpy, cmath
from itertools import product, combinations
from collections import Counter, defaultdict
t0=time.time(); CAP=float(sys.argv[1]) if len(sys.argv)>1 else 2400
def log(*a): print(f'[{time.time()-t0:7.1f}s]',*a,file=sys.stderr,flush=True)
V=runpy.run_path('src/pr169_verify.py'); SHAPE=V['SHAPE']; point=V['point']
params=list(product((False,True),(-1,1),(-1,1),range(11),range(11)))
col=[frozenset(point(tx+sx*(y if sw else x),ty+sy*(x if sw else y)) for x,y in SHAPE) for sw,sx,sy,tx,ty in params]
N=121; G=list(product(range(11),range(11)))
def tchart(i,g): return point(i%11+g[0], i//11+g[1])
def tset(s,g): return frozenset(tchart(p,g) for p in s)
BASE=Counter(col); assert set(BASE.values())=={2} and len(BASE)==484
mv=json.load(open('minimal_vectors.json'))
rel=[frozenset(t) for t in mv['relevant_types']]
VEC=[([rel[i] for i in pos],[rel[i] for i in neg]) for pos,neg in mv['directed_minimal_vectors']]
# PR169's own difference (leaves 41,217,278,454 vs 91,157,338,404) as types at source 0
PR169=([col[a-1] for a in (41,217,278,454)],[col[a-1] for a in (91,157,338,404)])
assert any(set(PR169[0])==set(p) and set(PR169[1])==set(n) for p,n in VEC)
out={'legal_edit_rule':'replay.py L45,L92-94; RESULT.md L32','types':484,'min_symdiff_between_types':8}

def build(withdrawals):
    """withdrawals: list of (source chart s, type tau). Returns (Counter world, families, ok)."""
    W=Counter(BASE); fam=defaultdict(Counter)
    for s,tau in withdrawals:
        assert s in tau
        if W[tau]>=1:
            W[tau]-=1; W[tau-{s}]+=1
        else: return None,None,False   # both copies already edited: outside family (flag)
        fam[tau]  # mark edited family
    W=+W
    for tau in fam:
        for c,m in W.items():
            if c<=tau and len(tau-c)<=3: fam[tau][c]=m
    return W,fam,True
cfg_src=[frozenset()]
def config(sources, vecs):
    cfg_src[0]=frozenset(sources)
    A=[];B=[]
    for s,(pos,neg) in zip(sources,vecs):
        g=(s%11, s//11)
        A+=[(s,tset(t,g)) for t in pos]; B+=[(s,tset(t,g)) for t in neg]
    WA,FA,oka=build(A); WB,FB,okb=build(B)
    if not(oka and okb): return None
    D=Counter(WA); D.subtract(WB); D={c:m for c,m in D.items() if m}
    return WA,WB,FA,FB,D
def fast_kl(cfg,S):
    WA,WB,FA,FB,D=cfg; S=frozenset(S)
    dg=Counter(); cr=Counter()
    for c,m in D.items(): dg[c&S]+=m; cr[c-S]+=m
    if any(dg.values()): return 'fail_diagonal'
    if not any(cr.values()): return 'fail_noncommuting'
    if not (S & cfg_src[0]): return 'pass'   # exact: family columns differ only at source charts, so no mixed class
    prof=[]
    for F in (FA,FB):
        P=Counter(); pair=True
        for tau,fc in F.items():
            grp=defaultdict(Counter)
            for c,m in fc.items(): grp[c-S][c&S]+=m
            for gk,g in grp.items():
                if len(g)>1:
                    if len(g)!=2 or any(v!=1 for v in g.values()): pair=False
                    P[frozenset(g.items())]+=1
        prof.append((P,pair))
    if not(prof[0][1] and prof[1][1]): return 'unresolved'
    return 'pass' if prof[0][0]==prof[1][0] else 'fail_noncommuting'
def canon(S): return min(tuple(sorted(tchart(i,g) for i in S)) for g in G)
def orbit_reps(m):
    return sorted({canon((0,)+rest) for rest in combinations(range(1,N),m-1)})
SINGLES=[(i,) for i in range(N)]; PAIRS=list(combinations(range(N),2)); SP=SINGLES+PAIRS
def run_all(cfg,sets):
    c=Counter(); fails=[]
    for S in sets:
        r=fast_kl(cfg,S); c[r]+=1
        if r!='pass' and len(fails)<12: fails.append((list(S),r))
    return c,fails

# Cross-check fast_kl against the slower full-world criterion on the PR169 single-source case
from kl_criterion import kl_E1
cfg1=config((0,),(PR169,))
chk=all(fast_kl(cfg1,S)==kl_E1(cfg1[0],cfg1[1],S) for S in SP[:400]+[(0,j) for j in range(1,N)])
out['fast_vs_full_criterion_agree_on_520_sets']=chk; log('cross-check',chk)

res={}
for m in (1,2,3):
    reps=orbit_reps(m); log('m',m,'orbits',len(reps))
    agg=Counter(); per=[]; skipped=0; done=0; minpass=None
    for src in reps:
        if time.time()-t0>CAP: log('CAP reached'); break
        cfg=config(src,[PR169]*m)
        if cfg is None: skipped+=1; continue
        c,f=run_all(cfg,SP); agg.update(c); done+=1
        allpass=(c['pass']==len(SP))
        per.append(dict(sources=list(src),all_singles_pairs_pass=allpass,counts=dict(c),first_fails=f[:4]))
        if done%100==0: log('m',m,'done',done,dict(agg))
    res[f'm={m}']=dict(orbits=len(reps),configs_checked=done,configs_skipped_interaction=skipped,
        configs_all_pass=sum(p['all_singles_pairs_pass'] for p in per),aggregate=dict(agg),
        examples=per[:3])
    log('m',m,'summary',res[f'm={m}']['configs_all_pass'],'/',done)
out['PR169_vector_at_every_source']=res

# Vector variety: all 8^3 directed-vector combinations on the first 40 m=3 orbits, sets touching a source
reps3=orbit_reps(3)[:40]; vv=Counter(); nconf=0; nall=0; skip=0
for src in reps3:
    sets=[S for S in SP if set(S)&set(src)]
    for combo in product(range(8),repeat=3):
        if time.time()-t0>CAP: break
        cfg=config(src,[VEC[k] for k in combo])
        if cfg is None: skip+=1; continue
        c,_=run_all(cfg,sets); vv.update(c); nconf+=1; nall+=(c['pass']==len(sets))
    log('variety orbit',src,nconf,nall)
out['vector_variety_first40_orbits_m3']=dict(configs=nconf,all_pass=nall,skipped_interaction=skip,
    sets_per_config='all singles/pairs meeting a source (360); others pass by Theorem T1',aggregate=dict(vv))

# Triples on three representative m=3 configs
TR=list(combinations(range(N),3)); trip={}
for src in [reps3[0], orbit_reps(3)[len(orbit_reps(3))//2], orbit_reps(3)[-1]]:
    if time.time()-t0>CAP: break
    cfg=config(src,[PR169]*3); c,f=run_all(cfg,TR)
    trip[str(list(src))]=dict(counts=dict(c),examples=f[:6]); log('triples',src,dict(c))
out['triples_representative_m3']=trip

# Classical momentum (translation cross-correlation) readout: Fourier non-vanishing of every oriented shape
shapes=[col[b*121] for b in range(8)]  # translation 0 of each orientation block
mn=min(abs(sum(cmath.exp(2j*cmath.pi*((p%11)*a+(p//11)*b)/11) for a,b in ((q%11,q//11) for q in sh))) for sh in shapes for p in range(N))
out['min_abs_shape_fourier_coefficient_over_8_orientations_121_momenta']=mn
out['runtime_s']=round(time.time()-t0,1)
print(json.dumps(out,indent=1,default=str))
