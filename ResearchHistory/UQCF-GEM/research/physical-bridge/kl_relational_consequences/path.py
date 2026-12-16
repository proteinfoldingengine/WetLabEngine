"""Exhaustive finite controls for the endpoint trigger invariant, Python 3.12."""
from functools import cache
from hashlib import sha1
from itertools import product
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
source = Path(__file__).resolve().parents[1]/"kl_leaf_access"/"stock"/"atomic.py"
raw = source.read_bytes()
assert sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest() == "c10ac57f988a439144e21898bd2b33ece0838a9b"
a = runpy.run_path(str(source))
def chart(rows):
    return tuple(tuple(r) for r in rows)

@cache
def state(p,rows):
    tau = tuple(a['tau_at'](p,rows,v) for v in range(len(p)))
    h = a['h'](p,rows)
    assert h == max(1,*tau)
    return tau,h

@cache
def moves(p,rows):
    """Deduplicate no rows or labels. Try each nonroot incidence."""
    tau,h = state(p,rows)
    out = []
    for i,row in enumerate(rows):
        for l in row:
            if l == 0:
                continue
            try:
                d = a['atomic'](p,rows,i,l)
            except ValueError as exc:
                assert str(exc) in ("non-leaf","same union")
                continue
            nxt = chart(d["after"])
            new,k = state(p,nxt)
            parent = p[l]
            assert d['parent'] == parent
            assert new == tuple(t + int(j==parent and d["trigger"]) for j,t in enumerate(tau))
            assert d["delta_h"] == k-h == int(d["trigger"] and tau[parent]==h)
            out.append((nxt,parent,d['trigger'],i,l))
    return tuple(out)

@cache
def paths(p,rows):
    """For each terminal, count all ordered paths and test every trigger vector by induction."""
    out = {}
    if not moves(p,rows):
        return {rows:(1,(0,)*len(p))}
    tau,_ = state(p,rows)
    for nxt,parent,tr,_,_ in moves(p,rows):
        for end,(count,vector) in paths(p,nxt).items():
            x = tuple(t+int(j==parent and tr) for j,t in enumerate(vector))
            assert x == tuple(t-s for t,s in zip(state(p,end)[0],tau))
            n,prior = out.get(end,(0,x))
            assert prior == x
            out[end] = (count+n,x)
    return out

def closure(p,row):
    ans = {0}
    for v in row:
        while v != 0:
            ans.add(v)
            v = p[v]
    return tuple(sorted(ans))

def assignments(p,rows):
    U = set().union(*rows)
    leaves = sorted(U - {p[w] for w in U if w} - {0})
    trim = tuple(closure(p,U.intersection(row).intersection(leaves)) for row in rows)
    hist = [tuple(i for i,row in enumerate(rows) if v in row) for v in leaves]
    endpoints = set()
    for dest in product(*hist):
        parts = [[] for _ in rows]
        for v,i in zip(leaves,dest):
            parts[i].append(v)
        endpoints.add(tuple(closure(p,x) for x in parts))
    return U,trim,endpoints

def verify(p,rows):
    tau,h = state(p,rows)
    U,trim,term = assignments(p,rows)
    count = paths(p,rows)
    assert set(count)==term
    low = tuple(min(state(p,t)[0][v] for t in term) for v in range(len(p)))
    assert state(p,trim)[0] == low
    best = min(state(p,t)[1] for t in term)
    assert (best==1) == any(set(r)==U for r in rows)
    return len(term),sum(n for n,_ in count.values()),int(h==1 and best>1),int(best>max(1,*low))

def witness(name,p,rows):
    verify(p,rows)
    print(name, "tau,h",state(p,rows))
    def walk(r,prefix):
        if not moves(p,r):
            print(" ",prefix,"terminal",r)
        for nxt,parent,tr,i,l in moves(p,r):
            walk(nxt,prefix+f" [row{i} drop{l} parent{parent} trigger{int(tr)} h{state(p,nxt)[1]}]")
    walk(rows,"")

witness("Forced parent",(-1,0,0,1,2),((0,1,2),(0,1,3),(0,2,4)))
witness("Forced global only",(-1,0,0,1,1),((0,1,2,3),(0,1,3,4)))
witness("Same starting tau,h, no forced change",(-1,0,0,1,1),((0,1,2,3,4),(0,1,3)))
witness("Hidden trigger",(-1,0,0,0,1,1),((0,1,2,4),(0,1,3,4,5)))
# The two-leaf chart has four terminal inputs, four single duplicates and one double.
p=(-1,0,0)
pairs=routes=true_endpoints=0
for m in product((1,2,3),repeat=2):
    rows=tuple((0,)+tuple(j+1 for j,c in enumerate(m) if c & bit) for bit in (1,2))
    for end,(n,vec) in paths(p,rows).items():
        pairs+=1
        routes+=n
        triggered=(3 in m and state(p,end)[1]==2)
        assert vec==(int(triggered),0,0)
        true_endpoints+=triggered
print("Two-leaf star: source-terminal pairs",pairs,"ordered paths",routes,"triggered pairs",true_endpoints)
assert (pairs,routes,true_endpoints)==(16,20,6)
for f in (moves,state,paths):
    f.cache_clear()
nshapes=sources=pairs=routes=forced=conflicts=0
for code,p in a['shapes'](5):
    nshapes+=1
    for rows in a['covers'](p):
        sources+=1
        n,m,c,u = verify(p,rows)
        pairs+=n
        routes+=m
        forced+=c
        conflicts+=u
print("Stock shapes through 5 nodes, distinct initial cover rows (1 to 4)")
print("shapes",nshapes,"sources",sources,"source-terminal pairs",pairs,"ordered paths",routes)
print("Reachable states",paths.cache_info().currsize,"h=1 sources forced above 1",forced)
print("Sources whose least terminal h exceeds every parent minimum and 1",conflicts)
assert (nshapes,sources,pairs,routes,forced,conflicts)==(17,3522,39350,306557180,282,51)
print("PASS")

# First step versus eventual change. A source with multiple destinations
# always permits at least one step with no trigger. Include quiet h controls.
first=nonterminal=multi=isolated=0
for code,p in a['shapes'](5):
    for rows in a['covers'](p):
        edits=moves(p,rows)
        if not edits:
            continue
        nonterminal+=1
        h=state(p,rows)[1]
        if all(state(p,t)[1]>h for t,*_ in edits):
            first+=1
            assert len(paths(p,rows))==1
        if len(paths(p,rows))>1:
            multi+=1
            assert any(not z[2] for z in edits)
        if all(state(p,t)[1]>h for t in paths(p,rows)):
            isolated+=1
print("Nonterminal sources",nonterminal,"all first steps raise h",first,"all terminal endpoints raise h",isolated)
print("Multiple terminal endpoints",multi,"each admits an untriggered first step")
print("First-step test PASS")
assert (nonterminal,first,isolated,multi)==(3416,20,295,3219)
