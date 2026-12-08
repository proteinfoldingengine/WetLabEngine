"""Trace original v16.53 cover transfers and verify copy-before-loss independently."""
from itertools import combinations, permutations, product
import hashlib,importlib.util,json,sys
from pathlib import Path
ROOT=next(p for p in Path(__file__).resolve().parents if (p/"ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary").is_dir())
OLD=ROOT/"ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/cover.py"
raw=OLD.read_bytes()
assert hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()=="7680cbacb22eac984f5377ad0b679e95b4632785"
spec=importlib.util.spec_from_file_location("stock_cover",OLD)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

def reconfig(start,goal,cap,order):
    actions=[]
    def tracer(f,event,arg):
        if f.f_code.co_name=="transfer" and f.f_back.f_code is m.reconfigure.__code__:
            d=f.f_locals; a=f.f_back.f_locals
            if event=="call":
                x=d["x"];j=d["j"]
                actions.append(dict(main=x==a["x"],selected=a["x"],label=x,dst=j,src=a["owners"][x],
                                    before=[sorted(row) for row in a["bins"]]))
            elif event=="return":actions[-1]["after"]=[sorted(row) for row in a["bins"]]
            return tracer
        return None
    sys.settrace(tracer)
    try:path=m.reconfigure(start,goal,cap,order)
    finally:sys.settrace(None)
    assert path==m.reconfigure(start,goal,cap,order)
    assert path[0]==start and path[-1]==goal and len(path)==2*len(actions)+1
    # Independent reconstruction, not a call to stock edit/transfer.
    for index,h in enumerate(path):
        assert set().union(*h)==set(order) and all(len(row)<=c for row,c in zip(h,cap))
        if index: assert sum(len(x^y) for x,y in zip(path[index-1],h))==1
    for k,a in enumerate(actions):
        x,i,j=a["label"],a["src"],a["dst"]
        B,M,E=path[2*k:2*k+3]
        assert a["before"]==[sorted(row) for row in B] and a["after"]==[sorted(row) for row in E]
        assert x in B[i] and x not in B[j] and x in M[i]&M[j] and x not in E[i] and x in E[j]
        assert all(len(set().union(*h))==sum(map(len,h)) for h in (B,E))
        if not a["main"]:
            assert [r for r in range(len(B)) if len(B[r])<cap[r]]==[j]
    return actions

def pair(local,y,sites):
    if local:
        p=[{0},{y},{4},{1,5-y}];g=[{2},{0},{1,4},{3}];cap=[1,1,2,2];k=5
    else:
        p=[{0},{y},{3},{3-y}];g=[{2},{0},{1,3},set()];cap=[1,1,2,1];k=4
    actions=reconfig([p[i] for i in sites],[g[i] for i in sites],[cap[i] for i in sites],list(range(k)))
    for a in actions:
        a["src"],a["dst"]=sites[a["src"]],sites[a["dst"]]
        for name in ("before","after"):a[name]=[a[name][sites.index(i)] for i in range(4)]
    return actions

def rank_and_incidence(roots,k):
    P=set(range(k))
    rank=next(s for s in range(1,k+1) if any(all(set(H)&root for root in roots) for H in combinations(P,s)))
    return rank,sum(k-len(root) for root in roots)

def small_rank_check():
    domain=[set(s) for n in range(1,4) for s in combinations(range(3),n)]
    count=0;valid=[]
    for roots in product(domain,repeat=4):
        rank,inc=rank_and_incidence(roots,3)
        if rank>=3:
            assert inc>=5
            valid.append(inc)
        count+=1
    proposed=rank_and_incidence([{0,1},{0,2},{1,2},{0,1}],3)
    assert proposed==(2,4) and min(valid)==6 and count==2401
    return dict(tables=count,high_rank=len(valid),tight_min_complement_incidence=min(valid),proposed_rank=2)

def run():
    nominal={};count=0
    for sites in permutations(range(4)):
        for local in (False,True):
            arm0,arm1=[pair(local,y,sites) for y in ((2,3) if local else (1,2))]
            for y,A in zip(((2,3) if local else (1,2)),(arm0,arm1)):
                assert [(a["main"],a["selected"],a["src"],a["dst"],a["label"]) for a in A[:2]]==[
                     (False,0,1,2,y),(True,0,0,1,0)]
                assert set(A[1]["after"][2])=={4 if local else 3,y}
                if local:
                    a=A[2]
                    assert not a["main"] and (a["selected"],a["src"],a["dst"],a["label"])==(1,2,0,y)
                    target={1,4}
                    assert set(a["before"][2])-target=={y}
                    assert (A[3]["main"],A[3]["selected"],A[3]["dst"])==(True,1,2)
            if not local:
                assert [A[2]["selected"] for A in (arm0,arm1)]==[2,1]
            assert arm0[-1]["after"]==arm1[-1]["after"]
            count+=2
            if sites==(0,1,2,3):nominal["local" if local else "selected"]=[arm0,arm1]
    return dict(nominal=nominal,arm_replays=count,all_bin_orders=True,labels_fixed=True,small_rank_check=small_rank_check())
if __name__=="__main__":print(json.dumps(run(),sort_keys=True))
