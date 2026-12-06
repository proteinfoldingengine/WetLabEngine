"""One scalar from a disappearing leaf; all other correction operands belong to the receiver."""
import ast
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha1
from itertools import combinations_with_replacement
import json
from pathlib import Path

from v1653_return_joint_grade import members, stock
from v1653_disagreement_trigger_test import reader
from v1653_stock_arrival_pair import producer, verifier, edit_stream


def reviewed_functions():
    path = Path(__file__).with_name("p1_last_witness_cut.py")
    raw = path.read_bytes()
    assert sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest() == "0ec9582bd4823b7b91f7d466eab4ebd38055ecb3"
    names = {"chain","subtotal","inverse","complete","apply"}
    body = [n for n in ast.parse(raw).body if isinstance(n,ast.FunctionDef) and n.name in names]
    assert len(body)==len(names)
    scope = {"F":F,"push":reader.push}
    exec(compile(ast.Module(body=body,type_ignores=[]),str(path),"exec"),scope)
    return scope


prior = reviewed_functions()
subtotal = prior["subtotal"]


def receive(p, view, row, site, amount):
    """Credit the positive deficit and pay it from nearest ancestor balances."""
    balances = dict(zip(view,row))
    deficit = max(0, amount-subtotal(p,view,row)[site])
    balances[site] += deficit
    u = site
    while deficit and u != 0:
        u = p[u]
        debit = min(deficit,balances[u])
        balances[u] -= debit
        deficit -= debit
    assert deficit == 0
    return tuple(balances[v] for v in view)


def model(tree, q, start):
    path, peak = stock(tree,q,start)
    ch,par,_ = verifier.topology(tree)
    p = tuple(par.get(i,-1) for i in ch)
    views = tuple(tuple(members(row,len(ch)) for row in frame) for frame in path)
    return p, views, edit_stream(path), peak


def initialize(p, views, src):
    return tuple(reader.push(p,tuple(range(len(p))),v,src) for v in views)


def advance(p, old, new, rows, edit):
    v,j,add = edit
    out = list(rows)
    if add:
        b = dict(zip(old[j],rows[j]))
        out[j] = tuple(b.get(u,0) for u in new[j])
    else:
        holders = [r for r,view in enumerate(old) if r!=j and v in view]
        assert all(p[u]!=v for u in old[j]) and holders
        amount = rows[j][old[j].index(v)]
        for r in holders:
            out[r] = receive(p,old[r],rows[r],v,amount)
        out[j] = reader.push(p,old[j],new[j],rows[j])
    return tuple(out)


def unit_grid(n, active, fixed=None):
    fixed = {} if fixed is None else fixed
    for multiset in combinations_with_replacement(active,4-sum(fixed.values())):
        yield tuple(F(fixed.get(v,0)+multiset.count(v),4) for v in range(n))


def run_path(p,views,edits,src,groups=None):
    U = tuple(range(len(p)))
    truth = subtotal(p,U,src)
    minimal = full = initialize(p,views[0],src)
    histories = [[row] for row in full]
    counts = Counter()
    for k,(old,new,edit) in enumerate(zip(views,views[1:],edits),1):
        v,j,add = edit
        expected,copy = prior["apply"](p,old,new,full)
        if groups is not None and not add:
            # Evaluate insufficiency for the old full-chain write on ITS own history.
            a = full[j][old[j].index(v)]
            for name, obs in (("current",full[1-j]), ("history",tuple(histories[1-j]))):
                groups[k,name][obs,a].add(expected[1-j])
        for j0, row in enumerate(expected):
            histories[j0].append(row)
        previous = minimal
        minimal = advance(p,old,new,minimal,edit)
        sums = [subtotal(p,view,row) for view,row in zip(new,minimal)]
        assert all(sum(row)==1 and min(row)>=0 for row in minimal)
        for u in U:
            candidates = [z[u] for z in sums if u in z]
            assert max(candidates)==truth[u] and min(candidates)>=0
        assert prior["complete"](p,new,minimal)==src
        assert prior["complete"](p,new,expected)==src
        counts["steps"]+=1
        counts["cuts"]+=int(not add)
        counts["different_full_records"]+=int(expected!=minimal)
        counts["nonzero_receiver_writes"]+=int(not add and previous[1-j]!=minimal[1-j])
        full=expected
    return counts


