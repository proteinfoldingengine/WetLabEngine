"""Replay the stock cases and enumerate same-leaf, raised-cover chart sectors."""
from pathlib import Path
import contextlib, io, runpy
from itertools import product
from fractions import Fraction as F
from collections import Counter
if not __debug__:
    raise RuntimeError("Assertions required")
path=Path(__file__).resolve().parents[1]/'kl_stationarity/audit.py'
buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    old=runpy.run_path(str(path))
assert buf.getvalue()==path.with_suffix('.txt').read_text()
cases,a,trim,edits,act,actions,show,child=[old[k] for k in
    ('cases','a','trim','edits','act','actions','show','child')]
print('Archived scan matched 20/20')
def sector(p,r):
    L=old['leafset'](p)
    choices=[[y for y in a['legal'](p) if L.intersection(y)==L.intersection(x)] for x in r]
    return {z for z in product(*choices) if a['h'](p,z)==a['h'](p,r)+1}

print("id archived_sources_with_same_terminal_and_cover sector_size free_rank")
groups={}
for i,(p,r,m) in enumerate(cases,1):
    t=trim(p,r)
    S=sector(p,r)
    assert t in S
    assert {child(x) for x in m}<=S
    D={j for j,(pp,s,_) in enumerate(cases,1) if pp==p and trim(p,s)==t and a['h'](p,r)==a['h'](p,s)}
    groups[i]=S-{t}
    print(i,sorted(D),len(S),len(S)-1)
print("collisions: available raised charts excluding terminal, even/odd dimensions")
for i in (9,11,17,19):
    p,r,m=cases[i-1]
    q,s,n=cases[i]
    assert p==q and trim(p,r)==trim(p,s)
    assert len(m)==len(n)==1 and child(m[0])==child(n[0])==trim(p,r)
    Z=groups[i]
    swaps=[(g,pi) for g,pi in actions(p,len(r)) if act(r,g,pi)==s and act(s,g,pi)==r]
    assert swaps
    counts=set()
    for g,pi in swaps:
        assert {act(z,g,pi) for z in Z}==Z
        assert all(act(act(z,g,pi),g,pi)==z for z in Z)
        odd=sum(act(z,g,pi)!=z for z in Z)//2
        counts.add((len(Z)-odd,odd))
    assert counts=={ {9:(0,0),11:(1,1),17:(0,0),19:(1,0)}[i] }
    print(i,i+1,sorted(map(show,Z)),sorted(counts))
p,P,m=cases[10]
Q=cases[11][1]
C=cases[12][1]
T=trim(p,P)
Z=groups[11]
assert Z==groups[12]==groups[13]=={child(x) for x in edits(p,C)}
def transfer(r):
    e,=list(edits(p,r))
    z=list(child(e))
    assert z[0]==(0,)
    z[0]=(0,e['leaf'])
    return tuple(z)
A,B=transfer(P),transfer(Q)
assert {A,B}==Z
for src,z in [(P,A),(Q,B)]:
    e,=list(edits(p,z))
    assert child(e)==T and e['index']==0 and e['leaf']==next(edits(p,src))['leaf']
    print(show(src),'->',show(z),'next legal edit',e['index'],e['leaf'])
assert not list(edits(p,T))
# Extend swaps to every renamed version and check consistent involution.
M={}
for g,pi in actions(p,3):
    for src,z in ((P,A),(Q,B),(A,P),(B,Q),(C,C),(T,T)):
        u,v=act(src,g,pi),act(z,g,pi)
        assert M.setdefault(u,v)==v
assert all(M[M[u]]==u for u in M)
print("renamed permutation domain",len(M),"moved",sum(k!=v for k,v in M.items()))
# Optimal three-source code. V has rows (D+E)/sqrt(2),(D-E)/sqrt(2),
# D=(1,1,-2)/sqrt(6), E=(1,-1,0)/sqrt(2).
# V^T V + J/3 = I and V V^T = I. Swap the plane and fix the uniform line.
d=(1,1,-2)
e=(1,-1,0)
assert sum(d)==sum(e)==sum(x*y for x,y in zip(d,e))==0
for i,j in product(range(3),repeat=2):
    v=F(d[i]*d[j],6)+F(e[i]*e[j],2)
    assert v==int(i==j)-F(1,3)
print("three-source worst-case optimum",F(2,3))
