"""Prospective deterministic full moving-slab test: ref338 polynomial predicate unchanged."""
from pathlib import Path
import importlib.util
import json, sys
from fractions import Fraction as Q
from time import monotonic
root=Path(__file__).resolve().parent.parent
spec=importlib.util.spec_from_file_location("poly338",root/"polynomial_moving_schur"/"verify.py")
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
from mpmath import iv
from verify import bounded
A,B=Q(7,16),Q(17,32)
DEPTH=12
MAX_ATTEMPTS=192
def emit(kind,**kw):
    print(json.dumps(dict(kind=kind,**kw),sort_keys=True),flush=True)
def row(a,b,key):
    return (a,b,key)
def coverage(rows):
    # independent lattice reconstruction: all finest dyadic subcells exactly once.
    seen=set()
    for a,b,key in rows:
        u=(a-A)/(B-A)*2**DEPTH; v=(b-A)/(B-A)*2**DEPTH
        if u.denominator!=1 or v.denominator!=1 or not 0<=u<v<=2**DEPTH or key is None:return False
        for k in range(int(u),int(v)):
            if k in seen:return False
            seen.add(k)
    return len(seen)==2**DEPTH and m.valid([(a,b) for a,b,k in rows],A,B)
def control(rows):
    assert coverage(rows)
    assert not coverage(rows[1:]) and not coverage(rows+[rows[-1]])
    assert not coverage([(b,a,k) for a,b,k in rows])
    a,b,k=rows[0]
    assert not coverage([(a,(a+b)/2,k)]+rows[1:])
    if len(rows)>1:assert not coverage(rows[::-1])
def serial(rows):return [[str(a),str(b),k] for a,b,k in rows]
if __name__=="__main__":
    iv.dps=55
    assert m.controls()==m.feasible_control() and m.symmetry(m.MID)
    emit("controls",valid_duals=m.controls(),symmetry=True,invalid_mu_curvature_rejected=True)
    for x in (A,(A+B)/2,B):
        key,anti,mins=m.test(x,x); d=bounded(x,x)
        emit("point",v=str(x),key=key,anti=anti,direct=list(d))
        assert anti==d[1]
        if key is not None:assert d[0] is not None
    todo=[(A,B,0)]; good=[]; attempts=0; fail=None;t=monotonic()
    while todo:
        if attempts>=MAX_ATTEMPTS or monotonic()-t>150:
            a,b,d=todo[-1];fail=(a,b,d,"attempt_cap" if attempts>=MAX_ATTEMPTS else "wall_guard");break
        a,b,d=todo.pop();attempts+=1
        key,anti,mins=m.test(a,b)
        if key is not None and anti:
            good.append(row(a,b,key));emit("leaf55",a=str(a),b=str(b),depth=d,key=key,minors=mins);continue
        if d>=DEPTH:
            fail=(a,b,d,"depth");break
        mid=(a+b)/2;todo.extend([(mid,b,d+1),(a,mid,d+1)])
    if fail:
        a,b,d,why=fail
        emit("unresolved",a=str(a),b=str(b),depth=d,why=why,attempts=attempts,completed=serial(good),remaining=[[str(x),str(y),dep] for x,y,dep in reversed(todo)])
        for x in (a,(a+b)/2,b):
            key,anti,_=m.test(x,x);emit("unresolved_point",v=str(x),key=key,anti=anti,direct=list(bounded(x,x)))
        emit("result",status="INCONCLUSIVE",coverage_damage_controls_reached=False)
    else:
        control(good);emit("cover55",leaves=len(good),attempts=attempts,damage_controls=True)
        iv.dps=75;start=monotonic();confirmed=[]
        for a,b,k in good:
            if monotonic()-start>120:
                emit("result",status="INCONCLUSIVE",reason="75dps_wall_guard",completed=serial(confirmed),remaining=serial(good[len(confirmed):]));break
            key,anti,mins=m.test(a,b)
            if key is None or not anti:
                emit("result",status="INCONCLUSIVE",reason="75dps_failure",a=str(a),b=str(b));break
            confirmed.append(row(a,b,key));emit("leaf75",a=str(a),b=str(b),key=key,minors=mins)
        else:
            control(confirmed)
            emit("result",status="CERTIFIED",leaves=len(confirmed),attempts=attempts,damage_controls=True)
