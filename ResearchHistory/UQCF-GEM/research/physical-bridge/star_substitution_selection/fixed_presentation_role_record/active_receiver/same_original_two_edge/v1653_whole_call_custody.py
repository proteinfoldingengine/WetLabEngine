"""Follow a single original across a whole-table return and two later stock withdrawals."""
import hashlib
import importlib.util
import json

from v1653_live_frame import origin_states
from v1653_stock_arrival_pair import binary, leaf, producer, verifier, edit_stream, root

inner = ((binary, leaf), leaf, leaf, leaf)
tree = (inner, leaf, leaf, leaf)
profile = [1,1,1,2]
role = 2
donor, receiver, parent = 6, 2, 1


def independent_amounts(path, tags):
    filename=root / "demos/v16.25-pruning-refinement-closure/engine.py"
    data=filename.read_bytes()
    assert hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()=="e9c576a2590c8e16812f1b3fa0436111e3648f1c"
    spec=importlib.util.spec_from_file_location("pruning_v1625",filename)
    engine=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(engine)
    sites, parents, _=verifier.topology(tree)
    parents=[parents.get(v,-1) for v in sites]
    for i,(v,j,gain) in enumerate(edit_stream(path)):
        old=[u for u in sites if path[i][j]>>u&1]
        new=[u for u in sites if path[i+1][j]>>u&1]
        # The original basis labels allow a separate scalar push for every initial unit.
        for origin in sites:
            a=[(tags[i][j][u]>>origin)&1 for u in old]
            if gain:
                values=dict(zip(old,a))
                out=[values.get(u,0) for u in new]
            else:
                out=engine.push_between(parents,old,new,a)
            assert list(out)==[(tags[i+1][j][u]>>origin)&1 for u in new]


def main():
    inputs=[[8159,1,111,3],[8159,1,47,3]]
    assert [x^y for x,y in zip(*inputs)]==[0,0,1<<donor,0]
    paths=[]; traces=[]; origins=[]
    for h in inputs:
        trace=[]
        path=producer.normalize(h,tree,4,profile,trace=trace)
        assert path==producer.normalize(h,tree,4,profile)
        assert verifier.path_check(tree,4,profile,path,h,verifier.model(tree,profile,4)[2])==0
        tags=origin_states(tree,path)
        independent_amounts(path,tags)
        paths.append(path);traces.append(trace);origins.append(tags)
    a,b=paths
    ta,tb=origins
    assert a==b[1:] and traces[0]==traces[1]
    assert len(a)-1==54 and len(b)-1==55 and a[-1]==[8159,47,1,1]
    assert a[0]==a[16]==b[1]==b[17]
    assert edit_stream(a)[0]==(donor,role,False) and edit_stream(b)[0]==(donor,role,True)
    assert ta[0][role][receiver]==4 and ta[16][role][receiver]==68
    assert ta[0][role][donor]==64 and ta[16][role][donor]==0
    assert tb[17][role][receiver]==4 and tb[17][role][donor]==0
    route=[]
    for i,(u,v) in enumerate(zip(ta,tb[1:])):
        diffs=[(j,n,u[j][n]^v[j][n]) for j in range(4) for n in range(13) if u[j][n]!=v[j][n]]
        owner=donor if i==0 else receiver if i<33 else parent if i==33 else 0
        assert diffs==[(role,owner,1<<donor)]
        if i in (0,1,16,32,33,34,54):
            route.append(dict(offset_with_original=i,offset_without_original=i+1,owner=owner,
                              masks=[u[role][owner],v[role][owner]]))
    e=edit_stream(a)
    assert e[32:34]==[(receiver,role,False),(parent,role,False)]
    inner_full=[i for i,s in enumerate(a) if all(s[j]>>c&1 for c in (2,7,8,9) for j in (0,2,3))]
    outer_full=[i for i,s in enumerate(a) if all(s[j]>>c&1 for c in (1,10,11,12) for j in range(4))]
    assert inner_full==[8] and outer_full==list(range(27,34))
    print(json.dumps(dict(initial=inputs,return_offsets=[[0,16],[1,17]],edits=[54,55],
                          peak_excursion=0,common_membership_frames=len(a),trace_equal=True,
                          inner_full_offsets=inner_full,outer_full_offsets=outer_full,
                          original_route=route,final_membership=a[-1]),indent=2))


if __name__=="__main__":
    main()
