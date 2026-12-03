"""Exact complement decoding and a fixed first-failure trace on the seven-site relay."""
from hashlib import sha256
from pathlib import Path
import json
import sys

from first_anchor_input import edits
from silent_repair_case25 import pinned


def run(root):
    folder='v16.52-recursive-ternary-composition/'
    producer=pinned(root,'worker',folder+'producer.py','90108c926299ca7cb66dca6acc4530bafcdb4a7e')
    sys.path.insert(0,str(root/'ResearchHistory/UQCF-GEM/demos'/folder))
    verifier=pinned(root,'verifier',folder+'verifier.py','93fb1a7f40e304fc8fd05767a086b912cf4288a6')
    atomic=pinned(root,'atomic','v16.26-consistency-increment-law/engine.py','c10ac57f988a439144e21898bd2b33ece0838a9b')
    cutcheck=pinned(root,'cutcheck','v16.26-consistency-increment-law/verify.py','91cd1e507e955683e744fbdbb0745cac19d66cb3')
    old=pinned(root,'gluing','v16.23-overlap-descent/engine.py','b18f52109ccff9c7dc77542d3b8f3e5d5989102a')
    parent=(-1,0,1,1,1,0,0)
    full=tuple(range(7))
    labels='xyzws'
    rows=('xyzws','xyz','xy','xy','z','xyws','w')
    tree=(((),(),()),(),())

    def edit(state,i,v,sign):
        result=[dict(row) for row in state]
        row=result[i]
        if sign=='+':
            if v in row or parent[v] not in row:
                raise ValueError('invalid gain')
            row[v]=()
            return result,()
        original=atomic.atomic(parent,[tuple(sorted(r)) for r in state],i,v)
        cutcheck.verify_atomic(original)
        packet=row.pop(v)
        row[parent[v]]+=packet
        return result,packet

    def args(state):
        views=[tuple(sorted(r)) for r in state]
        return views,[tuple(len(r[v]) for v in view) for r,view in zip(state,views)]

    def gate(state):
        try:
            return tuple(map(int,old.glue_many(parent,*args(state),positive=True)))
        except ValueError:
            return None

    def observe(state):
        calls=[]
        def trace(frame,event,arg):
            if frame.f_code is not old.glue.__code__:
                return None
            if event=='exception':
                s=frame.f_locals
                views=[list(s[k]) for k in ('Y','Z')]
                grades=[list(map(int,s[k])) for k in ('y','z')]
                right=old.push(parent,views[1],s['J'],grades[1])
                calls.append(dict(views=views,grades=grades,joint=list(s['J']),
                                  left=list(map(int,s['c'])),right=list(map(int,right)),
                                  failure=[arg[0].__name__,str(arg[1])]))
            return trace
        previous=sys.gettrace()
        try:
            sys.settrace(trace)
            assert gate(state) is None
        finally:
            sys.settrace(previous)
        assert len(calls)==1
        return calls[0]

    def relay(state):
        masks=[sum(1<<v for v in row) for row in state]
        paths=[]
        writes=[]
        for palette in (list(range(5)),list(reversed(range(5)))):
            path=producer.normalize(masks,tree,5,[2,2],palette)
            canonical=verifier.model(tree,[2,2],5)[2]
            verifier.path_check(tree,5,[2,2],path,masks,[canonical[palette.index(z)] for z in range(5)])
            paths.append(sha256(json.dumps(path).encode()).hexdigest())
            delivered={}
            s=state
            for i,v,sign in edits(path):
                s,packet=edit(s,i,v,sign)
                if v in (2,3) and v not in delivered:
                    assert sign=='-' and packet==(v,)
                    delivered[v]=[labels[i],v,parent[v]]
            writes.append(delivered)
        return paths,writes

    common=[{v:(v,) for v in full} for i in labels]
    for i,z in enumerate(labels):
        for v in reversed(full[1:]):
            if z not in rows[v]:
                common,_=edit(common,i,v,'-')
    for i,sign in [(3,'-'),(0,'-'),(0,'+')]:
        common,_=edit(common,i,5,sign)
    data=[]
    for emptied in (False,True):
        # C's s originals have already moved upward. Keep the same role/sign word
        # and edit count in both arms, changing only the site of a loss and re-entry.
        st,_=edit(common,4,6,'+')
        stage_site=5 if emptied else 6
        st,reference_packet=edit(st,4,stage_site,'-')
        st,_=edit(st,4,stage_site,'+')
        st,_=edit(st,4,6,'-')
        assert reference_packet==((5,) if emptied else ())
        assert st[:4]==common[:4] and args(st)[0]==args(common)[0]
        trace=observe(st)
        complement={}
        for i,z in enumerate(labels):
            c=gate(st[:i]+st[i+1:])
            if c is not None:
                complement[z]=c
        outlier,=complement
        source=complement[outlier]
        i=labels.index(outlier)
        view=tuple(sorted(st[i]))
        assert set().union(*(set(st[j]) for j in range(5) if j!=i))==set(full)
        expected=old.push(parent,full,view,source)
        residual={v:int(len(st[i][v])-g) for v,g in zip(view,expected) if len(st[i][v])!=g}
        v,=[u for u in residual if u and parent[u] in residual]
        assert sum(residual.values())==0
        good=[]
        legal=0
        for j,row in enumerate(st):
            for u in full[1:]:
                sign='-' if u in row else '+'
                try:
                    nxt,packet=edit(st,j,u,sign)
                except ValueError:
                    continue
                legal+=1
                if gate(nxt) is not None:
                    good.append((j,u,sign))
        assert good==[(i,v,'-')] and v==5 and outlier==('y' if emptied else 'x')
        fixed,packet=edit(st,i,v,'-')
        assert gate(fixed)==source and packet==((5,) if emptied else ())
        before,_=relay(st)
        after,writes=relay(fixed)
        assert all([w[t][0] for t in (2,3)]==[outlier]*2 for w in writes)
        data.append(dict(reference_empty=emptied,trace=trace,admitted_complements=complement,
                         residual=residual,legal_neighbors=legal,source_cut=[outlier,v,list(packet)],
                         path_hash_before=before,path_hash_after=after,twin_deliveries=writes))
    assert data[0]['trace']==data[1]['trace']
    assert data[0]['path_hash_before']==data[1]['path_hash_before']
    return data


if __name__=='__main__':
    print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
