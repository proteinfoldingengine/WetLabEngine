"""A stock two-leaf M9 receiver retains order, but not an anonymous distinction."""
from itertools import combinations
from pathlib import Path
import json,sys

D=next(p for p in Path(__file__).resolve().parents if (p/"demos").is_dir())/"demos"/"v16.54-parent-support-connectivity"
sys.path.insert(0,str(D))
from mechanisms import produce
from universe import case
from verifier import verify_record,verify_nested

K=tuple(range(9))
P,Z=4,3
T=(11,55,25,33,258,192,192,192)
def labels(s):
    return [i for i in K if s&(1<<i)]
def bits(s):
    return sum(1<<i for i in s)
def minimum_cover(s):
    for t in range(1,len(K)+1):
        for a in combinations(K,t):
            if all(b&bits(a) for b in s):
                return a
    raise AssertionError("no cover")

def lift_sets(path):
    """Reconstruct live leaf origins independently from parent rows."""
    active=[labels(row)[:2] for row in path[0]]
    writes=[]
    for j,(past,frame) in enumerate(zip(path,path[1:]),1):
        row,=(i for i,(a,b) in enumerate(zip(past,frame)) if a!=b)
        assert (past[row]^frame[row]).bit_count()==1
        for leaf,x in enumerate(active[row]):
            if not frame[row]&(1<<x):
                y=min(set(labels(past[row]))-set(active[row]))
                assert frame[row]&(1<<y)
                active[row][leaf]=y
                writes.append((j,row,leaf,x,y))
    return writes,active

def stock(z):
    H=(43,55,24,z,40,192,192,192)
    c=case("M9","native",9,[2]*8,3,list(map(labels,H)),
           {"shift":4,"reversal":0,"target":list(map(labels,T))},h=2,N=4)
    r=produce(c)
    assert r["status"]=="PASS" and not verify_record(c,r)
    p=r["facts"]["parent_record"]
    raw=[tuple(map(bits,s)) for s in p["facts"]["preliminary_path"]]
    out=[tuple(map(bits,s)) for s in p["path"]]
    assert raw[0]==out[0]==H and raw[-1]==out[-1]==T
    assert p["facts"]["target_order"]==list(range(8))
    assert all(not s[P]&1 for s in raw)
    boundaries=r["facts"]["parent_boundaries"]
    writes,last=lift_sets(out)
    path=r["nested_path"]
    for j,row,leaf,x,y in writes:
        child=r["nodes"][0][row]
        leaf=r["nodes"][child][leaf]
        i=boundaries[j-1]
        assert path[i][leaf]==[x] and path[i+1][leaf]==sorted([x,y]) and path[i+2][leaf]==[y]
        assert {a for a,(b,c) in enumerate(zip(path[i],path[i+2])) if b!=c}=={leaf}
        assert boundaries[j]==i+3
    assert len(writes)==len(r["facts"]["clearance"])
    assert all([path[-1][j][0] for j in r["nodes"][i]]==v for i,v in zip(r["nodes"][0],last))
    return r,raw,out,writes,p["facts"]["layers"]

def run():
    a,ar,ap,aw,al=stock(21)
    b,br,bp,bw,bl=stock(5)
    assert not al and bl==[{"peak":4,"before":9,"after":11}]
    assert all(len(minimum_cover(s))==3 for s in ar)
    assert [i for i,s in enumerate(br) if len(minimum_cover(s))==4]==[3,4,5]
    assert all(minimum_cover(br[i])[:2]==(0,1) for i in [3,4,5])
    assert [{i for i,(x,y) in enumerate(zip(ar[j],br[j])) if x!=y} for j in range(7)]==[{Z}]*7
    assert all(s[P] in (299,291,259) for s in bp[3:8])
    pa,pb=[[(j,l,x,y) for j,p,l,x,y in w if p==P] for w in (aw,bw)]
    assert pa==[(3,0,3,1),(4,1,5,8)]
    assert pb==[(4,0,3,0),(5,1,5,1),(8,0,0,8)]
    assert all([e[-2:] for e in lift_sets(raw)[0] if e[1]==P]==[(3,1),(5,8)] for raw in [ar,br])
    ai,bi,ae,be=a["nested_path"][0],b["nested_path"][0],a["nested_path"][-1],b["nested_path"][-1]
    assert [j for j,(x,y) in enumerate(zip(ai,bi)) if x!=y]==[10]
    child=a["nodes"][0][P]
    l,r=a["nodes"][child]
    assert (l,r)==(14,15) and ai[l]==bi[l]==[3] and ai[r]==bi[r]==[5]
    assert ae[l]==[1] and ae[r]==[8] and be[l]==[8] and be[r]==[1]
    assert [j for j,(x,y) in enumerate(zip(ae,be)) if x!=y]==[l,r]
    perm=list(range(len(ae)));perm[l],perm[r]=r,l
    assert {tuple(sorted((perm[i],perm[j]))) for i,ns in enumerate(a["nodes"]) for j in ns}=={(i,j) for i,ns in enumerate(a["nodes"]) for j in ns}
    assert [be[i] for i in perm]==ae
    bad=[[list(s) for s in v] for v in b["nested_path"]]
    bad[-1][l]=[0]
    assert "native nesting" in verify_nested(bad,b["nodes"],b["targets"],9)
    return dict(writes={21:pa,5:pb},receiver_leaf_indices=[l,r],final_values={21:[1,8],5:[8,1]},
                terminal_anonymous_same=True,peak_frames=[3,4,5])
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
