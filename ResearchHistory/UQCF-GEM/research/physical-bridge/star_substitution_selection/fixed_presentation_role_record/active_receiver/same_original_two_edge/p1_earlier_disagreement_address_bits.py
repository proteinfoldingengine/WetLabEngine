"""Trace read-only verdicts from the original call entry to the matched repair fork."""
from functools import lru_cache
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
import ast
import json
import sys

def funcs(path,names):
    t=ast.parse(path.read_text())
    keep=[node for node in t.body if isinstance(node,ast.FunctionDef) and node.name in names]
    assert len(keep)==len(names)
    ns={'F':F,'lru_cache':lru_cache,'Fraction':F}
    exec(compile(ast.Module(body=keep,type_ignores=[]),str(path),"exec"),ns)
    return ns

def run(base):
    d=base/"v16.53-four-child-boundary"
    sys.path.insert(0,str(d))
    try:
        import producer, verifier, cover
    finally:
        sys.path.pop(0)
    rd=funcs(base/"v16.23-overlap-descent/engine.py","validate retained scalars ancestors push glue glue_many".split())
    results={}
    for case in ("equal","binary_first","ternary_first"):
        results[case]=probe_case(case,producer,verifier,rd)
    return results

def probe_case(case,producer,verifier,rd):
    L=(); Y=(L,L); Z=(L,L,L)
    pairs={"equal":(Y,Y),"binary_first":(Y,Z),"ternary_first":(Z,Y)}
    tree=(((Y,*pairs[case]),L,L,L),L,L,L);q=[1,1,1,2,1,1]
    count=len(producer.layout(tree));h=[(1<<count)-1-(1<<5),1,47,3]
    calls=[]
    def observe(f,event,arg):
        if event=="call": calls.append(f.f_code.co_name) if f.f_code.co_filename==rd["glue_many"].__code__.co_filename else None
    prev=sys.getprofile()
    try:
        sys.setprofile(observe)
        path=producer.normalize(h,tree,4,q)
    finally:
        sys.setprofile(prev)
    assert not calls and path==producer.normalize(h,tree,4,q)
    assert len(path)==(96 if case=="equal" else 104)
    assert verifier.path_check(tree,4,q,path,h,producer.canonical(tree,4,q))==0
    nodes,par,_=verifier.topology(tree)
    p=tuple(par.get(i,-1) for i in nodes)
    n=len(p)
    d1,d2=nodes[2][1:]
    full=h[:];full[2] |= (1<<d1)|(1<<d2)
    visits=[i for i,s in enumerate(path) if s==full]
    assert len(visits)==4
    probe=visits[-1]
    first={}
    for i,s in enumerate(path[:probe]):
        which=tuple(v for v in (d1,d2) if (s[2]>>v)&1)
        if len(which)==1:
            first.setdefault(which[0],i)
    assert set(first)=={d1,d2} and first[d1]<first[d2]
    def mixed(frame):
        persistent=path[0][:]
        for state in path[1:frame+1]:
            persistent=[a&b for a,b in zip(persistent,state)]
        return tuple(v for v in range(n)
            if any(m>>v&1 for m in persistent)
            and any((m&~k)>>v&1 for m,k in zip(path[frame],persistent)))
    def ante(v):
        return set(rd["ancestors"](p,v))
    for v in (d1,d2):
        sample=set(mixed(first[v]))
        assert [u for u in (d1,d2,2) if ante(u)&sample]==[v]
    joint=set(mixed(probe))
    assert [u for u in (d1,d2,2) if ante(u)&joint]==[d1,d2]
    def sites(m):
        return tuple(v for v in range(n) if m>>v&1)
    def edit(a,b):
        j,=[i for i in range(4) if a[i]!=b[i]];bit=a[j]^b[j]
        assert bit.bit_count()==1
        return j,bit.bit_length()-1,bool(b[j]&bit)
    orders=list(o for l in (1,2,3,4) for o in permutations(range(4),l))
    def trial(weights):
        V=[sites(m) for m in h]
        vals=[rd["push"](p,tuple(range(n)),u,tuple(weights.get(i,0) for i in range(n))) for u in V]
        out=[]
        for i,s in enumerate(path[:probe+1]):
            if i:
                j,v,gain=edit(path[i-1],s);new=sites(s[j])
                if gain:
                    old=dict(zip(V[j],vals[j]));vals[j]=tuple(old.get(v,F(0)) for v in new)
                else:
                    vals[j]=rd["push"](p,V[j],new,vals[j])
                V[j]=new
            def observe(order):
                try:
                    rd["glue_many"](p,[V[j] for j in order],[vals[j] for j in order],positive=True)
                    return True
                except ValueError as e:
                    assert str(e)=="incompatible overlap sources"
                    return False
            full=observe(tuple(range(4)))
            bits=[observe(o) for o in orders]
            out.append(dict(full=full,bits=bits,receiver=[V[2],vals[2]]))
        return out
    labels=[str(d1),str(d2),"both","neither"]
    weights=[{d1:1},{d2:1},{d1:F(1,2),d2:F(1,2)},{2:1}]
    trial_rows=[trial(w) for w in weights]
    a,b,c,e=trial_rows
    assert all(a[i]["receiver"]==b[i]["receiver"]==c[i]["receiver"]==e[i]["receiver"] for i in range(probe+1))
    # No order of any subset of complete records yields location at the fork.
    assert a[probe]["bits"]==b[probe]["bits"]==c[probe]["bits"]!=e[probe]["bits"]
    assert a[probe]["bits"]==[not {0,2}<=set(o) for o in orders]
    assert sum(a[probe]["bits"])==26 and all(e[probe]["bits"])
    out={}
    codes=((1,0),(0,1),(1,1),(0,0))
    for label,z,code in zip(labels,trial_rows,codes):
        outputs=tuple(int(not z[first[v]]["full"]) for v in (d1,d2))
        assert outputs==code
        out[label]={"exclusive_refusals":outputs,"fork_accepts":z[probe]["full"]}
    return {"probe":probe,"donors":[d1,d2],"donor_child_counts":[len(nodes[d1]),len(nodes[d2])],
            "exclusive_exposure_frames":[first[d1],first[d2]],"event_and_probe_mixed_sites":[mixed(i) for i in (first[d1],first[d2],probe)],"outcomes":out,
            "n_stock_grade_calls":len(calls),"fork_binary_accepts_active":sum(a[probe]["bits"]),
            "fork_binary_orders":len(a[probe]["bits"]),
            "first_refusal_distinguishes_on_frames":[i for i in range(probe+1) if a[i]["full"]!=b[i]["full"]]}
if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
