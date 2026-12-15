"""PR169 histories A,B lifted to quantum codewords three ways; full KL erasure test on all single charts,
all 7,260 pairs and all 287,980 triples.
 E0 labeled basis lift: |A>,|B> = incidence basis states (classical embedding).
 E1 unlabeled lift: superpose all leaf relabelings (coherent version of the overlap-count view S3); counted via
    lemmas L1-L3 (validated by brute force in lemma_validation.py).
 E2 Z11xZ11 momentum lift: |X_k> = (1/11) sum_g chi_k(g) |T_g X>, T_g = the atlas's own translation symmetry."""
from itertools import product, combinations
from collections import Counter, defaultdict
import numpy as np, json, cmath

SHAPE=((0,0),(0,1),(0,2),(0,9),(0,10),(1,0),(1,1),(1,10),(2,0),(2,8),
       (3,7),(3,9),(4,8),(7,3),(7,8),(8,2),(8,4),(8,7),(8,9),(9,0),
       (9,3),(9,8),(10,0),(10,1),(10,10))
def point(x,y): return x%11+11*(y%11)
params=list(product((False,True),(-1,1),(-1,1),range(11),range(11)))
col=[frozenset(point(tx+sx*(y if sw else x),ty+sy*(x if sw else y)) for x,y in SHAPE) for sw,sx,sy,tx,ty in params]
N=121; L=968
A_rel,B_rel=[41,217,278,454],[91,157,338,404]
def rows_of(H): return tuple(frozenset(v for v,h in enumerate(H) if i in h) for i in range(N))
def world(rel):
    H=[set(h) for h in col]
    for a in rel: H[a-1].discard(0)
    return [frozenset(h) for h in H]
H0=col; HA,HB=world(A_rel),world(B_rel)
W0,WA,WB=rows_of(H0),rows_of(HA),rows_of(HB)
out={}