def relay():
    p,views,edits,peak=model((producer.T,(),()),[2,1],[95,47])
    assert len(edits)==13 and peak==0
    groups=defaultdict(lambda:defaultdict(set))
    counts=Counter()
    for src in unit_grid(len(p),range(len(p))):
        counts.update(run_path(p,views,edits,src,groups))
    collisions={}
    for k,edit in enumerate(edits,1):
        if not edit[2]:
            collisions[k]={name:max(map(len,groups[k,name].values())) for name in ("current","history")}
    return dict(counts=counts,max_possible_old_receiver_outputs_given_leaf=collisions)


def comb(depth, test_entire_path):
    tree=()
    for _ in range(depth):
        tree=(tree,())
    n=2*depth+1
    p,views,edits,peak=model(tree,[1]*depth,[1,2**n-1])
    cut=next(i for i,e in enumerate(edits) if not e[2])
    assert peak==0 and cut==2*depth and edits[cut]==(depth,1,False)
    assert views[0][0]==(0,) and len(views[0][1])==n
    old,new=views[cut:cut+2]
    assert old[0]==old[1] == tuple(range(n))
    outputs=set()
    minimal_outputs=set()
    observations=set()
    totals=Counter()
    for src in unit_grid(n,range(depth),{depth:1}):
        row=initialize(p,views[0],src)
        history=[row[0]]
        for i in range(cut):
            row=advance(p,views[i],views[i+1],row,edits[i])
            history.append(row[0])
        a=row[1][old[1].index(depth)]
        assert a==F(1,4)
        observations.add((tuple(history),a))
        full, event=prior["apply"](p,old,new,row)
        minimal=advance(p,old,new,row,edits[cut])
        assert event and full[0]==src
        assert minimal[0][0]==F(3,4) and minimal[0][depth]==F(1,4)
        assert prior["complete"](p,new,minimal)==src
        outputs.add(full[0])
        minimal_outputs.add(minimal[0])
        if test_entire_path:
            totals.update(run_path(p,views,edits,src))
    assert len(observations)==len(minimal_outputs)==1
    from math import comb as choose
    assert len(outputs)==choose(depth+2,3)
    return dict(depth=depth,sites=n,first_loss=cut+1,full_path_edits=len(edits),
                identical_observations=len(observations),full_chain_outputs=len(outputs),
                minimal_outputs=len(minimal_outputs),states_checked_on_full_paths=totals["steps"])


def symmetric_cover(k):
    tree = (((),()),())
    start = [1]*k
    start[1] = 31
    p,views,edits,peak = model(tree,[1,1],start)
    cut = next(i for i,e in enumerate(edits) if not e[2])
    assert peak==0 and edits[cut]==(2,1,False)
    assert all(view==tuple(range(5)) for view in views[cut])
    remaining=[r for r in range(k) if r!=1]
    bare_outputs, protected_outputs, receiver_prefixes=set(),set(),set()
    for tick in range(65):
        a=F(tick,64)
        src=(0,1-a,a,0,0)
        rows=initialize(p,views[0],src)
        prefix=[tuple(rows[r] for r in remaining)]
        for i,(old,new,edit) in enumerate(zip(views,views[1:],edits)):
            if i==cut:
                assert len(set(rows[r] for r in remaining))==1
                bare=list(rows)
                bare[1]=reader.push(p,old[1],new[1],rows[1])
                bare_outputs.add(tuple(bare))
                receiver_prefixes.add(tuple(prefix))
            rows=advance(p,old,new,rows,edit)
            assert prior["complete"](p,new,rows)==src
            if i<cut:
                prefix.append(tuple(rows[r] for r in remaining))
            if i==cut:
                for r in remaining:
                    assert subtotal(p,new[r],rows[r])[2]==a
                protected_outputs.add(rows)
    assert len(bare_outputs)==len(receiver_prefixes)==1 and len(protected_outputs)==65
    return dict(roles=k,indistinguishable_coholders=len(remaining),first_loss=cut+1,
                old_receiver_histories_across_sources=len(receiver_prefixes),
                bare_postcut_states=len(bare_outputs),protected_postcut_states=len(protected_outputs),
                full_path_checks=65*len(edits))


if __name__=="__main__":
    print(json.dumps(dict(relay=relay(),combs=[comb(d,True) for d in (1,2,4,8)],
                          symmetric_covers=[symmetric_cover(k) for k in (2,3,4,5)]),indent=2))
