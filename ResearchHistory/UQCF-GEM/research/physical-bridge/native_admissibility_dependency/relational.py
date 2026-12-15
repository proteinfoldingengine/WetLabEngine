"""Exact precedence and stationary-record tests. Python 3.12, assertions enabled."""
import contextlib,io
from itertools import permutations, product
from functools import lru_cache
from collections import Counter
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import stationarity as st
a=st.a
@lru_cache(maxsize=4096)
def menu(p,s):
    out={}
    for i,row in enumerate(s):
        for x in row:
            if x==0: continue
            try: d=a.atomic(p,s,i,x)
            except ValueError as err:
                assert str(err) in ('same union','non-leaf')
                continue
            out[i,x]=(tuple(map(tuple,d['after'])),d['trigger'])
    return out

def check(star):
    cnt=Counter()
    table=dict(st.independent(star))
    for key in st.producer(star):
        p,s=key
        masks=table.pop(key)
        m=menu(p,s)
        assert m==st.expected(p,s,masks)
        cnt['states']+=1
        stateset=set()
        for (i,x),(z,t) in m.items():
            cnt['edits']+=1
            later=menu(p,z)
            gains=set(later)-set(m)
            losses=set(m)-set(later)-{(i,x)}
            par=p[x]
            want={(i,par)} if par and not any(p[u]==par for u in z[i]) else set()
            lose={(j,x) for j in range(len(s)) if i!=j and (j,x) in m and masks[x].bit_count()==2}
            assert gains==want and losses==lose
            cnt['gain']+=bool(gains)
            cnt['cross_loss']+=bool(losses)
            cnt['both']+=bool(gains and losses)
            cnt['cross_gain']+=any(j!=i for j,v in gains)
            if gains:
                stateset.add(i)
                if len(m)==len(later)==1:
                    cnt['sole_to_sole']+=1
                    t2=later[i,par][1]
                    cnt['sole_quiet_to_trigger']+=not t and t2
        cnt['states_with_gain']+=bool(stateset)
    assert not table
    print('star' if star else 'rooted',dict(sorted(cnt.items())))
check(False)
check(True)

p=(-1,0,1,2,0)
s=((0,1,2,4),(0,1,2,3))
for perm in permutations(range(1,5)):
    g=(0,)+perm
    q=[-1]*5
    for j in range(1,5): q[g[j]]=g[p[j]]
    q=tuple(q)
    for i in (0,1):
        rows=tuple(tuple(sorted(g[v] for v in row)) for row in s[::1-2*i])
        assert a.factor(q,rows,rows)['steps']==[]
        for v,tr,h in [(2,False,1),(1,True,2)]:
            opts=menu(q,rows)
            assert set(opts)=={(i,g[v])}
            rows,t=opts[i,g[v]]
            assert t==tr and a.h(q,rows)==h
        assert not menu(q,rows)
print('48 relabelings: A-y only, A-x only, empty. Triggers False True, cover 1 1 2')
def extant(p,s):
    m=menu(p,s)
    matched=[(i,s.index(z[i]),x,t) for (i,x),(z,t) in m.items() if z[i] in s]
    return len(m),matched
four=(s[0],(0,1,4),(0,4),s[1])
k,matches=extant(p,four)
assert matches==[(0,1,2,False),(1,2,1,False)]
print('four-row w example count and matches',k,matches)
prefix=((0,),(0,1),(0,1,2),(0,1,2,3))
def valid(q):
    for v in (1,2,3):
        seen=set()
        while v:
            if v in seen: return False
            seen.add(v)
            v=q[v]
    return all(all(i==0 or q[i] in row for i in row) for row in prefix)
def follow(p,s,path):
    for move in path:
        if move not in menu(p,s): return None
        s=menu(p,s)[move][0]
    return s
profiles=Counter()
for q in product(range(4),repeat=3):
    p=(-1,)+q
    if not valid(p): continue
    left=follow(p,prefix,[(2,2),(2,1)])
    right=follow(p,prefix,[(2,1),(2,2)])
    assert left and (right is None)==(p[2]==1)
    profiles['only_y_then_x' if right is None else 'both_orders']+=1
    if q==(0,1,2):
        assert extant(p,prefix)==(2,[(1,0,1,False),(2,1,2,False)])
        path=[(2,2),(1,1)]
        assert follow(p,prefix,path)==follow(p,prefix,path[::-1])!=None
    if q==(0,0,0): assert left==right
print('same prefix rows, compatible parent arrays',dict(sorted(profiles.items())))

r=st.r
Q,b,y=st.Q,st.b,st.y
rho=[np.outer(v,v) for v in ((b+y)/r.root,(b-y)/r.root)]
rho.append(sum(rho)/2)
for state in rho:
    assert r.err(Q@state@Q.T-state)<1e-12
    assert r.err(state.diagonal()-rho[0].diagonal())<1e-12
    for i in (0,1):
        weights=Counter()
        for (cfg,e),w in zip(r.D,state.diagonal()):
            rows=r.rows(cfg)
            if len(rows[i])!=3 or w<1e-12: continue
            opts=menu((-1,0,0),rows)
            weights[len(rows[1-i])-1,sum(j==i for j,x in opts)]+=w
        assert set(weights)=={(2,2),(0,0)}
        assert abs(weights[2,2]-.5)<1e-12 and abs(weights[0,0]-.125)<1e-12
print('plus, minus, mixture; either full receiver: joint weights 1/2 and 1/8, conditional 4/5 two legal vs 1/5 none')
linked=set(np.flatnonzero(abs(b)>1e-12))
connected=linked.copy()
while linked:
    h=linked.pop()
    adj=set(np.flatnonzero(abs(Q[:,h])>1e-12))
    linked|=adj-connected
    connected|=adj
support=set(np.flatnonzero(rho[0].diagonal()>1e-12))
assert support<=connected and len(support)==9
print('stationary chart-tag support',len(support),'single Q component of size',len(connected))
