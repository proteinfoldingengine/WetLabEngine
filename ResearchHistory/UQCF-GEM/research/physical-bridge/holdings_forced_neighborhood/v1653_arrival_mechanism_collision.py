"""Four-arm collision of receiver-visible histories across stock arrival phases."""
from v1653_origin_collision import *
import cover

MASKS=(1,3,33,35)
INITIAL=[[799,m,2049,99,1441] for m in MASKS]

def root(a): return [s(a,c) for c in CHILDREN]

def root_gain_phase(st, O, result):
    Pset=set(O)
    # Recover the actual cover phase as a separate interface replay, then
    # byte-for-state compare its whole projected trajectory to the original
    # stock run. No phase flag is fed back into the receiver.
    before=root(st)
    target=[set(t) for t in p.palettes(O,[W[c] for c in CHILDREN],Q[0])]
    bs=[Pset-r for r in before]
    cap=[len(Pset)-W[c] for c in CHILDREN]
    cout=cover.reconfigure(bs,[Pset-t for t in target],cap,O)
    phases=[([Pset-B for B in v]) for v in cout]
    stock_projection=[]
    for a in result[0]:
        q=root(a)
        if not stock_projection or stock_projection[-1]!=q:stock_projection.append(q)
    assert phases==stock_projection
    dup_count=sum(map(len,bs))-len(Pset)
    assert all(sum(len(a^b) for a,b in zip(z,w))==1 for z,w in pairwise(cout))
    assert all(sum(map(len,z))==sum(map(len,bs))-i for i,z in enumerate(cout[:dup_count+1]))
    assert len(set.union(*cout[dup_count]))==sum(map(len,cout[dup_count]))==len(Pset)
    first=next((i for i,(u,v) in enumerate(pairwise(cout),1) if 1 in u[2] and 1 not in v[2]),None)
    if first is None:return 'none',None
    if first<=dup_count:return 'duplicate removal',first
    # Final target filling only adds complement members. Thus a later
    # complement removal is necessarily an owner relocation's delete half.
    return 'owner relocation',first

def main():
    assert len({tuple(tuple(sorted(s(a,i))) for i in (R,U,V)) for a in INITIAL})==1
    assert all(p.coordinate(a,CHILDREN)==Q[0] for a in INITIAL)
    counts=Counter()
    matched=[]
    uses=[]
    ref={}
    for O in permutations(P):
        owners=[owner_for_1(a,O) for a in INITIAL]
        assert owners==[0,1,0,2]
        cases=[stock(a,O) for a in INITIAL]
        assert all(c[0][-1]==cases[0][0][-1] for c in cases)
        phases=[root_gain_phase(a,O,c) for a,c in zip(INITIAL,cases)]
        assert all(name=='duplicate removal' for name,i in phases[:3])
        counts[phases[-1][0]]+=1
        L=[local(c[0]) for c in cases]
        raw=[local(c[0],False) for c in cases]
        cuts=[c[2] for c in cases]
        assert L[0]==L[1]==L[2] and cuts[0]==cuts[1]==cuts[2]
        if L[-1]==L[0]:
            assert phases[-1][0]=='owner relocation'
            assert cuts[-1]==cuts[0]
            counts['all_local_equal']+=1
            counts['any_raw_cross_phase_equal']+=raw[-1] in raw[:3]
            name=''.join(map(str,O))
            matched.append(name)
            if any(y==1 for x,y in cuts[-1]):uses.append(name)
        if O==P:
            assert cuts[:3]==[[(0,1),(4,2)]]*3 and cuts[-1]==[(0,2),(4,1)]
            ref=dict(cuts=cuts,arrival=phases)
    assert counts['owner relocation']==96 and counts['none']==24
    assert counts['all_local_equal']==12 and uses==['32104','32140']
    return dict(counts=counts,matched_orders=matched,use_in_matching=uses,reference=ref)
if __name__=='__main__':print(json.dumps(main(),sort_keys=True))
