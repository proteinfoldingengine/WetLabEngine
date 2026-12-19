"""Run from R27. Assertions must be enabled."""
if not __debug__:
    raise RuntimeError("Use assertions")
import subprocess,sys
from pathlib import Path
from quartet_access import rows,W,P,add,mul,conj,cm,scale,plus,B,combinations
for i in range(3):
    for s in (1,-1):
        R=rows(i,s)
        for (a,b),(r,y) in zip(combinations(range(4),2),[(62,0),(69,3),(59,3),(59,3),(69,3),(62,0)]):
            z=P(0),P(0)
            for u,v in zip(R,W[i]):
                z=plus(z,scale(v,cm(conj(u[a]),u[b])))
            for (lo,hi),n in zip(z,[r,y]):
                assert lo<=n*B<=hi and hi-lo<B//10**20
print("All six row choices enclose reference Gram entries",flush=True)
for f in ("local_access","pair_access","quartet_access"):
    subprocess.run([sys.executable,str(Path(__file__).with_name(f+".py"))],check=True)
print("All checks passed.")
