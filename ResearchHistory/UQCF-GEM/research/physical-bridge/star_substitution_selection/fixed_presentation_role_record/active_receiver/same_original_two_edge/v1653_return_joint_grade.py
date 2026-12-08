"""Apply the archived joint reader to grades carried along complete stock paths."""
from collections import Counter
from functools import reduce
from itertools import permutations
import hashlib
import json
import operator
from p1_joint_grade_reader_boundary import load, v23_grade_functions
from v1653_stock_arrival_pair import binary, leaf, producer, verifier, edit_stream, root
from v1653_equal_amount_sources import fixture

archive = root / 'demos'
def checked(name, digest):
    path = archive / name / 'engine.py'
    data = path.read_bytes()
    assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest() == digest
    return path

grade = v23_grade_functions(checked('v16.23-overlap-descent','b18f52109ccff9c7dc77542d3b8f3e5d5989102a'))
p1 = load('return_p1',checked('v16.25-pruning-refinement-closure','e9c576a2590c8e16812f1b3fa0436111e3648f1c'))

def members(mask,n):
    return tuple(i for i in range(n) if mask >> i & 1)

def basis(n,site):
    return tuple(int(v == site) for v in range(n))

def stock(tree,profile,h):
    path = producer.normalize(h,tree,len(h),profile)
    end = verifier.model(tree,profile,len(h))[2]
    peak = verifier.path_check(tree,len(h),profile,path,h,end)
    return path,peak

def read(tree,path,source,offsets,positive=True):
    ch,par,_ = verifier.topology(tree)
    p = tuple(par.get(i,-1) for i in ch)
    n = len(p)
    universe = tuple(range(n))
    def views(h):
        return tuple(members(row,n) for row in h)
    current = views(path[0])
    values = [p1.push_between(p,universe,v,source) for v in current]
    subtotal = list(source)
    for v in reversed(range(1,n)):
        subtotal[p[v]] += subtotal[v]
    persistent = list(path[0])
    out = {}
    for i,h in enumerate(path):
        nxt = views(h)
        if i:
            j, = [k for k in range(len(h)) if current[k] != nxt[k]]
            if len(nxt[j]) < len(current[j]):
                values[j] = p1.push_between(p,current[j],nxt[j],values[j])
            else:
                retained = dict(zip(current[j],values[j]))
                values[j] = tuple(retained.get(v,0) for v in nxt[j])
            current = nxt
            persistent = [x & y for x,y in zip(persistent,h)]
        if i not in offsets:
            continue
        occupied = reduce(operator.or_,persistent)
        mixed = occupied & reduce(operator.or_,[row & ~k for row,k in zip(h,persistent)])
        refused = any(subtotal[v] for v in members(mixed,n))
        try:
            reconstructed = grade['glue_many'](p,current,values,positive=positive)
        except ValueError as exc:
            assert refused and str(exc)=='incompatible overlap sources'
            reconstructed = None
        else:
            assert not refused
            keep = members(occupied,n)
            expected = dict(zip(keep,p1.push_between(p,universe,keep,source)))
            assert reconstructed == tuple(expected.get(v,0) for v in universe)
        data = tuple(tuple(dict(zip(view,x)).get(v,0) for v in universe)
                     for view,x in zip(current,values))
        out[i] = (reconstructed,data,tuple(persistent),mixed)
    return out

def repeated_cut():
    tree,profile,h,(_,r,d),_,_ = fixture(8,(0,1,2,3))
    path,peak = stock(tree,profile,h)
    cuts = [i for i,e in enumerate(edit_stream(path)) if e==(d,2,False)]
    a,b = cuts
    assert (a,b,r,d) == (21,69,2,6) and path[a:a+2] == path[b:b+2] and peak == 0
    n = len(producer.layout(tree))
    inside = set(producer.vertices(producer.layout(tree),d))
    hits = Counter()
    for origin in range(n):
        s = basis(n,origin)
        snapshots = read(tree,path,s,[a,b,a+1,b+1])
        first,second = snapshots[a],snapshots[b]
        assert first[0] == s and first[3] == 0 and second[3] == 1<<d
        assert snapshots[a+1][:2] == snapshots[b+1][:2] and snapshots[b+1][0] == s
        diffs = {(j,v): y-x for j,(row,row2) in enumerate(zip(first[1],second[1]))
                 for v,(x,y) in enumerate(zip(row,row2)) if x!=y}
        assert diffs == ({(2,d):-1,(2,r):1} if origin in inside else {})
        assert second[0] == (None if origin in inside else s)
        hits['refused' if second[0] is None else 'accepted'] += 1
    # A fixed inner source tests every ordered nonempty subset of the four views.
    point = read(tree,path,basis(n,d),[a,b])
    nodes,par,_ = verifier.topology(tree)
    parents = tuple(par.get(v,-1) for v in nodes)
    ordered = 0
    for size in range(1,5):
        for order in permutations(range(4),size):
            for i in (a,b):
                views = [members(path[i][j],n) for j in order]
                vals = [[point[i][1][j][v] for v in view] for j,view in zip(order,views)]
                should_refuse = i==b and {0,2} <= set(order)
                try:
                    grade['glue_many'](parents,views,vals,positive=True)
                except ValueError as exc:
                    assert should_refuse and str(exc)=='incompatible overlap sources'
                else:
                    assert not should_refuse
            ordered += 1
    assert ordered == 64
    # A signed source within the subtree with net zero remains reconstructible.
    signed = [0]*n
    signed[d],signed[d+1] = 1,-1
    assert read(tree,path,signed,[b],False)[b][0] == tuple(signed)
    return dict(precut_offsets=cuts,stock_edits=len(path)-1,sites=n,peak=peak,
                second_visit_points=dict(hits),mixed_site=d,changed_grade_role=2,ordered_subcovers=ordered)

def q3_control():
    tree=(binary,leaf,(leaf,leaf,leaf),leaf)
    profile=[3,2,2]
    a,ap=stock(tree,profile,[369,23,171,513])
    b,bp=stock(tree,profile,[369,7,171,513])
    assert a[23:] == b[18:] and (ap,bp)==(1,1)
    for site in range(10):
        s=basis(10,site)
        left=read(tree,a,s,range(19,len(a)))
        right=read(tree,b,s,range(18,len(b)))
        assert left[19][1:] == right[18][1:]
        assert left[19][2] == (17,7,161,513)
        assert all(left[i]==right[i-5] for i in range(23,len(a)))
    return dict(precut=[19,18],convergence=[23,18],common_frames=len(b)-18,point_sources=10)

def shifted_unit_control():
    # Explicitly prepared legal loop. The two roles each relinquish leaf 1 once.
    tree=binary
    profile=[1]
    h=[7,7]
    loop=[h,[5,7],h,[7,5],h]
    suffix,peak=stock(tree,profile,h)
    assert verifier.path_check(tree,2,profile,loop+suffix[1:],h,suffix[-1])==peak==0
    s=basis(3,1)
    observations=read(tree,loop,s,[0,2,4])
    assert [observations[i][0] for i in (0,2,4)] == [s,None,basis(3,0)]
    return dict(return_offsets=[0,2,4],joint_answers=['leaf 1','refused','root'])

if __name__=='__main__':
    print(json.dumps(dict(repeated_stock_cut=repeated_cut(),q3=q3_control(),
                          prepared_loop=shifted_unit_control()),indent=2))
