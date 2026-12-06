"""All deletion schedules for three protected receivers, with exact P1 and stopping controls."""
from itertools import combinations
import json
from model import (verifier, producer, columns, leaf_minimum, rank, successors,
                   direct_grade, initial_owners, transfer, move)

X,Y,Z=2,0,1


def geometry(protect=True):
    t=((),(),())
    branch=(t,(),())
    tree=(branch,branch,branch)
    ch,par,_=verifier.cached_topology(tree)
    ps=ch[0]
    us=[ch[p][0] for p in ps]
    sites=[{X,Y,Z} for _ in ch]
    for p,u in zip(ps,us):
        a,b,c=ch[u]
        for v,j in ((a,Y),(b,Y),(c,Z),(ch[p][1],X if protect else Y),(ch[p][2],Z)):
            sites[v]={j}
    return tree,ch,par,ps,us,columns(sites,3)


def set_bit(table,j,v,present):
    out=list(table)
    assert bool(out[j]>>v&1)!=present
    out[j]^=1<<v
    return tuple(out)


def schedules(items):
    if not items:
        yield ()
    for k in range(1,len(items)+1):
        for batch in combinations(items,k):
            rest=tuple(u for u in items if u not in batch)
            for tail in schedules(rest):
                yield (batch,)+tail


def grades(owners,table,ch):
    return {v:sum(j==X and w==v for (j,_),w in owners.items()) for v in ch if table[X]>>v&1}


def preparation(mode,i,common,us,ch,par,tree,q):
    u=us[i]
    if mode=='one_original':
        start=common
        for v in us:
            if v!=u:
                start=set_bit(start,X,v,False)
        states=[start]
        for v in us:
            if v!=u:
                states.append(set_bit(states[-1],X,v,True))
    else:
        tip=ch[u][2]
        start=set_bit(common,X,tip,True)
        states=[start,common]
    owners=initial_owners(start)
    for a,b in zip(states,states[1:]):
        transfer(owners,*move(a,b),par)
    assert states[-1]==common
    assert verifier.path_check(tree,3,list(q),list(map(list,states)),list(start),list(common))==[0,0,0]
    return start,owners


def study():
    tree,ch,par,ps,us,common=geometry()
    q=rank(tree,common)
    bottom=leaf_minimum(tree,common)
    assert q==rank(tree,bottom)
    # Brute-force each column at every nonroot site, even if it is unrelated to the three candidates.
    for k in range(4):
        for removed in combinations(us,k):
            t=common
            for u in removed:
                t=set_bit(t,X,u,False)
            possible={(X,u) for u in us if u not in removed}
            assert set(successors(tree,t,None))==set(successors(tree,t,q))==possible
    answers={}
    for mode in ('one_original','faithful'):
        cases=[]
        for i,u in enumerate(us):
            start,own=preparation(mode,i,common,us,ch,par,tree,q)
            vals=grades(own,common,ch)
            total=sum(vals.values())
            direct=direct_grade(tree,common[X],bottom[X],vals)
            if mode=='faithful':
                assert min(vals.values())>0
            root_before=tuple(vals[p] for p in ps)
            root_after=tuple(direct[p] for p in ps)
            assert root_before==(1,1,1)
            expected=[1,1,1] if mode=='one_original' else [2,2,2]
            expected[i]+=1
            assert root_after==tuple(expected)
            genuine=set()
            n=0
            for schedule in schedules(tuple(us)):
                n+=1
                t=common
                current=dict(vals)
                owners=dict(own)
                stream=[]
                for batch in schedule:
                    target=t
                    for v in batch:
                        target=set_bit(target,X,v,False)
                    assert rank(tree,target)==q
                    chunk=direct_grade(tree,t[X],target[X],current)
                    assert all(chunk[p]-current[p]==(current[v] if v in batch else 0)
                               for p,v in zip(ps,us))
                    for v in batch:
                        if current[v]:
                            stream.append((v,par[v],current[v]))
                        transfer(owners,X,v,False,par)
                    assert chunk==grades(owners,target,ch)
                    for v in ps:
                        for ident,w in own.items():
                            if w==v:
                                assert owners[ident]==v
                    t,current=target,chunk
                assert current==direct and t==bottom
                genuine.add(tuple(sorted(stream)))
            assert len(genuine)==1 and n==13
            if mode=='one_original':
                assert next(iter(genuine))==((u,ps[i],1),)
            # Every receiver effect at the final carrier has the same explicit pullback set in all preparations.
            fibers=[]
            for receiver,source in zip(ps,us):
                mark={v:int(v==receiver) for v in direct}
                preimage=[]
                for v in vals:
                    retained=v
                    while retained not in mark:
                        retained=par[retained]
                    if mark[retained]:
                        preimage.append(v)
                assert sorted(preimage)==sorted([receiver,source])
                assert sum(vals[v] for v in preimage)==direct[receiver]
                fibers.append(preimage)
            cases.append(dict(marked_source=u,preparation=start,total_grade_x=total,minimum_grade_x=min(vals.values()),
                source_grades=[vals[v] for v in us],local_prior=root_before,local_posterior=root_after,
                nonzero_transfers=next(iter(genuine)),projections_pulled_back_to=fibers,schedules=n))
        answers[mode]=cases
    # The earlier unprotected family admits a bypass through the receiver of a zero-original branch.
    oldtree,oc,op,oldp,oldu,old=geometry(False)
    _,orig=preparation('one_original',0,old,oldu,oc,op,oldtree,rank(oldtree,old))
    decoy=oldu[1]; parent=op[decoy]
    bypass=set_bit(old,X,decoy,False)
    final=set_bit(bypass,X,parent,False)
    assert successors(oldtree,bypass,rank(oldtree,old))[X,parent]==final
    assert grades(orig,old,oc)[decoy]==0 and grades(orig,old,oc)[parent]==1
    # Exact deterministic two-step counterexample to compulsory positive delivery for signed edits.
    cycle=[]
    for i,u in enumerate(us):
        _,orig=preparation('one_original',i,common,us,ch,par,tree,q)
        tip=ch[u][2]
        other=set_bit(common,X,tip,True)
        assert rank(tree,other)==q and grades(orig,other,ch)[tip]==0
        transfer(orig,X,tip,False,par)
        assert grades(orig,common,ch)[u]==1
        cycle.append(dict(positive_branch=u,uniquely_z_bearing_tip=tip,cycle_states=[common,other,common]))
    return dict(sites=len(ch),q=q,parents=ps,sources=us,common=common,normal_form=bottom,
                structural_states=8,ordered_partitions=13,arms=answers,
                unprotected_bypass=[(X,decoy,0),(X,parent,1)],signed_zero_cycles=cycle)


if __name__=='__main__':
    print(json.dumps(study(),sort_keys=True,indent=2))
