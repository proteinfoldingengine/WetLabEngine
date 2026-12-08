"""Exact stock two-clearance lineage and matched-cut causal check."""
import hashlib,json,sys
from itertools import combinations,permutations,product
from pathlib import Path
root=next(x for x in Path(__file__).resolve().parents if (x/"ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary").is_dir())
arch=root/"ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary"
for n,h in dict(producer="0501a1b32c0a660646ff95ecbb8a37a8f2e04b80",cover="7680cbacb22eac984f5377ad0b679e95b4632785",feasibility="9e995e21c9a477034a2fd4be615e28a2551b0bf9",verifier="54e23706c170d0bb82c1b78161290145b6b99af7",coverage="e90576a0285357f62ca2f9d9cac872b2a226e823").items():
    b=(arch/(n+".py")).read_bytes()
    assert hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==h
sys.path.insert(0,str(arch))
import producer as p,verifier as v,cover
T=((),(),((),()),((),()));Q=[3,2,2];N=p.layout(T);P=set(range(4));END=[27,45,193,321]
A=((0,1,2),(0,1,3),(2,3),(1,))
def holds(S,z): return {i for i,b in enumerate(S) if b&(1<<z)}
def build(C):
    s=[1]*4
    for i,bin0 in zip(N[0],C):
        hold=sorted(P-set(bin0))
        for z in hold:s[z]|=1<<i
        for j,z in zip(N[i],hold):s[z]|=1<<j
    return s
def show(S):return [sorted(P-holds(S,j)) for j in N[0]]
def trace(S):
    edits=[];comp=[]
    def observer(f,event,arg):
        if event=="call" and f.f_code is p.clear_role.__code__:
            assert f.f_back.f_code is p.lift_root_path.__code__ and f.f_back.f_back.f_code is p.normalize_four.__code__
            d=f.f_locals;edits.append([d["child"],d["x"],d["y"],d["state"][:]])
        if event=="return" and f.f_code is cover.reconfigure.__code__:
            assert f.f_back.f_code is p.normalize_four.__code__
            comp.extend([sorted(b) for b in z] for z in arg)
        return observer
    sys.settrace(observer)
    try:path=p.normalize(S,T,4,Q)
    finally:sys.settrace(None)
    assert p.normalize(S,T,4,Q)==path
    assert v.path_check(T,4,Q,path,S,END)==1
    projected=[]
    for s in path:
        q=show(s)
        if not projected or q!=projected[-1]:projected.append(q)
    assert projected==comp
    return edits,comp,path
def probe(before,s):
    assert holds(before,7)=={1} and holds(before,8)=={2} and holds(before,6)=={1,2,3}
    changed=before[:];changed[1]&=~128;changed[3]|=128
    # Compare exact same root start, active width and parent deletion. Leaf 7 alone differs prior to the cut.
    xp=[holds(before,i) for i in N[0]]
    assert [holds(changed,i) for i in N[0]]==xp
    xx=[b.copy() for b in xp];xx[-1].remove(1)
    output=[]
    for src in (before,changed):
        events=[];r=p.lift_root_path(src,T,Q,[xp,xx],list(range(4)),events)
        assert all(z==[2,2,2] for z in [v.profile_check(T,4,q) for q in r[:-1]])
        assert v.profile_check(T,4,r[-1])==[3,2,2]
        assert all(sum((a^b).bit_count() for a,b in zip(x,y))==1 for x,y in zip(r,r[1:]))
        output.append((r,events))
    assert output[0][0]==s and len(s)==4
    assert [x[1] for x in output]==[[dict(kind="fixed_root_clearance",child=6,x=1,y=3)],[]]
    assert output[0][0][-1]==output[1][0][-1] and len(output[1][0])==2
    return output
def run():
    dirs=[[tuple(a) for n in range(m+1) for a in combinations(range(4),n)] for m in (3,3,2)]
    adm=set()
    for C in product(*dirs):
        # Independent direct hitting test, not a comparison of owner-cache ranks.
        S=build([*C,(1,)])
        rh=[holds(S,i) for i in N[0]]
        rank=next(j for j in range(1,5) if any(all(set(t)&r for r in rh) for t in combinations(range(4),j)))
        if rank>=3:adm.add((*C,(1,)))
    formula={(tuple(sorted(P-{a})),tuple(sorted(P-{b})),tuple(sorted({a,b})),(1,)) for a,b in permutations(range(4),2)}
    assert adm==formula and len(adm)==12
    nominal=None; observed=[]
    for C in sorted(adm):
        s=build(C);assert [holds(s,j) for j in (6,7,8)]==[{0,2,3},{0},{2}]
        events,comps,path=trace(s)
        rr=[]
        for f in comps:
            if not rr or rr[-1]!=f[-1]:rr.append(f[-1])
        assert rr==[[1],[],[0],[0,1]]
        ev=[e for e in events if e[0]==6]
        assert [e[:3] for e in ev]==[[6,0,1],[6,1,3]]
        i=path.index(ev[0][3]);j=path.index(ev[1][3])
        assert [[holds(f,7) for f in path[i:i+4]],[holds(f,7) for f in path[j:j+4]]]==[
             [{0},{0,1},{1},{1}],[{1},{1,3},{3},{3}]]
        assert all(holds(f,7)=={1} for f in path[i+2:j+1])
        assert any(1 in holds(f,6) and holds(f,7)=={0} for f in path[:i])
        assert holds(path[-1],7)=={2} and holds(path[-1],8)=={3}
        observed.append(dict(C=C,clear_start_frames=[i,j],path_frames=len(path)))
        if C==A:
            nominal=dict(path=path,complement_path=comps,replay_probe=probe(ev[1][3],path[j:j+4]))
    assert nominal and len(observed)==12
    return dict(admitted=observed,nominal=nominal)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True))
