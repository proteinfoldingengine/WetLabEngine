"""Verify the two passes and causal controls in the v16.53 remote-width relay."""
import json
from collections import Counter
from itertools import permutations
from pathlib import Path
import sys
from unittest.mock import patch

from rank_dispatch import load
from recursive_exchange import physical_edits
from width_selected_destination import layout, leaf, run


def fixture(cargo, order, preparation, forked=False):
    def fork(name, suffixes):
        return name, tuple(leaf(name + s) for s in suffixes)
    receiver = ("K", tuple(fork("K"+suffix, "LR") for suffix in order)) if forked else fork("K", order)
    j = "J", (receiver, fork("N", "012"), fork("T", "012"))
    tree = "O", (j, leaf("E"), leaf("F"), leaf("G"))
    s = {"O": range(10), "J": (cargo,5,6,7,8,9), "E": (9,), "F": (9,), "G": (9,),
         "K": (5,6,7,8), "N": (5,6,9), "T": (7,8,9)}
    for n in "KNT":
        for i, z in enumerate(s[n]):
            s[n+str(i)] = (z,)
    if forked:
        for suffix in order:
            for tip in "LR":
                s["K"+suffix+tip] = s["K"+suffix]
    s["N2"] = {"base": (5,9), "delete_5": (9,), "delete_9": (5,)}[preparation]
    return tree, s


def held(state, index, labels):
    return [j for j, z in zip(labels, state) if z >> index & 1]


def audit(p, v, cargo, order, preparation, forked):
    tree, s = fixture(cargo, order, preparation, forked)
    shape, names = layout(tree)
    origin = [sum(1 << i for i,n in enumerate(names) if j in s[n]) for j in range(10)]
    profile = v.profile_check(shape, 10, origin)
    _, _, widths = p.data(shape, profile)
    is_active = preparation == "delete_5"
    assert widths[names.index("N")] == (3 if is_active else 2)
    assert widths[names.index("J")] == 5
    assert held(origin, names.index("J"), range(10)) == [cargo,5,6,7,8,9]
    assert origin[0] == 1
    norm, lift, replace, clear = p.normalize, p.lift_root_path, p.replace_role, p.clear_role
    stack, visits, clears, worker, lifted = [], [], [], [], []
    def recursive(raw, t, k, q):
        if stack:
            frame = sys._getframe(1).f_locals
            ns = [stack[-1][0][i] for i in frame["vs"]]
            labs = [stack[-1][1][i] for i in frame["labels"]]
        else:
            ns,labs = names,list(range(10))
        stack.append((ns,labs))
        try:
            path = norm(raw,t,k,q)
        finally:
            stack.pop()
        if ns[0] in ("J","K"):
            visits.append((ns[0], ns, labs, raw, t, q, path))
        return path
    def lifted_path(st,t,q,steps,order,trace):
        path = lift(st,t,q,steps,order,trace)
        if t == shape:
            lifted.append(path)
        return path
    def clearance(st,nodes,c,x,y,path):
        ns, labs = stack[-1]
        start = len(path)
        clear(st,nodes,c,x,y,path)
        if ns[0] == "O" and ns[c] == "J":
            clears.append((labs[x],labs[y],[tuple(e) for e in
                          physical_edits(path[start-1:],ns,labs)]))
    def rewrite(st,nodes,c,x,y,path):
        ns,labs = stack[-1]
        if ns[0] == "K":
            assert sys._getframe(1).f_back.f_code.co_name == "cross"
            worker.append((len([1 for n,*_ in visits if n == "K"]), ns[c], labs[x], labs[y]))
        return replace(st,nodes,c,x,y,path)
    with patch.object(p,"normalize",recursive), patch.object(p,"lift_root_path",lifted_path), \
         patch.object(p,"replace_role",rewrite), patch.object(p,"clear_role",clearance):
        _, path = run(p,v,tree,s,list(range(10)))
    js = [row for row in visits if row[0]=="J"]
    ks = [row for row in visits if row[0]=="K"]
    assert len(js)==len(ks)==2 and len(lifted)==1
    _,jn,jpal,jstate,_,_,_ = js[1]
    _,kn,kpal,kstate,kt,kq,kpath = ks[1]
    assert jpal == list(range(5))
    rows = [held(jstate,jn.index(n),jpal) for n in "KNT"]
    overlap = sorted(set(rows[0]) & set(rows[1]))
    anchor = min(overlap)
    assert overlap == ([0,cargo] if is_active else [cargo])
    assert kpal == [anchor]+[j for j in range(4) if j != anchor]
    assert [(x,y) for x,y,_ in clears] == list(zip(range(5,9),[j for j in range(5) if j != cargo]))
    zero_edits = next(edits for _,y,edits in clears if y==0)
    assert ("K",0,True) in zero_edits and (("N",0,True) in zero_edits)==is_active
    # Locate the entire lift as a contiguous stock segment, then the second K visit.
    top_lift = lifted[0]
    starts = [i for i,z in enumerate(path) if z==top_lift[0] and path[i:i+len(top_lift)]==top_lift]
    start, = starts
    boundary = start + len(top_lift)-1
    previous = physical_edits(path[:boundary+1],names,range(10))
    history = [e for e in previous if e[0] in kn]
    ksteps = physical_edits(kpath, kn, kpal)
    assert physical_edits(path[boundary:boundary+len(kpath)],names,range(10)) == ksteps
    commands = [(n,x,y) for visit,n,x,y in worker if visit==1]
    relay = [("K"+order[i],"K"+order[i+1]) for i in range(cargo)] if is_active else []
    assert commands == [entry for i,(src,dst) in enumerate(relay)
                        for entry in ((src,cargo,i),(dst,i,cargo))]
    edits_per_exchange = 12 if forked else 4
    assert len(ksteps) == edits_per_exchange*len(relay)
    for i, (_,dest) in enumerate(relay):
        complete = kpath[(i+1)*edits_per_exchange]
        for tip in ("", "L", "R") if forked else ("",):
            assert held(complete,kn.index(dest+tip),kpal) == [cargo]
    assert [held(kstate,i,kpal)[0] for i in p.layout(kt)[0]] == [cargo]+[j for j in range(4) if j!=cargo]
    # Cross the two inherited orders on one fixed, physically encoded K state.
    encoded = [kstate[kpal.index(j)] for j in range(4)]
    reference_paths = []
    for proposed in ([cargo]+[j for j in range(4) if j!=cargo], list(range(4))):
        seg = norm(encoded,kt,4,kq,order=proposed)
        encoded_goal = v.model(kt,kq,4)[2]
        v.path_check(kt,4,kq,[[z[j] for j in proposed] for z in seg],
                     [encoded[j] for j in proposed],encoded_goal)
        reference_paths.append(seg)
    assert len(reference_paths[0]) == 1 and len(reference_paths[1]) == 1+edits_per_exchange*cargo
    assert reference_paths[int(is_active)] == [[z[kpal.index(j)] for j in range(4)] for z in kpath]
    final_K = [held(path[-1],names.index(n),range(10)) for n in kn]
    return dict(preparation=preparation, forked=forked, cargo=cargo, order="".join(order), profile=profile,
                J_rows=rows, anchor=anchor, K_palette=kpal, K_before=encoded, K_history=history, final_K=final_K,
                zero_clearance=zero_edits, boundary=boundary, relay=relay, exchanges=len(relay),
                second_K_edits=ksteps, whole_edits=len(path)-1, private_cross_paths=reference_paths)


