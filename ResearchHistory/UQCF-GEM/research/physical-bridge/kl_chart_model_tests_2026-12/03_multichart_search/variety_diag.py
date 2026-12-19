"""Diagnose the 62 vector-variety failures (of 20,480) found by multichart_search.py: rerun orbits whose log showed failures."""
import sys, json
sys.argv=['x','0']          # CAP irrelevant; we import functions only
src=open('multichart_search.py').read().split("# Cross-check fast_kl")[0]
exec(compile(src,'ms','exec'))
reps3=orbit_reps(3)[:40]; rows=[]
for srcs in reps3[36:40]:
    sets=[S for S in SP if set(S)&set(srcs)]
    for combo in product(range(8),repeat=3):
        cfg=config(srcs,[VEC[k] for k in combo])
        c,f=run_all(cfg,sets)
        if c['pass']!=len(sets): rows.append(dict(sources=list(srcs),vectors=list(combo),counts=dict(c),fails=f[:3]))
json.dump(rows,open('variety_diag.out.json','w'),indent=1)
print(len(rows)); 
for r in rows[:12]: print(r['sources'],r['vectors'],r['counts'],r['fails'][:2])
