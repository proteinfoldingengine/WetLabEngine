"""Different first-missing owners, equal ordered receiver-local state histories."""
from v1653_anonymous_retained_bit import *
from itertools import pairwise

B=([799,33,2049,99,1441],[799,3,2049,99,1441])

def local(path, compress=True):
    L=[]
    for f in path:
        u=tuple(tuple(sorted(s(f,i))) for i in (R,U,V))
        if not compress or not L or L[-1]!=u:L.append(u)
    return L

def owner_for_1(a,order):
    # This exact archive stock routine retains labels on the called child root
    # across the first four recursive calls. Check that directly in their regions.
    for pos,c in enumerate(CHILDREN):
        labels=[j for j in order if j in s(a,c)]
        region=p.vertices(N,c)
        raw=[sum(1<<i for i,k in enumerate(region) if a[j]>>k&1) for j in labels]
        out=p.normalize(raw,T[pos],len(labels),[Q[pos+1]] if T[pos] else [])
        assert all(all(mask&1 for mask in f) for f in out)
    return next(pos for pos,c in enumerate(CHILDREN) if 1 not in s(a,c))

def verify():
    assert [(i,x^y) for i,(x,y) in enumerate(zip(*B)) if x!=y]==[(1,(1<<SOURCE)|(1<<CHILDREN[1]))]
    # The changed row 0 (arity 3) is structurally distinguished from row 1 (arity 2).
    assert len(N[SOURCE])==3 and len(N[CHILDREN[1]])==2
    assert s(B[0],SOURCE)!=s(B[1],SOURCE) and len(s(B[0],SOURCE))+1==len(s(B[1],SOURCE))
    counts=Counter()
    ref=None
    for O in permutations(P):
        assert [owner_for_1(a,O) for a in B]==[0,1]
        r1,r2=[stock(a,O) for a in B]
        h1,h2=[local(x[0]) for x in (r1,r2)]
        assert h1==h2
        assert r1[2]==r2[2]
        assert any(1 in f[0] and 1 not in g[0] for g,f in pairwise(h1))
        assert r1[0][-1]==r2[0][-1]
        counts['local_histories_equal']+=1
        counts['raw_histories_equal']+=local(r1[0],False)==local(r2[0],False)
        counts['label1_used_in_clearance']+=any(y==1 for x,y in r1[2])
        if O==P:
            assert len(h1)==11
            assert r1[2]==[(0,1),(4,2)]
            assert [len(z[0]) for z in (r1,r2)]==[41,43]
            ref=dict(local_history=h1,clearances=r1[2],full_frame_counts=[41,43])
    assert counts['local_histories_equal']==120 and counts['raw_histories_equal']==0
    return dict(counts=counts,reference=ref)
if __name__=='__main__':print(json.dumps(verify(),sort_keys=True))
