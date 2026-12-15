"""Classical Z11xZ11 momentum readout (translation cross-correlations / cross power spectra) for a pair (s,j):
C[o,o'](g) = #{t : leaf (o,t) in row_s and leaf (o',t+g) in row_j}. Exact non-vanishing argument + a direct check
that the 3-source construction is visible in this readout (as the no-go theorem T3 predicts)."""
import json, runpy
from itertools import product
from collections import Counter
V=runpy.run_path('src/pr169_verify.py'); SHAPE=V['SHAPE']; point=V['point']
params=list(product((False,True),(-1,1),(-1,1),range(11),range(11)))
col=[frozenset(point(tx+sx*(y if sw else x),ty+sy*(x if sw else y)) for x,y in SHAPE) for sw,sx,sy,tx,ty in params]
N=121
def tchart(i,g): return point(i%11+g[0], i//11+g[1])
def tleaf(v,g):
    b,r=divmod(v,121); tx,ty=divmod(r,11); return b*121+((tx+g[0])%11)*11+(ty+g[1])%11
out={}
# Exact: for p != 0 the coefficient sum_{x in shape} w^{p.x} = sum_k c_k w^k vanishes iff all c_k equal (11 prime);
# sum c_k = 25 is not divisible by 11, so no oriented shape has a Fourier zero.
zero=[]
for b in range(8):
    sh=[(q%11,q//11) for q in col[b*121]]
    for p in product(range(11),repeat=2):
        if p==(0,0): continue
        ck=Counter((p[0]*x+p[1]*y)%11 for x,y in sh)
        if len(set(ck.get(k,0) for k in range(11)))==1: zero.append((b,p))
out['oriented_shape_fourier_zeros']=len(zero)
# 3-source construction, sources {0, g1, g2}: rows
def rows_for(sources, leaves0):
    H=[set(h) for h in col]
    for s in sources:
        g=(s%11,s//11)
        for a in leaves0: H[tleaf(a-1,g)].discard(s)
    return [frozenset(v for v,h in enumerate(H) if i in h) for i in range(N)]
src=(0,1,2)
RA=rows_for(src,(41,217,278,454)); RB=rows_for(src,(91,157,338,404))
def C(rows,s,j):
    out=Counter()
    for v in rows[s]:
        b,r=divmod(v,121); tx,ty=divmod(r,11)
        for w in rows[j]:
            b2,r2=divmod(w,121); ux,uy=divmod(r2,11)
            out[(b,b2,(ux-tx)%11,(uy-ty)%11)]+=1
    return out
j=60
out['example_sources']=list(src); out['untouched_chart_j']=j
d={}
for s in src:
    ca,cb=C(RA,s,j),C(RB,s,j); d[s]=sum(1 for k in set(ca)|set(cb) if ca[k]!=cb[k])
out['crosscorr_entries_differing_per_source']=d
out['plain_overlap_counts_equal_per_source']={s:len(RA[s]&RA[j])==len(RB[s]&RB[j]) for s in src}
print(json.dumps(out,indent=1))
