"""One v16.26 source contraction feeding the unchanged v16.52 ternary anchor."""
import importlib
import importlib.util
import itertools
import json
from pathlib import Path
import sys

def load(name,d):
    spec=importlib.util.spec_from_file_location(name,d)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

def run(base):
    root=base/"v16.52-recursive-ternary-composition"
    sys.path.insert(0,str(root))
    try:
        p=importlib.import_module("producer")
        v=importlib.import_module("verifier")
    finally:
        sys.path.pop(0)
    d=base/"v16.26-consistency-increment-law"
    atom=load("atom",d/"engine.py")
    verify=load("verified_atom",d/"verify.py")
    tree=p.TREES["A"]; nodes=p.layout(tree)
    q=[1,2]; k=3
    parent=[-1]*len(nodes)
    for j,kids in enumerate(nodes):
        for z in kids: parent[z]=j
    initial=[123,111,103]
    def views(row):
        return [[i for i in range(len(nodes)) if bits&(1<<i)] for bits in row]
    def mask(t):
        return [sum(1<<j for j in s) for s in t]
    def cut(row,i,a):
        cert=atom.atomic(parent,views(row),i,a)
        assert verify.verify_atomic(cert)==(0,False)
        assert cert["h_before"]==cert["h_after"]==2
        return mask(cert["after"])
    def replay(row,order,S):
        tr=[]
        path=p.normalize(row,tree,k,q,order=order,trace=tr)
        end=p.canonical(tree,k,q,order=order)
        peaks=v.path_check(tree,k,q,path,row,end)
        # The worker passes the actual recursive child state in this order.
        # Replay the exact original subcall with its trace enabled, and cross-check
        # the complete corresponding prefix of the full worker against its raw path.
        assert tr[0]=={"kind":"root_expansion","end":0}
        child_rows=[(row[j]>>1)&15 for j in order]
        inner=[]
        sub=p.normalize(child_rows,tree[0],k,[2],trace=inner)
        for i,s in enumerate(sub):
            assert [(path[i][j]>>1)&15 for j in order]==s
        a=inner[0]
        idx=next(i for i,z in enumerate(path) if z[S]!=row[S])
        edited=path[idx][S]
        assert (edited^row[S]).bit_count()==1
        site=(edited^row[S]).bit_length()-1
        local=[path[0][S]]
        for f in path[1:]:
            if local[-1]!=f[S]:local.append(f[S])
        return {"anchor_leaf_pair":[2+i for i in a["pair"]],
                "anchor_label":order[a["label"]],"receiver_first":[site,bool(edited&(1<<site))],
                "receiver_local_path":local,"peaks":peaks,"end":end,
                "steps":len(path)-1}
    R=[]
    for perm in itertools.permutations(range(k)):
        S,T,U=perm
        row=[None]*k
        for z,j in zip(initial,perm):row[j]=z
        arms=[row,cut(row,T,2),cut(row,U,2)]
        assert [len(set().union(*map(set,views(z)))) for z in arms]==[7]*3
        assert all(v.profile_check(tree,k,z)==q and z[S]==row[S] for z in arms)
        no,yes,sham=[replay(z,list(perm),S) for z in arms]
        assert no["anchor_leaf_pair"]==sham["anchor_leaf_pair"]==[2,3]
        assert no["anchor_label"]==sham["anchor_label"]==T
        assert yes["anchor_leaf_pair"]==[3,4] and yes["anchor_label"]==S
        assert no["receiver_first"]==sham["receiver_first"]==[3,False]
        assert yes["receiver_first"]==[2,True]
        assert no["end"]==yes["end"]==sham["end"]
        assert no["peaks"]==sham["peaks"]==[0,0,0] and yes["peaks"]==[1,1,1]
        R.append({"ordered_roles":perm,"original":no,"source_cut":yes,"other_holder_cut":sham})
    def flip(m):
        return (m&~20)|((m&4)<<2)|((m&16)>>2)
    reverse=list(map(flip,initial))
    Z=[replay(z,[0,1,2],0) for z in (reverse,cut(reverse,1,4))]
    assert Z[0]["anchor_leaf_pair"]==Z[1]["anchor_leaf_pair"]==[2,3]
    assert Z[0]["receiver_first"]==Z[1]["receiver_first"]==[3,False]
    return {"homologous_role_renamings":R,"reversed_inner_leaf_order_control":Z}
if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1]).resolve()),indent=2,sort_keys=True))
