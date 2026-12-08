"""Read-only comparison of the archived ten-edit full-return relay."""
import ast
from functools import lru_cache
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import sys

FILES={
 "v16.23-overlap-descent/engine.py":"b18f52109ccff9c7dc77542d3b8f3e5d5989102a",
 "v16.53-four-child-boundary/producer.py":"0501a1b32c0a660646ff95ecbb8a37a8f2e04b80",
 "v16.53-four-child-boundary/verifier.py":"54e23706c170d0bb82c1b78161290145b6b99af7",
 "v16.53-four-child-boundary/coverage.py":"e90576a0285357f62ca2f9d9cac872b2a226e823",
 "v16.53-four-child-boundary/feasibility.py":"9e995e21c9a477034a2fd4be615e28a2551b0bf9",
 "v16.53-four-child-boundary/cover.py":"7680cbacb22eac984f5377ad0b679e95b4632785",
}
def load_grade(path):
    names={"validate","retained","scalars","ancestors","push","glue","glue_many"}
    f=[x for x in ast.parse(path.read_bytes()).body if isinstance(x,ast.FunctionDef) and x.name in names]
    assert len(f)==len(names)
    ns={"F":F,"lru_cache":lru_cache}
    exec(compile(ast.Module(body=f,type_ignores=[]),str(path),"exec"),ns)
    return ns

def run(base):
    for name,oid in FILES.items():
        raw=(base/name).read_bytes()
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==oid
    sys.path.insert(0,str(base/"v16.53-four-child-boundary"))
    try:
        import producer as p
        import verifier as v
    finally:
        sys.path.pop(0)
    ops=load_grade(base/"v16.23-overlap-descent/engine.py")
    tree=(p.T,p.L,p.L);start=[95,47];q=[2,1];k=2
    path=p.normalize(start,tree,k,q,(0,1))
    peak=v.path_check(tree,k,q,path,start,p.canonical(tree,k,q,(0,1)))
    ret=next(i for i in range(1,len(path)) if path[i]==path[0])
    assert ret==10
    path=path[:ret+1]
    assert path==[[95,47],[95,63],[91,63],[83,63],[67,63],[65,63],[67,63],[71,63],[79,63],[95,63],[95,47]]
    children,pp,_=v.topology(tree); V=tuple(children); par=tuple(pp.get(i,-1) for i in V)
    vw=lambda mask:tuple(i for i in V if mask>>i&1)
    spr=lambda vs,z:{i:str(x) for i,x in zip(vs,z) if x}
    delta=lambda i:tuple(F(i==j) for j in V)
    project=lambda X,Y,g:ops["push"](par,X,Y,g)
    views=[tuple(map(vw,row)) for row in path]
    edit=[next(j for j in range(2) if old[j]!=new[j]) for old,new in zip(path,path[1:])]
    protected=[sorted(set(views[i][1-j])&set(views[i+1][1-j])) for i,j in enumerate(edit)]
    assert all(set(range(5))<=set(vs) for vs in protected)
    assert not any(all(4 in vs[j] for vs in views) for j in range(2))
    def grades(g,vs):return tuple(project(V,x,g) for x in vs)
    def joint(vs,z,positive=True):
        try:return spr(V,ops["glue_many"](par,vs,z,positive=positive))
        except ValueError as e:return str(e)
    def add_dipole(g,x,y):
        return tuple(a+F(int(i==x)-int(i==y),2) for i,a in enumerate(g))
    out={}
    for src in (1,4):
        native=delta(src);compatible=[grades(native,vs) for vs in views]
        empty=[compatible[0]]
        for i,(old,new) in enumerate(zip(views,views[1:])):
            j=edit[i];newrow=list(empty[-1]);Y,Z=old[j],new[j]
            if len(Z)<len(Y):newrow[j]=project(Y,Z,newrow[j])
            else:
                vals=dict(zip(Y,newrow[j]))
                newrow[j]=tuple(vals.get(x,F(0)) for x in Z)
            empty.append(tuple(newrow))
            assert compatible[i][1-j]==compatible[i+1][1-j]
        assert all(joint(vs,z)=={src:"1"} for vs,z in zip(views,compatible))
        first=compatible[1][1][views[1][1].index(4)]
        assert first==int(src==4)
        assert joint(views[1],empty[1])==({1:"1"} if src==1 else "incompatible overlap sources")
        assert joint(views[-1],empty[-1])=="incompatible overlap sources"
        out[src]={"first_receiver_entry_grade":spr(views[0][1],compatible[0][1]),
                  "first_gain_receiver_grade":spr(views[1][1],compatible[1][1]),
                  "return_original_holder_grade":spr(views[-1][0],compatible[-1][0]),
                  "compatible_joint_results":[joint(vs,z) for vs,z in zip(views,compatible)],
                  "empty_gain_joint_results":[joint(vs,z) for vs,z in zip(views,empty)],
                  "empty_gain_final_grades":[spr(vs,z) for vs,z in zip(views[-1],empty[-1])]}
    assert out[1]["first_receiver_entry_grade"]==out[4]["first_receiver_entry_grade"]=={1:"1"}
    assert out[1]["empty_gain_final_grades"]==out[4]["empty_gain_final_grades"]
    # At frame 5 only the edited role holds exterior leaf 6. The other role
    # is unchanged across the two edges surrounding this frame and cannot see it.
    perturbed=add_dipole(delta(4),6,0)
    z=grades(perturbed,views[5])
    assert all(a>=0 for g in z for a in g)
    assert z[1]==grades(delta(4),views[5])[1] and edit[4:6]==[0,0]
    assert joint(views[5],z,False)=={0:"-1/2",4:"1",6:"1/2"}
    assert joint(views[5],z,True)=="no nonnegative global source"
    # If the source is outside, positive global gluing is not sufficient
    # to close that same W1 gap. A nonnegative change can occur at frame 5.
    z2=grades(add_dipole(delta(6),0,6),views[5])
    assert z2[1]==grades(delta(6),views[5])[1]
    assert joint(views[5],z2,True)=={0:"1/2",6:"1/2"}
    return {"source_pins":FILES,"whole_table_return":ret,"peak":peak,"path":path,
            "anchored_by_untouched_role":protected,"sources":out,
            "local_positive_control_signed_glue":joint(views[5],z,False),
            "local_positive_control_positive_glue":joint(views[5],z,True),
            "nonnegative_outside_control":joint(views[5],z2)}

if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
