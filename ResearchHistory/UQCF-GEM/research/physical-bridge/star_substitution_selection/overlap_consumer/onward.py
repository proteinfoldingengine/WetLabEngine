"""Carry the overlap mark into a later common, native contraction in one outer call."""
import json
import sys
from receiver import C,G,H,K,L,NODES,COUNT,TGT,TREE,U,V,W,columns,join,ledger,peer_change,preparation,stock,table,verifier

OUTER=(TREE,())
PROFILE=[2]+TGT
N=stock.layout(OUTER)
ACTIVE,SIB=N[0]
ORDER=(0,1,3,6,4,2,5)
LABEL=4
assert ACTIVE==1 and SIB==COUNT+1


def run(change,order,initial_peer_change=False):
    src_inner=preparation()
    if initial_peer_change:
        src_inner=peer_change(src_inner,3,4)
    rows=[list(range(7))]+table(src_inner,COUNT)+[[6]]
    src=columns(rows,7)
    def watch(f,event,_):
        if event!="call" or f.f_code is not stock.lift_root_path.__code__:
            return
        a=f.f_locals
        assert a["tree"]==TREE
        state=a["state"]
        caller=f.f_back
        outer=caller.f_locals
        loc=table(state,COUNT)
        x,=set(loc[G])&set(loc[H])
        y,=set(loc[G])-{x}
        path=outer["path"]
        assert path[-1]==state
        if change:
            stock.replace_role(state,NODES,H,x,y,path)
            stock.replace_role(state,NODES,L,y,x,path)
    prev=sys.getprofile()
    try:
        sys.setprofile(watch)
        path=stock.normalize(src,OUTER,7,PROFILE,order)
    finally:
        sys.setprofile(prev)
    if not change:
        assert path==stock.normalize(src,OUTER,7,PROFILE,order)
    _,_,end=verifier.model(OUTER,PROFILE,7)
    physical=[end[order.index(z)] for z in range(7)]
    verifier.path_check(OUTER,7,PROFILE,path,src,physical)
    return path


def compare(a,b,order,expected):
    i,j=join(a,b)
    assert a[-1]==b[-1] and i<len(a)-1
    A=ledger([table(m,len(N)) for m in a],N)
    B=ledger([table(m,len(N)) for m in b],N)
    differences=[]
    for k in range(i,len(a)-1):
        l=j+k-i
        s,z,op,orig=A[k]
        t,w,operation,control=B[l]
        assert (s,z,op)==(t,w,operation)
        if op=="-" and s==ACTIVE+G and z==LABEL:
            assert (len(orig),len(control))==expected
        if op=="-" and orig!=control:
            differences.append(dict(steps=[k+1,l+1],site=s,label=z,factual_originals=orig,
                                    control_originals=control))
    focal=[d for d in differences if d["site"]==ACTIVE+G and d["label"]==LABEL]
    assert len(focal)==1
    def owners_at(path,events,points):
        parent={t:v for v,ts in enumerate(N) for t in ts}
        own={(v,z):v for v,row in enumerate(table(path[0],len(N))) for z in row}
        records={}
        if 0 in points:
            records[0]=own.copy()
        for k,(v,z,sign,units) in enumerate(events,1):
            if sign=="-":
                for unit in units:
                    assert own[unit,z]==v
                    own[unit,z]=parent[v]
            if k in points:
                records[k]=own.copy()
        return records
    asteps=[i,focal[0]["steps"][0],len(a)-1]
    bsteps=[j,focal[0]["steps"][1],len(b)-1]
    left,right=owners_at(a,A,asteps),owners_at(b,B,bsteps)
    local_keys=[(ACTIVE+G,LABEL),(ACTIVE+W,LABEL)]
    protected=[[left[s][key] for key in local_keys] for s in asteps]
    protected_control=[[right[s][key] for key in local_keys] for s in bsteps]
    assert protected[0]!=protected_control[0] and protected[1:]==protected_control[1:]
    full_equal=[left[s]==right[t] for s,t in zip(asteps,bsteps)]
    return dict(outer_order=order,outer_root=0,retained_subtree=ACTIVE,extra_leaf=SIB,
                shared_suffix_start=[i,j],identical_future_edits=len(a)-1-i,
                different_original_packets=differences,protected_loss=focal[0],
                receiving_parent=ACTIVE+V,protected_locations_join_after_loss_return=[protected,protected_control],
                whole_original_maps_equal_at_join_after_loss_return=full_equal,path_lengths=[len(a)-1,len(b)-1])


if __name__=="__main__":
    early_order=(0,1,2,3,6,4,5)
    print(json.dumps(dict(
        acquired_overlap=compare(run(False,ORDER),run(True,ORDER),ORDER,(0,2)),
        prepared_overlap_two_unmodified_calls=compare(run(False,early_order),
            run(False,early_order,True),early_order,(2,0))),indent=2,sort_keys=True))
