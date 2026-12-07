"""Frozen paired v16.53 wrapper and same-cut intervention."""
import hashlib,json,sys
from pathlib import Path
base=next(x for x in Path(__file__).resolve().parents if (x/"ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary").is_dir())
arch=base/"ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary"
for n,h in dict(producer="0501a1b32c0a660646ff95ecbb8a37a8f2e04b80",cover="7680cbacb22eac984f5377ad0b679e95b4632785",feasibility="9e995e21c9a477034a2fd4be615e28a2551b0bf9",verifier="54e23706c170d0bb82c1b78161290145b6b99af7",coverage="e90576a0285357f62ca2f9d9cac872b2a226e823").items():
    raw=(arch/(n+".py")).read_bytes()
    assert hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==h
sys.path.insert(0,str(arch))
import producer as p, verifier as v, cover
T=(((),()),((),()),(),()); Q=[3,2,2]; N=p.layout(T); P=set(range(4))
STARTS=[[129,263,59,83],[49,263,139,83]]
def holds(S,j): return [x for x,z in enumerate(S) if z&(1<<j)]
def trace(S):
    rootpath=[]; transfers=[]; clears=[]
    def spy(f,e,a):
        if f.f_code is cover.reconfigure.__code__ and e=="return":
            assert f.f_back.f_code is p.normalize_four.__code__
            rootpath.extend([sorted(b) for b in row] for row in a)
        if e=="call" and f.f_code.co_name=="transfer" and f.f_back.f_code is cover.reconfigure.__code__:
            d=f.f_locals; z=f.f_back.f_locals
            transfers.append([len(z["path"]),z["x"],d["x"],z["owners"][d["x"]],d["j"],[sorted(x) for x in z["bins"]]])
        if e=="call" and f.f_code is p.clear_role.__code__:
            assert f.f_back.f_code is p.lift_root_path.__code__ and f.f_back.f_back.f_code is p.normalize_four.__code__
            d=f.f_locals
            clears.append([d["child"],d["x"],d["y"],list(d["state"])])
        return spy
    sys.settrace(spy)
    try:path=p.normalize(S,T,4,Q)
    finally:sys.settrace(None)
    end=[55,91,129,257]
    assert path==p.normalize(S,T,4,Q) and v.path_check(T,4,Q,path,S,end)==1
    # Every complement vertex is really projected from the wrapper's actual primitive path.
    r=[]
    for f in path:
        vtx=[sorted(P-set(holds(f,j))) for j in N[0]]
        if not r or r[-1]!=vtx:r.append(vtx)
    assert r==rootpath
    return path,transfers,clears,rootpath
def intervention(state,remove):
    before=list(state)
    if remove:before[0]&=~2
    start=[set(holds(before,j)) for j in N[0]]
    end=[s.copy() for s in start];end[0].remove(2)
    trace=[]
    path=p.lift_root_path(before,T,Q,[start,end],list(range(4)),trace)
    assert all(v.profile_check(T,4,s)==[2,2,2] for s in path)
    assert all(sum((x^y).bit_count() for x,y in zip(s,t))==1 for s,t in zip(path,path[1:]))
    assert len(trace)==1
    return trace[0],path
def run():
    entries=[trace(s) for s in STARTS]
    p0,a0,c0,h0=entries[0];p1,a1,c1,h1=entries[1]
    assert [s&14 for s in STARTS[0]]==[s&14 for s in STARTS[1]]==[0,6,10,2]
    for path in (p0,p1):
        assert holds(path[6],1)==[1,2,3] and holds(path[7],1)==[0,1,2,3]
        assert holds(path[6],7)==holds(path[7],7)
        assert holds(path[7],3)==[2]
    # Parent root node 7 (bin2) loses positive 0 at step 6, before node1 gains it.
    assert N[0]==[1,4,7,8]
    assert 0 in holds(p0[5],7) and 0 not in holds(p0[6],7)
    assert 0 in holds(p1[5],7) and 0 not in holds(p1[6],7)
    assert [a[:5] for a in a0]==[[6,0,0,0,2],[8,1,2,2,0],[10,1,1,1,2],[12,3,3,2,0]]
    assert [a[:5] for a in a1]==[[6,0,0,0,2],[8,1,1,1,2],[10,2,2,1,0],[12,3,3,2,0]]
    a=a0[1]; bins=a[5];cap=[2,2,3,3]
    assert [j for j,B in enumerate(bins) if len(B)<cap[j]]==[0,1,3]
    assert 2 in bins[2] and c0[0][:3]==c1[0][:3]==[1,2,0]
    assert holds(p0[12],3)==[0] and holds(p1[9],3)==[2]
    assert p0[7]==c0[0][3] and p1[9]==c1[0][3] and p0[-1]==p1[-1]
    original,base=intervention(c0[0][3],False)
    alt,fallback=intervention(c0[0][3],True)
    assert original["y"]==0 and alt["y"]==3
    assert base==p0[7:11] and holds(fallback[-1],3)==[3]
    return dict(stock=entries,known_cut_control=[base,fallback],capacities=cap,spare_slots_after_dedup=6)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True))
