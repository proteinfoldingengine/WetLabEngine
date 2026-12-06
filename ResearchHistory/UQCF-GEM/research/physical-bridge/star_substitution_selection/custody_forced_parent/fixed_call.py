"""Replay the same actual rank-one v16.53 call on both fixed-tree custody preparations."""
import json
from glue_repair import apply,gate,prepare,topology
from stock import stock,verifier

def panel():
    p=topology((2,2))
    parents=(1,2)
    runs=[]
    for branch_order in (parents,tuple(reversed(parents))):
        visit=[0]+[v for u in branch_order for v in [u]+[i for i,a in enumerate(p) if a==u]]
        tree=(((),()),((),()))
        for order in ((0,1),(1,0)):
            common=None
            summaries=[]
            for active in parents:
                st,_=prepare(p,active)
                start=[sum(1<<i for i,v in enumerate(visit) if v in view) for view in st[0]]
                q=verifier.profile_check(tree,2,start)
                path=stock.normalize(start,tree,2,q,order)
                end=verifier.model(tree,q,2)[2]
                verifier.path_check(tree,2,q,path,start,[end[order.index(z)] for z in range(2)])
                if common is not None:
                    assert common==path
                common=path
                first=None
                repair=None
                for k,(a,b) in enumerate(zip(path,path[1:]),1):
                    z,=[z for z in range(2) if a[z]!=b[z]]
                    bit=a[z]^b[z]
                    v=visit[bit.bit_length()-1]
                    sign='+' if b[z]&bit else '-'
                    if sign=='-' and first is None and st[1][z][st[0][z].index(v)]:
                        first=(k,z,v)
                    st=apply(p,st,z,v,sign)
                    if repair is None and gate(p,st)['accept']:
                        repair=(k,z,v,sign)
                summaries.append(dict(earlier_excursion=active,first_original_loss=first,first_return_to_glue=repair))
            runs.append(dict(visit=branch_order,role_order=order,steps=len(common)-1,arms=summaries))
    return runs
if __name__=='__main__':
    print(json.dumps(panel(),indent=2,sort_keys=True))
