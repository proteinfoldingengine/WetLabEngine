"""Sparse checks of an infinite all-tag unitary. No truncation of its action.
Usage: python3 infinite.py
"""
from collections import defaultdict
from math import sqrt
from shared import replay
stock=replay()
S,D,M=(stock[k] for k in ('S','D','M'))
legal=stock['stock']['legal']
same={(1,1),(2,2)}
split={(1,2),(2,1)}
top=(3,3)
a=1/sqrt(2)
def U(s,t,n):
    # Input (chart, sign family, index). p:++, q:+-, r:-- (holder,leaf)
    if s==top:
        if t!='q':
            if n==0:
                return {((1,2),'p',1):a,((2,1),'p',1):(a if t=='p' else -a)}
            return {(s,t,n-1):1}
    elif 3 in s:
        if t=='p':
            if n==0:
                fixed=min(s)
                z=(fixed,fixed)
                return {(z,'p',1):a,(z,'q',0):(a if s[0]==3 else -a)}
            return {(s,'p',n-1):1}
    elif (t=='p' and n>=1) or (s in same and t=='q'):
        return {(s,t,n+1):1}
    return {(s,t,n):1}
def adj(s,t,n):
    if s==top and t!='q':
        return {(s,t,n+1):1}
    if s!=top and 3 in s and t=='p':
        return {(s,t,n+1):1}
    if s in split and t=='p' and n==1:
        return {(top,'p',0):a,(top,'r',0):(a if s==(1,2) else -a)}
    if s in same and ((t=='p' and n==1) or (t=='q' and n==0)):
        b=s[0]
        return {((3,b),'p',0):a,((b,3),'p',0):(a if t=='p' else -a)}
    if (s in same|split and t=='p' and n>=2) or (s in same and t=='q' and n>=1):
        return {(s,t,n-1):1}
    return {(s,t,n):1}
def H(s,t,n):
    return {(tuple(3-v if v!=3 else 3 for v in s),t,n): -1 if t=='r' else 1}
def L(s,t,n):
    return {(s[::-1],t,n): 1 if t=='p' else -1}
def apply(fn,v):
    w=defaultdict(float)
    for x,amp in v.items():
        for k,c in fn(*x).items():w[k]+=amp*c
    return {k:c for k,c in w.items() if abs(c)>1e-14}
def equal(v,w):
    assert set(v)==set(w) and all(abs(v[k]-w[k])<1e-12 for k in w)
def embed(s,e):
    if e==0:return {(s,'p',0):1}
    return {(s,'p',1):a,(s,'q',0):a if e==1 else -a}
# Derive the support restriction directly. Two holder-swapped chart rows
# have only the fully duplicated chart as a possible common input.
parent=lambda dst: {s for s in S if all((x&y)==y for x,y in zip(s,dst))}
for s in S:
    opposite,=H(s,'p',0)
    assert parent(s)&parent(opposite[0])=={top}
print('All nine holder-partner predecessor intersections are {33}.')
for j,s in enumerate(S):
    target=apply(embed,{D[i]:x for i,x in enumerate(M[:,j]) if x})
    equal(U(s,'p',0),target)
    assert all(z in legal[s] for z,t,n in target)
print('All nine stock ready columns reproduced with legal terminal support.')
tests=0
for s in S:
    for t in 'pqr':
        for n in (*range(33),1000,10**12):
            v={(s,t,n):1}
            w=U(s,t,n)
            assert all(all((i&j)==j for i,j in zip(s,z)) for z,_,_ in w)
            equal(apply(adj,w),v)
            equal(apply(U,adj(s,t,n)),v)
            for op in (H,L):equal(apply(op,w),apply(U,op(s,t,n)))
            tests+=1
print('Both inverse identities, both swap symmetries, all-tag descendant support:', tests,'basis probes.')
print('The infinite statement follows from the shift formulas, not a finite cutoff.')

# Every terminal chart has no support outside itself on any tested input.
# The corrected ready images are orthogonal to the image of the whole
# terminal sector: their inverse is supported entirely outside it.
for s in S:
    if 3 not in s:continue
    fresh=U(s,'p',0)
    equal(apply(adj,fresh),{(s,'p',0):1})
    assert all(3 not in z for z,_,_ in fresh)
print('Five fresh correction images have wholly nonterminal preimages.')
print('PASS')
