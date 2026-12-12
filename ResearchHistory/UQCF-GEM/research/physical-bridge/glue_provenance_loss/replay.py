#!/usr/bin/env python3
"""Exact finite source-semantics reconstruction of archived v16.23 push/glue.
Does not import or execute the original; no external AI review.
Original: 0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8,
ResearchHistory/UQCF-GEM/demos/v16.23-overlap-descent/engine.py,
Git blob b18f52109ccff9c7dc77542d3b8f3e5d5989102a.
The response belongs to a NEW conditional PR292 policy, not a native action.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product, combinations
from collections import Counter, defaultdict
import json
P=(-1,0,0,0,1,1)
FULL=tuple(range(6))
K={1,2,3}
V=tuple(m for m in range(1,64,2) if all(v==0 or m&(1<<P[v]) for v in range(6) if m&(1<<v)))
def mem(m):return tuple(v for v in range(6) if m&(1<<v))
@lru_cache(None)
def ancestors(v):
    out=[v]
    while v:v=P[v];out.append(v)
    return tuple(out)
def push(X,Y,vals):
    assert set(Y)<=set(X) and len(X)==len(vals)
    out={y:F(0) for y in Y}
    for v,a in zip(X,vals):
        candidates=[z for z in ancestors(v) if z in out]
        at=max(candidates,key=lambda z:len(ancestors(z)))
        out[at]+=a
    return tuple(out[y] for y in Y)
def glue(Y,Z,y,z):
    U=tuple(sorted(set(Y)|set(Z)));J=tuple(sorted(set(Y)&set(Z)))
    c=push(Y,J,y)
    assert c==push(Z,J,z)
    yy=dict(zip(Y,y));zz=dict(zip(Z,z));cc=dict(zip(J,c))
    out=tuple(yy.get(v,0)+zz.get(v,0)-cc.get(v,0) for v in U)
    assert all(a>=0 for a in out)
    return U,out
def cover(z):
    return next(k for k in range(1,4) if any(K<=set().union(*(set(mem(z[i])) for i in S))
                           for S in combinations(range(3),k)))
def response(z,source,receiver):
    j=next(i for i in range(3) if i not in (source,receiver))
    missing=K-set(mem(z[receiver]));other=K-set(mem(z[j]))
    return tuple(sorted(missing)) if len(missing)<=len(other) else ()
def row(z,s,c,receiver,units):
    views=tuple(mem(m) for m in z)
    grades=tuple(push(FULL,x,units) for x in views)
    pair,gg=glue(views[s],views[receiver],grades[s],grades[receiver])
    current,amount=views[0],grades[0]
    for view,grade in zip(views[1:],grades[1:]):
        current,amount=glue(current,view,amount,grade)
    assert current==FULL and amount==units
    return {'before_source':s,'leaf':c,'after':z,'receiver':receiver,
            'source_support':views[s],'receiver_support':views[receiver],
            'pair_support':pair,'pair_grade':gg,'full_support':current,
            'full_grade':amount,'proposed_gain':response(z,s,receiver)}
def main():
    assert len(V)==20
    counts=Counter();fibers=defaultdict(set)
    unit=tuple(F(1) for _ in FULL)
    for before in product(V,repeat=3):
        if set().union(*(set(mem(x)) for x in before))!=set(FULL):continue
        for s in range(3):
            for c in (1,2,3):
                if not before[s]&(1<<c) or any(P[v]==c for v in mem(before[s])):continue
                z=list(before);z[s]&=~(1<<c);z=tuple(z)
                if set().union(*(set(mem(x)) for x in z))!=set(FULL):continue
                if (cover(before),cover(z))!=(1,2):continue
                counts['active_events']+=1
                for r in range(3):
                    if r==s:continue
                    x=row(z,s,c,r,unit)
                    key=(r,z[r],s,x['full_support'],x['full_grade'])
                    fibers[key].add(x['proposed_gain'])
                    counts['receiver_events']+=1
    counts['glued_grade_and_local_row_fibers']=len(fibers)
    counts['conflicting_fibers']=sum(len(g)>1 for g in fibers.values())
    assert (counts['active_events'],counts['receiver_events'])==(2721,5442)
    assert (counts['glued_grade_and_local_row_fibers'],counts['conflicting_fibers'])==(96,36)
    pairs=[]
    for before,s,c in (((3,15,51),1,1),((3,15,55),1,1)):
        z=list(before);z[s]&=~(1<<c);z=tuple(z)
        x=row(z,s,c,0,unit)
        x['before']=before
        x['other_support']=mem(z[2])
        pairs.append(x)
    assert pairs[0]['source_support']==pairs[1]['source_support']
    assert pairs[0]['receiver_support']==pairs[1]['receiver_support']
    assert pairs[0]['pair_grade']==pairs[1]['pair_grade']
    assert pairs[0]['full_grade']==pairs[1]['full_grade']
    assert pairs[0]['proposed_gain']!=(pairs[1]['proposed_gain'])
    return {'counts':dict(counts),'witness':pairs,
            'source_pin':'v16.23 b18f52109ccff9c7dc77542d3b8f3e5d5989102a',
            'policy':'NEW_CONDITIONAL_PR292_NOT_INHERITED',
            'source_execution':'independent_exact_formula_reimplementation',
            'gemini_called':False,'native_bridge_status':'NOT_DERIVED'}
if __name__=='__main__':print(json.dumps(main(),default=lambda x:float(x) if isinstance(x,F) else x,indent=2,sort_keys=True))
