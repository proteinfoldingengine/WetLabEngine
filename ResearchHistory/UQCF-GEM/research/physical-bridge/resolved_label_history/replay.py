"""Enumerate actual resolved paths for quiet x under repeated stopped writes."""
import contextlib
import io
import itertools
import json
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"stopped_record_correction"))
with contextlib.redirect_stdout(io.StringIO()):
    import record_correction as src

errors=[]
def check(a,b):
    err=float(np.linalg.norm(np.asarray(a)-b))
    assert err<1e-10,err
    errors.append(err)

rows={}
for n in range(2,8):
    mass=signal=false=0.
    for word in itertools.product((1,3,4),repeat=n):
        y=src.x.copy()
        for tag in word:
            y=src.m.legs[tag]@y
        p=abs(np.vdot(src.z,y))**2
        c=abs(np.vdot(src.x,y))**2
        check(p+c,np.vdot(y,y))
        mass+=p+c
        if len(set(word))==3:
            signal+=p
            false+=c
    check(mass,2.**(1-n))
    check(false,0)
    check(signal,mass*(1-2.**(2-n))/4)
    rows[n]=[mass,signal,false]
full={}
for n in range(2,7):
    paths=[(frozenset(),src.x)]
    for _ in range(n):
        paths=[(seen|{j},k@y) for seen,y in paths for j,k in enumerate(src.m.legs)
               if np.linalg.norm(k@y)>1e-12]
    check(sum(np.vdot(y,y).real for _,y in paths),1)
    good=[y for seen,y in paths if len(seen)>=3]
    prob=sum(np.vdot(y,y).real for y in good)
    check(sum(abs(np.vdot(src.x,y))**2 for y in good),0)
    check(prob,1-2.**(1-n)-sum(4.**(-k) for k in range(1,n))-.25+rows[n][1])
    full[n]=prob
print(json.dumps(dict(occupied_rows=rows,all_outcome_success=full,
    checks=len(errors),max_residual=max(errors)),indent=2))