# ---- Symmetry: translation g acts on charts (x,y)->(x+gx,y+gy) and on leaves (o,tx,ty)->(o,tx+gx,ty+gy)
def tchart(i,g): return point(i%11+g[0], i//11+g[1])
def tleaf(v,g):
    b,r=divmod(v,121); tx,ty=divmod(r,11); return b*121+((tx+g[0])%11)*11+(ty+g[1])%11
G=list(product(range(11),range(11)))
sym_ok=all(frozenset(tchart(p,g) for p in col[v])==col[tleaf(v,g)] for g in G for v in range(L))
out['Z11xZ11_symmetry_of_original_atlas_verified']=sym_ok
def translate(W,g):
    new=[None]*N
    for i in range(N): new[tchart(i,g)]=frozenset(tleaf(v,g) for v in W[i])
    return tuple(new)
TA=[translate(WA,g) for g in G]; TB=[translate(WB,g) for g in G]
def diffset(X,Y): return frozenset(i for i in range(N) if X[i]!=Y[i])
out['T_gA_differs_from_original_only_at_chart_g']=all(diffset(TA[n],W0)=={tchart(0,g)} for n,g in enumerate(G))
out['T_gB_differs_from_original_only_at_chart_g']=all(diffset(TB[n],W0)=={tchart(0,g)} for n,g in enumerate(G))
allstates=TA+TB
out['all_242_translated_states_distinct']=len(set(allstates))==242

# ---- unlabeled helpers
def NT(W,T):
    s=W[T[0]]
    for t in T[1:]: s=s&W[t]
    return len(s)
rev=[t for t in combinations(range(N),3) if NT(WA,t)!=NT(WB,t)]
assert len(rev)==544 and all(t[0]==0 for t in rev)
edges=[(j,k) for _,j,k in rev]; deg=Counter(c for e in edges for c in e); eset=set(edges)
def complement_still_reveals(S):  # S not containing 0: a revealing triple {0,j,k} disjoint from S survives
    return any(j not in S and k not in S for j,k in edges)
# mixed classes for S not containing 0: distinct columns whose symmetric difference lies inside S (|S|<=3)
def min_nonzero_symdiff(H, avoid0=True):
    # smallest symmetric difference between distinct columns, among pairs whose difference avoids chart 0
    ds=list(set(H)); m=10**9
    for i in range(len(ds)):
        for j in range(i+1,len(ds)):
            d=ds[i]^ds[j]
            if avoid0 and 0 in d: continue
            m=min(m,len(d))
    return m
out['E1_min_symdiff_between_distinct_columns_avoiding_chart0_A_B']=[min_nonzero_symdiff(HA),min_nonzero_symdiff(HB)]
out['E1_min_symdiff_any_A_B']=[min_nonzero_symdiff(HA,False),min_nonzero_symdiff(HB,False)]
# columns differing only at chart 0 (split twins): symdiff == {0}
def split_pairs(H):
    s=set(H); return sum(1 for h in s if 0 in h and (h-{0}) in s)
out['E1_split_twin_classes_A_B']=[split_pairs(HA),split_pairs(HB)]


import sys, time
def log(*a): print(*a,file=sys.stderr,flush=True)
assert min(out['E1_min_symdiff_between_distinct_columns_avoiding_chart0_A_B'])>=4  # no mixed classes for |S|<=3, 0 not in S
res={'E0_labeled':{},'E1_unlabeled':{}}
adj=defaultdict(set)
for j,k in edges: adj[j].add(k); adj[k].add(j)
E=len(edges)
def uncovered(S):
    cov=sum(deg[c] for c in S)-sum(1 for a,b in combinations(S,2) if b in adj[a])
    return E-cov
for k in (1,2,3):
    tot=0; e0=Counter(); e1=Counter()
    for S in combinations(range(N),k):
        tot+=1
        if 0 in S:
            e0['fail_diagonal']+=1; e1['fail']+=1
            hist_eq=all(NT(WA,T)==NT(WB,T) for r in range(1,k+1) for T in combinations(S,r))
            e1['fail_also_diagonal' if not hist_eq else 'fail_noncommuting_readout_only']+=1
        else:
            e0['pass']+=1
            # S rows identical (only chart 0 differs) -> L1 diag equal; no mixed classes (symdiff>=4) -> L3 rho_S
            # diagonal hence equal; complement keeps a revealing triple -> L2 cross term zero -> KL holds
            if uncovered(S)>0: e1['pass']+=1
            else: e1['UNRESOLVED']+=1
    res['E0_labeled'][f'size_{k}']=dict(total=tot,**e0)
    res['E1_unlabeled'][f'size_{k}']=dict(total=tot,**e1)
    log('E0/E1 size',k,'done')
out['E0_max_deviation']=dict(trace_distance_of_reduced_states=1.0,note='S containing chart 0 sees orthogonal basis states')
out['E1_noncommuting_leak_magnitude']='nonzero (L2, positive amplitudes); exact size at PR169 scale not computed, see twin_analog.out.json'
out['E1_revealing_edge_graph']=dict(edges=E,vertices=len(deg),max_degree=max(deg.values()))

# ---- E2: diff sets via the verified fact that each translated state differs from W0 only at its own chart g
gpos=[tchart(0,g) for g in G]*2
for p in range(242):  # rows at own chart differ between the A- and B-translate at same g
    pass
assert all(TA[n][gpos[n]]!=TB[n][gpos[n]] for n in range(121))
def dset(p,q):
    if p==q: return frozenset()
    gp,gq=gpos[p],gpos[q]
    return frozenset({gp}) if gp==gq else frozenset({gp,gq})
bydiff=defaultdict(list)
for p in range(242):
    for q in range(242): bydiff[dset(p,q)].append((p,q))
def e2_check(S,kvec):
    amp=np.array([cmath.exp(2j*cmath.pi*(kvec[0]*g[0]+kvec[1]*g[1])/11)/11 for g in G]*2)
    keys={}
    def key(p):
        kk=tuple(allstates[p][i] for i in S); return keys.setdefault(kk,len(keys))
    terms=[]
    for r in range(0,len(S)+1):
        for sub in combinations(S,r): terms+=bydiff.get(frozenset(sub),[])
    for p,q in terms: key(p); key(q)
    d=len(keys); R={(a,b):np.zeros((d,d),complex) for a in (0,1) for b in (0,1)}
    for p,q in terms: R[(p//121,q//121)][key(p),key(q)]+=amp[p]*np.conj(amp[q])
    tdist=0.5*np.abs(np.linalg.eigvalsh(R[(0,0)]-R[(1,1)])).sum()
    crossn=np.linalg.svd(R[(0,1)],compute_uv=False).sum()
    diagdiff=np.abs(np.diag(R[(0,0)]-R[(1,1)])).max()
    return float(tdist),float(crossn),bool(diagdiff>1e-12)
# Translation covariance: T_h|X_k> = phase*|X_k> with the SAME phase for X=A,B, so KL data of S and S+h coincide.
def canon(S):
    return min(tuple(sorted(tchart(i,g) for i in S)) for g in G)
import random; random.seed(7)
cov_ok=True
for _ in range(20):
    S=tuple(sorted(random.sample(range(N),random.choice([1,2,3])))); g=random.choice(G)
    S2=tuple(sorted(tchart(i,g) for i in S))
    for kv in [(0,0),(2,7)]:
        a,b=e2_check(S,kv),e2_check(S2,kv); cov_ok&=all(abs(x-y)<1e-9 for x,y in zip(a[:2],b[:2])) and a[2]==b[2]
out['E2_translation_covariance_checked_on_20_random_sets']=cov_ok
e2={}
for kvec in [(0,0),(1,0),(2,7)]:
    kres={}
    for k in (1,2,3):
        orbit=Counter(canon(S) for S in combinations(range(N),k))
        fails=0; diagf=0; mx=0; mn=9; cmx=0; tot=0; exact=True
        for S,mult in orbit.items():
            t,c,dg=e2_check(S,kvec); tot+=mult
            if t>1e-12 or c>1e-12: fails+=mult
            diagf+=mult*dg; mx=max(mx,t); mn=min(mn,t); cmx=max(cmx,c)
            exact &= abs(t-k/121)<1e-9 and abs(c-k/121)<1e-9
        kres[f'size_{k}']=dict(total=tot,translation_orbits_computed=len(orbit),kl_fail=fails,diagonal_readout_fail=diagf,
                               trace_distance_min=round(mn,12),trace_distance_max=round(mx,12),
                               cross_trace_norm_max=round(cmx,12),all_equal_to_size_over_121=exact)
        log('E2',kvec,k,kres[f'size_{k}'])
    e2[f'k={kvec}']=kres
res['E2_Z11xZ11_momentum']=e2
out['results']=res
print(json.dumps(out,indent=1))
