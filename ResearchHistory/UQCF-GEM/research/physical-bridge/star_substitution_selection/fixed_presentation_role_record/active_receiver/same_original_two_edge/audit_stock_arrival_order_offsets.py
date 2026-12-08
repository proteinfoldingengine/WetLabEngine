"""Instrument the pinned full root-lift segment instead of inferring offsets from edit patterns."""
from collections import Counter
from itertools import permutations
from v1653_stock_arrival_pair import base, perturbed, tree, producer as p, verifier as v, edit_stream
import json
stock_lift,stock_clear=p.lift_root_path,p.clear_role
def exact(child_order,role_order):
    t=tuple(tree[i] for i in child_order)
    old,_,_=v.topology(tree); new,_,_=v.topology(t)
    f={0:0}
    for i,j in enumerate(child_order):
        u,w=old[0][j],new[0][i]
        f[u]=w
        f.update(zip(old[u],new[w]))
    b={w:u for u,w in f.items()}
    q=[3,2,2]; end=v.model(t,q,5)[2]
    signatures=[]
    for raw in (base,perturbed):
        H=[sum(1<<w for u,w in f.items() if raw[j]>>u&1) for j in role_order]
        slices=[]; marks=[]
        def clear(state,nodes,c,x,y,subpath):
            if len(nodes)==9 and c==f[1]:marks.append((len(subpath)-1,x,y,state[:]))
            return stock_clear(state,nodes,c,x,y,subpath)
        def lift(state,top,q,root,P,trace):
            F=stock_lift(state,top,q,root,P,trace)
            if top==t:slices.append(F)
            return F
        p.clear_role,p.lift_root_path=clear,lift
        try:F=p.normalize(H,t,5,q)
        finally:p.clear_role,p.lift_root_path=stock_clear,stock_lift
        assert v.path_check(t,5,q,F,H,end)==1
        assert len(slices)==1
        if not marks:
            signatures.append(None);continue
        sub=slices[0]
        (offset,)=tuple(i for i in range(len(F)-len(sub)+1) if F[i:i+len(sub)]==sub)
        n,x,y,h=marks[0]; i=offset+n
        assert F[i]==h
        E=[(b[u],role_order[j],add) for u,j,add in edit_stream(F)]
        held=frozenset(role_order[j] for j,m in enumerate(F[i]) if m>>f[1]&1)
        leaves=tuple(frozenset(role_order[j] for j,m in enumerate(F[i]) if m>>f[u]&1) for u in (2,3))
        receipts=[k+1 for k,(a,z) in enumerate(zip(E,E[1:])) if (a,z)==((7,1,False),(1,1,True))]
        signatures.append((role_order[x],role_order[y],E[i][0],held,leaves,i,receipts))
    return signatures
counts=Counter()
for child in permutations(range(4)):
    for role in permutations(range(5)):
        a,b=exact(child,role)
        counts['all']+=1
        if a is None or b is None:continue
        counts['both']+=1
        if a[0]!=b[0] or a[2]!=b[2] or a[4]!=b[4]:continue
        counts['matched']+=1
        if a[1]==b[1]:continue
        counts['different']+=1
        if (a[:3],b[:3])==((2,1,3),(2,3,3)) and a[3]^b[3]=={1} and a[5]-1 in a[6] and any(i>b[5] for i in b[6]):counts['specific']+=1
print(json.dumps(counts,sort_keys=True))