def atom_control(atom, verifier, cargo, forked):
    tree,s = fixture(cargo, "0123", "base", forked)
    _, names = layout(tree)
    parents = [-1]*len(names)
    def visit(t):
        n,children=t
        for child in children:
            parents[names.index(child[0])]=names.index(n)
            visit(child)
    visit(tree)
    views=[[i for i,n in enumerate(names) if j in s[n]] for j in range(10)]
    tested = []
    for j,prep in ((5,"delete_5"),(9,"delete_9")):
        rec = atom.atomic(parents,views,j,names.index("N2"))
        verifier.verify_atomic(rec)
        _,desired = fixture(cargo,"0123",prep,forked)
        assert rec["after"] == [[i for i,n in enumerate(names) if z in desired[n]] for z in range(10)]
        tested.append(rec)
    return tested


def main(demos):
    sys.path.insert(0,str(demos/"v16.53-four-child-boundary"))
    import producer as p
    import verifier as v
    src=demos/"v16.26-consistency-increment-law"
    atom, av = load("onset_atom",src/"engine.py"),load("onset_atomic_verifier",src/"verify.py")
    evidence, counts, compact = [], Counter(), []
    for cargo in (1,2,3):
        for forked in (False,True):
            receipts=atom_control(atom,av,cargo,forked)
            for order in permutations("0123"):
                rows=[audit(p,v,cargo,order,arm,forked) for arm in ("base","delete_5","delete_9")]
                for key in ("K_before","K_history","final_K","private_cross_paths"):
                    assert all(r[key]==rows[0][key] for r in rows)
                for r in rows:
                    del r["private_cross_paths"]
                    counts[(forked,r["preparation"],r["exchanges"])] += 1
                    compact.append({key:r[key] for key in ("forked","cargo","order","preparation","boundary","exchanges","whole_edits")})
                if order==tuple("0123"):
                    evidence.append(dict(cargo=cargo, forked=forked, source_receipts=receipts, runs=rows))
    return dict(total=len(compact),counts=[dict(forked=f,arm=a,hops=h,runs=n) for (f,a,h),n in sorted(counts.items())],
                reference=evidence,panel=compact)


if __name__=="__main__":
    print(json.dumps(main(Path(sys.argv[1]).resolve()),indent=2))
