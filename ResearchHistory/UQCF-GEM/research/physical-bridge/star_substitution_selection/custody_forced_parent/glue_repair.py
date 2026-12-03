"""Run the original positive glue after every native candidate on a fixed carrier."""
from itertools import permutations,product
import json
from recover import engine,ledger,verify
from overlap import worker

def children(p):
    return [[i for i,u in enumerate(p) if u==v] for v in range(len(p))]

def topology(sizes):
    p=[-1]+[0]*len(sizes)
    for i,n in enumerate(sizes,1):
        p.extend([i]*n)
    return tuple(p)

def init(p):
    all_sites=tuple(range(len(p)))
    return (all_sites,all_sites),([1]*len(p),[1]*len(p))

def apply(p,st,i,v,op):
    views,grades=st
    old=views[i]
    updated=list(views)
    values=list(grades)
    if op=='-':
        receipt=engine.atomic(p,views,i,v)
        verify.verify_atomic(receipt)
        new=tuple(receipt['after'][i])
        values[i]=worker.push(p,old,new,grades[i])
    else:
        assert op=='+' and v not in old
        new=worker.retained(p,tuple(sorted((*old,v))))
        grain=dict(zip(old,grades[i]))
        values[i]=tuple(grain.get(u,0) for u in new)
    updated[i]=new
    return tuple(updated),tuple(tuple(map(int,g)) for g in values)

def candidates(p,st):
    for i,view in enumerate(st[0]):
        for v in range(1,len(p)):
            op='-' if v in view else '+'
            try:
                next_state=apply(p,st,i,v,op)
            except ValueError:
                continue
            yield (i,v,op),next_state

def gate(p,st):
    (a,b),(x,y)=st
    joint=tuple(sorted(set(a)&set(b)))
    d=tuple(int(i-j) for i,j in zip(worker.push(p,a,joint,x),worker.push(p,b,joint,y)))
    try:
        glued=worker.glue(p,a,b,x,y,positive=True)
        assert worker.glue_many(p,(a,b),(x,y),positive=True)==glued
    except ValueError as err:
        return dict(accept=False,joint=joint,residual=d,reason=str(err))
    return dict(accept=True,joint=joint,residual=d,global_grade=tuple(map(int,glued)))

def prepare(p,active,frames=None):
    group=children(p)
    leaves=[v for v in range(1,len(p)) if not group[v]]
    erase=[(0,v,'-') for v in group[active]]+[(0,active,'-')]
    restore=[(0,active,'+')]+[(0,v,'+') for v in group[active]]
    clear=[(1,v,'-') for v in leaves]
    st=init(p)
    def observe(state):
        if frames is not None:
            frames.append([[z for z,view in enumerate(state[0]) if v in view] for v in range(len(p))])
    observe(st)
    first_conflict=None
    for step,edit in enumerate(erase+restore+clear,1):
        st=apply(p,st,*edit)
        observe(st)
        assert all(engine.tau_at(p,st[0],v)==1 for v in range(len(p)) if group[v])
        if not gate(p,st)['accept'] and first_conflict is None:
            first_conflict=(step,edit)
    assert first_conflict==(len(erase)+1,(0,active,'+'))
    return st,first_conflict


def case(sizes,active):
    p=topology(sizes)
    frames=[]
    st,conflict=prepare(p,active,frames)
    offers=list(candidates(p,st))
    checks=[(e,gate(p,s)) for e,s in offers]
    good=[e for e,res in checks if res['accept']]
    assert good==[(1,active,'-')]
    (x,y),(gx,gy)=st
    payload=gy[y.index(active)]
    assert payload==sizes[active-1]+1
    # Complete loss-only reduction: check every subset of sibling losses and all orders.
    branches=children(p)[0]
    for length in range(len(branches)+1):
        for prefix in permutations(branches,length):
            path=st
            for v in prefix:
                path=apply(p,path,1,v,'-')
            assert gate(p,path)['accept']==(active in prefix)
            assert {e for e,s in candidates(p,path) if e[2]=='-'}=={
                (1,v,'-') for v in branches if v not in prefix}
    # A signed path repairs the very same discrepancy without transporting the active y grade.
    alternate=st
    detour=[(1,v,'+') for v in children(p)[active]]+[(0,v,'-') for v in children(p)[active]]+[(0,active,'-')]
    for edit in detour:
        alternate=apply(p,alternate,*edit)
        assert alternate[1][1][alternate[0][1].index(active)]==payload
    assert gate(p,alternate)['accept']
    opposite=2 if active==1 else 1
    good_state=apply(p,st,1,active,'-')
    wrong_state=apply(p,st,1,opposite,'-')
    rows=[[z for z,view in enumerate(good_state[0]) if v in view] for v in range(len(p))]
    last=ledger(frames+[rows],children(p))[-1]
    assert last==(active,1,'-',tuple(sorted([active]+children(p)[active])))
    # Feed the exact historical factor and verify its official receipt on the accepted repair.
    step=engine.factor(p,st[0],good_state[0])
    assert verify.verify_factor(step) and len(step['steps'])==1
    return dict(parents=p,active=active,views=st[0],grades=st[1],first_incompatible_gain=conflict,
                before=gate(p,st),tested_candidates=[(e,r['accept']) for e,r in checks],
                accepted=good[0],packet=payload,original_sites=last[-1],receiver=p[active],after=gate(p,good_state),wrong=gate(p,wrong_state),
                alternate_word=detour,alternate_global_grade=gate(p,alternate)['global_grade'])

def recodings():
    p=topology((2,2))
    count=0
    for active in (1,2):
        st,_=prepare(p,active)
        for root_swap,swap_a,swap_b,roles in product(range(2),repeat=4):
            mapping=[0,1,2,3,4,5,6]
            if swap_a:
                mapping[3],mapping[4]=mapping[4],mapping[3]
            if swap_b:
                mapping[5],mapping[6]=mapping[6],mapping[5]
            if root_swap:
                exchange=(0,2,1,5,6,3,4)
                mapping=[exchange[v] for v in mapping]
            views=[]
            grades=[]
            for i in (roles,1-roles):
                values={mapping[v]:x for v,x in zip(st[0][i],st[1][i])}
                view=tuple(sorted(values))
                views.append(view)
                grades.append(tuple(values[v] for v in view))
            repairs=[e for e,s in candidates(p,(views,grades)) if gate(p,s)['accept']]
            assert repairs==[(1-roles,mapping[active],'-')]
            count+=1
    return count

def panel():
    runs=[]
    for sizes in ((2,2),(2,3),(3,2,4),(2,4,2,3)):
        cs=[case(sizes,a) for a in range(1,len(sizes)+1)]
        assert all(c['views']==cs[0]['views'] for c in cs)
        runs.extend(cs)
    return dict(arms=len(runs),physical_recodings=recodings(),tested_candidates=sum(len(s['tested_candidates']) for s in runs),
                family=[(r['parents'],r['accepted'],r['packet']) for r in runs],binary=runs[:2])

if __name__=='__main__':
    print(json.dumps(panel(),indent=2,sort_keys=True))
