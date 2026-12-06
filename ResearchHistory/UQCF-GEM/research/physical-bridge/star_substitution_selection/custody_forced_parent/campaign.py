"""Find actual pre-anchor edits which restore positive gluing of two transported roles."""
from collections import Counter
from itertools import combinations
import json
import sys
from recover import HERE
from overlap import worker
sys.path.insert(0,str(HERE.parent/'original_tip_survival'))
from archive import BASE,CERT,anchor_frame,checked,moves
from recover import original

def result(p,s,i,j):
    masks,gs=s
    J=masks[i]&masks[j]
    out=[]
    for z in (i,j):
        a=gs[z].copy()
        for v in reversed(range(1,len(p))):
            if not J>>v&1:
                a[p[v]]+=a[v]
                a[v]=0
        out.append(a)
    residual=[a-b for a,b in zip(*out)]
    if any(residual):
        return False,residual
    return all(a+b>=c for a,b,c in zip(gs[i],gs[j],out[0])),residual

def update(p,s,z,v,sign):
    masks,old=s
    g=old[z].copy()
    if sign=='-':
        g[p[v]]+=g[v]
        g[v]=0
    ms=masks.copy()
    ms[z]^=1<<v
    gs=old.copy()
    gs[z]=g
    return ms,gs

def unpack(p,s,i,j):
    return [tuple(v for v in range(len(p)) if s[0][z]>>v&1) for z in (i,j)]

def native_gate(p,s,i,j):
    a,b=unpack(p,s,i,j)
    try:
        worker.glue(p,a,b,[s[1][i][v] for v in a],[s[1][j][v] for v in b],positive=True)
        return True
    except ValueError:
        return False

def legal_losses(p,s,i,j):
    masks,_=s
    for z in (i,j):
        for v in range(1,len(p)):
            if not masks[z]>>v&1 or any(masks[z]>>w&1 and u==v for w,u in enumerate(p)):
                continue
            if any(zz!=z and col>>v&1 for zz,col in enumerate(masks)):
                yield z,v

def scan():
    mod=original('original_ternary_campaign',BASE/'producer.py','90108c926299ca7cb66dca6acc4530bafcdb4a7e')
    cases=checked(BASE/CERT,'374769815047dbfeebf14cc73b628ca4510dc385075cfb67e440b5a20533f0b9')['cases']
    count=Counter()
    examples={}
    for idx,c in enumerate(cases):
        a=anchor_frame(mod,c)
        if a is not None:
            count['cases_reaching_ternary_read']+=1
        if not a:
            continue
        count['cases_with_pre_read_edits']+=1
        path=c['path']
        spec=c['spec']
        nodes=mod.layout(mod.TREES[spec['tree']])
        p=tuple(next((u for u,r in enumerate(nodes) if v in r),-1) for v in range(len(nodes)))
        assert all(u<v for v,u in enumerate(p))
        es=moves(path[:a+1],nodes)
        start=path[0]
        st=(list(start),[[col>>v&1 for v in range(len(p))] for col in start])
        pairs=[(i,j) for i,j in combinations(range(len(start)),2) if start[i].bit_count()==start[j].bit_count()]
        initial={ij:result(p,st,*ij)[0] for ij in pairs}
        seen=set()
        for n,(v,z,op,packet) in enumerate(es,1):
            future=update(p,st,z,v,op)
            assert future[0]==path[n]
            for i,j in pairs:
                if z not in (i,j):
                    continue
                was,residual=result(p,st,i,j)
                now,_=result(p,future,i,j)
                assert not (was and not now and op=='-') and not (not was and now and op=='+')
                if was or not now:
                    continue
                assert not native_gate(p,st,i,j) and native_gate(p,future,i,j)
                count['incompatible_to_compatible_pair_edits']+=1
                seen.add('restoration')
                repairs=[(zz,u) for zz,u in legal_losses(p,st,i,j) if result(p,update(p,st,zz,u,'-'),i,j)[0]]
                checked_repairs=[(zz,u) for zz,u in legal_losses(p,st,i,j)
                                 if native_gate(p,update(p,st,zz,u,'-'),i,j)]
                assert (z,v) in repairs and checked_repairs==repairs
                if not packet or len(repairs)!=1:
                    continue
                count['unique_repair_carries_originals']+=1
                seen.add('unique_positive')
                if not initial[i,j]:
                    continue
                count['unique_positive_initially_compatible']+=1
                seen.add('initially_compatible_unique_positive')
                key=(len(path),n,idx,i,j)
                tag='nonzero_overlap_residual' if any(residual) else 'negative_glued_source'
                if tag in examples and examples[tag][0]<=key:
                    continue
                assert not native_gate(p,st,i,j) and native_gate(p,future,i,j)
                examples[tag]=(key,dict(index=idx,spec=spec,step=n,first_anchor=a,roles=[i,j],
                    site=v,deleted_role=z,originals=list(packet),before_holdings=st[0],
                    prior_grades=[st[1][i],st[1][j]],parents=p,residual=residual,
                    legal_pair_losses=list(legal_losses(p,st,i,j)),admitted_repair=repairs))
            st=future
        bad=[(i,j) for (i,j),ok in initial.items() if ok and not result(p,st,i,j)[0]]
        if bad:
            count['first_anchor_reached_with_initially_matching_pair_still_incompatible']+=1
            i,j=bad[0]
            key=(len(path),a,idx,i,j)
            tag='unrepaired_at_first_anchor'
            if tag not in examples or examples[tag][0]>key:
                assert not native_gate(p,st,i,j)
                examples[tag]=(key,dict(index=idx,spec=spec,first_anchor=a,roles=[i,j],parents=p,
                     residual=result(p,st,i,j)[1],holdings=st[0]))
        for tag in seen:
            count['cases_'+tag]+=1
    return dict(archive_size=len(cases),counts=count,examples={t:r[1] for t,r in examples.items()})

if __name__=='__main__':
    print(json.dumps(scan(),indent=2,sort_keys=True))
