"""Trace true M1 leg-local calls; never treat the materialized clip as execution."""
from itertools import combinations, combinations_with_replacement, permutations
import json,sys
import m4_unlabeled_topology as still
from mechanisms import packet_family
from model import Path,plain,state,tau

def cover_family(H,k):
    for n in range(1,k+1):
        family={frozenset(w) for w in combinations(range(k),n) if all(set(w)&row for row in H)}
        if family:return family
    raise AssertionError("every row nonempty")

def actual(source,renaming=tuple(range(4)),order=tuple(range(4))):
    H=[[0],[3],[source],[1,3]]
    rows=[sorted(renaming[j] for j in H[i]) for i in order]
    rec=order.index(3)
    c=still.case("M1","layers",4,[1]*4,1,rows,{"peak":3})
    pcs,tgs=[],[]
    def tracer(f,event,arg):
        code=f.f_code
        if code is Path.packet.__code__ and f.f_back.f_code is packet_family.__code__:
            d=f.f_locals; p=d["self"]
            if event=="call":
                pcs.append({"pair":[d["x"],d["y"]],"before":plain(p.last),"actions":[]})
            elif event=="return":pcs[-1]["after"]=plain(p.last)
            return tracer
        if (code is Path.toggle.__code__ and f.f_back.f_code is Path.packet.__code__
            and f.f_back.f_back.f_code is packet_family.__code__):
            d=f.f_locals; p=d["self"]
            if event=="call":
                assert d["add"]
                pcs[-1]["actions"].append([d["i"],d["x"],d["x"] in p.last[d["i"]],len(p.vertices)])
            elif event=="return":
                a=pcs[-1]["actions"][-1]
                a[3]=len(p.vertices)-a[3]
            return tracer
        return None
    sys.settrace(tracer)
    try:result=still.produce(c)
    finally:sys.settrace(None)
    assert result["status"]=="PASS" and not still.verify_record(c,result)
    assert result==still.produce(c)
    C,=cover_family(state(rows),4)
    lo,mid,hi=sorted(C)
    assert [p["pair"] for p in pcs]==[[lo,mid],[lo,hi],[hi,mid],[hi,lo]]
    for j,packet in enumerate(pcs):
        D=state(packet["before"]); E=state(packet["after"])
        x,y=packet["pair"]
        assert cover_family(E,4)=={w-{y} for w in cover_family(D,4) if x in w and y in w}
        assert E==tuple(row|{x} if y in row else row for row in D)
        assert packet["actions"]==[[i,x,x in row,int(x not in row)]
                                   for i,row in enumerate(D) if y in row]
        if j in (1,3): assert all(x in row for row in E)
    return pcs,rec,result

def intervention(p,rec,x):
    before=state(p["before"]); target,donor=p["pair"]
    assert target==x and donor in before[rec]
    alt=list(before)
    alt[rec]=before[rec]^{x}
    assert cover_family(alt,4)==cover_family(before,4)
    r=Path(alt);r.packet(target,donor)
    out=state(p["after"])
    assert r.last==out
    count_delta=(len(r.vertices)-1)-sum(a[3] for a in p["actions"])
    assert count_delta==(1 if x in before[rec] else -1)
    return count_delta

def run():
    early,i,A=actual(1);late,j,B=actual(2)
    assert i==j==3
    assert early[0]["before"][i]==late[0]["before"][i]==[1,3]
    assert early[0]["after"][i]==[0,1,3] and late[0]["after"][i]==[1,3]
    assert early[1]["pair"]==late[1]["pair"]==[0,3]
    read=lambda p,i: next(a for a in p["actions"] if a[0]==i)
    assert read(early[1],i)==[i,0,True,0] and read(late[1],i)==[i,0,False,1]
    assert early[1]["after"][i]==late[1]["after"][i]==[0,1,3]
    assert [intervention(early[1],i,0),intervention(late[1],i,0)]==[1,-1]
    assert all([v[i] for v in cert["path"]][0]==[0,1,3] for cert in (A,B))
    # Real producer for all 24 label orders and all 24 nominal row orders (separate sweeps).
    read_cases=0
    for pi in permutations(range(4)):
        for s in (1,2):
            actual(s,pi)
            read_cases+=1
    for order in permutations(range(4)):
        u,i,_=actual(1,order=order);v,j,_=actual(2,order=order)
        assert i==j and read(u[1],i)[2:]==[True,0] and read(v[1],i)[2:]==[False,1]
        assert u[1]["after"][i]==v[1]["after"][i]
        read_cases+=2
    tables=pairs=0
    for h in combinations_with_replacement(range(1,16),3):
        H=state([[i for i in range(4) if m>>i&1] for m in h])
        Fam=cover_family(H,4)
        tables+=1
        for x,y in {xy for w in Fam for xy in permutations(w,2)}:
            P=Path(H);P.packet(x,y)
            assert cover_family(P.last,4)=={w-{y} for w in Fam if x in w and y in w}
            pairs+=1
    return dict(early=early[:2],late=late[:2],same_final_receiver=early[1]["after"][3],
                guard_toggles_intervention=[1,-1],stock_arm_replays=read_cases+2,
                small_cover_tables=tables,small_cover_pairs=pairs)
if __name__=="__main__": print(json.dumps(run(),sort_keys=True))
