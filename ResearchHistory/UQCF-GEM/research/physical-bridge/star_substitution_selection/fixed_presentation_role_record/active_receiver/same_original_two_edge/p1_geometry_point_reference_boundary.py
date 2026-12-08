"""Exact rooted response and archived nearest-work diagnostics on one receiver."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import hashlib, importlib.util, json, sys
import sympy as sp

EXTRA={
 "v16.22-response-selection-closure/engine.py":"9b71ce47bbef83132f00270f8a9a19e7721864d6",
 "v15.40-global-balance-geometry-specificity/response_geometry.py":"9128c24b695c1b539ac60dc93aeaf0bd4795c57b",
}
def load(path,name):
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec)
    sys.modules[name]=module
    spec.loader.exec_module(module)
    return module
def run(base):
    for p,oid in EXTRA.items():
        raw=(base/p).read_bytes()
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==oid
    relay=load(Path(__file__).with_name("p1_exact_return_graded_relay.py"),"relay_stock")
    stock=relay.run(base)
    assert stock["path"][:2]==[[95,47],[95,63]]
    mod=load(base/"v16.22-response-selection-closure/engine.py","unit_green")
    old=load(base/"v15.40-global-balance-geometry-specificity/response_geometry.py","nearest_work")
    push=relay.load_grade(base/"v16.23-overlap-descent/engine.py")["push"]
    parent=(-1,0,1,1,1,0,0); V=tuple(range(7))
    view=lambda mask:tuple(v for v in V if mask>>v&1)
    p=lambda v:tuple(F(j==v) for j in V)
    def combination(*terms):
        return tuple(sum((F(w)*row[i] for w,row in terms),F(0)) for i in V)
    def source(a):
        return combination((1-a,p(1)),(a,p(4)))
    @lru_cache(None)
    def solver(mask):
        Y=view(mask); names={v:i for i,v in enumerate(Y)}
        pr=tuple(-1 if v==0 else names[parent[v]] for v in Y)
        return Y,mod.root_laplacian(pr).inv()
    def geom(mask,labels,grades):
        Y,K=solver(mask)
        J=[push(parent,V,Y,g)[1:] for g in grades]
        phi=[tuple(F(x) for x in K*sp.Matrix(j)) for j in J]
        out=old.construct_response_geometry(labels,J,phi)
        for i,j in combinations(range(len(J)),2):
            g=[x-y for x,y in zip(grades[i],grades[j])]
            def desc(x,z):
                while x>=0 and x!=z:x=parent[x]
                return x==z
            independent=sum((sum(g[v] for v in V if desc(v,z)))**2 for z in Y[1:])
            assert out.work[i][j]==independent
        return out
    def report(z):
        return {"valid":old.metric_passes(z),"nearest":sorted(tuple(sorted(e)) for e in z.neighbors),
                "work":[[str(x) for x in row] for row in z.work]}
    points=view(63)
    z=geom(63,points,tuple(p(i) for i in points))
    assert old.metric_passes(z) and z.neighbors==frozenset(frozenset((v,parent[v])) for v in points if v)
    full=[]
    for a in (F(1,8),F(3,16),F(1,4),F(1,2),F(7,8)):
        g=geom(63,(*points,7),(*(p(i) for i in points),source(a)))
        assert not g.triangle and g.separated
        full.append(str(a))
    for g0 in (combination((F(1,2),p(2)),(F(1,2),p(5))),
               combination((F(1,3),p(1)),(F(1,3),p(3)),(F(1,3),p(5)))):
        assert not geom(63,(*points,7),(*(p(i) for i in points),g0)).triangle
    point_pairs=[]
    for q,r in combinations(points,2):
        vals=[geom(63,(7,q,r),(source(a),p(q),p(r))) for a in (F(1,8),F(3,16),F(1,4),F(7,8))]
        if 4 in (q,r):
            assert all(not g.triangle and g.separated for g in vals)
        else:
            assert all(old.metric_passes(g) for g in vals)
            assert len({z.neighbors for z in vals})==1
        point_pairs.append({"pair":[q,r],"first":report(vals[0]),"last":report(vals[-1])})
    sibling=combination((F(1,2),p(2)),(F(1,2),p(3)))
    L=combination((F(1,2),p(1)),(F(1,2),sibling))
    R=combination(*((F(1,4),z) for z in (p(1),sibling,p(4),p(5))))
    assert all(z[2]==z[3] for z in (L,R))
    regs=[]
    for a in (F(0),F(1,8),F(3,16),F(1,4)):
        before=geom(47,(0,1,2),(source(a),L,R))
        after=geom(63,(0,1,2),(source(a),L,R))
        assert old.metric_passes(before) and old.metric_passes(after)
        assert [before.work[i][j] for i,j in ((0,1),(0,2),(1,2))]==[F(1,8),F(5,32),F(5,32)]
        assert [after.work[i][j] for i,j in ((0,1),(0,2),(1,2))]==[a*a+F(1,8),(a-F(1,4))**2+F(5,32),F(7,32)]
        expected=[(0,1)] if a<F(3,16) else [(0,2)] if a>F(3,16) else [(0,1),(0,2)]
        assert report(after)["nearest"]==expected
        regs.append({"a":str(a),"before":report(before),"after":report(after)})
    empty=geom(63,(0,1,2),(source(F(0)),L,R))
    assert report(empty)==regs[0]["after"] and report(empty)!=regs[-1]["after"]
    return {"stock_first_gain":stock["path"][:2],"pure_point_menu":report(z),"mixed_full_failures":full,
            "point_pairs":point_pairs,"orbit_reference_controls":regs,"empty_gain":report(empty),"archive_pins":EXTRA}
if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
