"""Verify all primitive neighbors and the original worker's nested relay on the registered fixture."""
from collections import Counter
from itertools import combinations, permutations
from pathlib import Path
import json
import sys

from first_anchor_input import edits
from silent_repair_case25 import pinned


def run(root):
    sub='v16.52-recursive-ternary-composition/'
    worker=pinned(root,'worker',sub+'producer.py','90108c926299ca7cb66dca6acc4530bafcdb4a7e')
    sys.path.insert(0,str(root/'ResearchHistory/UQCF-GEM/demos'/sub))
    check=pinned(root,'verifier',sub+'verifier.py','93fb1a7f40e304fc8fd05767a086b912cf4288a6')
    atomic=pinned(root,'atomic','v16.26-consistency-increment-law/engine.py','c10ac57f988a439144e21898bd2b33ece0838a9b')
    verify=pinned(root,'cutcheck','v16.26-consistency-increment-law/verify.py','91cd1e507e955683e744fbdbb0745cac19d66cb3')
    glue=pinned(root,'glue','v16.23-overlap-descent/engine.py','b18f52109ccff9c7dc77542d3b8f3e5d5989102a')
    parents=(-1,0,1,1,1,0,0)
    names='RAUVZBC'
    b=5

    def views(state):
        return [tuple(sorted(row)) for row in state]

    def move(state,z,v,sign):
        new=[dict(row) for row in state]
        if sign=='+':
            if v in new[z] or parents[v] not in new[z]:
                raise ValueError('illegal gain')
            new[z][v]=()
            return new,()
        receipt=atomic.atomic(parents,views(state),z,v)
        verify.verify_atomic(receipt)
        packet=new[z].pop(v)
        new[z][parents[v]]+=packet
        return new,packet

    def gate(state):
        sets=views(state)
        grades=[tuple(len(row[v]) for v in verts) for row,verts in zip(state,sets)]
        try:
            source=glue.glue_many(parents,sets,grades,positive=True)
        except ValueError:
            return None
        union=tuple(sorted(set.union(*(set(v) for v in sets))))
        assert all(glue.push(parents,union,v,source)==g for v,g in zip(sets,grades))
        return list(map(int,source))

    def replay(state):
        counts=Counter()
        paths=[]
        for outer in permutations('ABC'):
            tree=tuple(((),(),()) if c=='A' else () for c in outer)
            sites='R'+''.join('AUVZ' if c=='A' else c for c in outer)
            masks=[sum(1<<i for i,c in enumerate(sites) if names.index(c) in row) for row in state]
            k=len(state)
            canonical=check.model(tree,[2,2],k)[2]
            for palette in (list(range(k)),list(reversed(range(k)))):
                path=worker.normalize(masks,tree,k,[2,2],palette)
                check.path_check(tree,k,[2,2],path,masks,[canonical[palette.index(z)] for z in range(k)])
                first={}
                for role,v,sign in edits(path):
                    if sites[v] in 'UV' and sites[v] not in first:
                        assert sign=='-' and state[role][names.index(sites[v])]==(names.index(sites[v]),)
                        first[sites[v]]=role
                assert first['U']==first['V']
                counts['xy'[first['U']]]+=1
                paths.append(path)
        return counts,paths

    results=[]
    for k in (4,5):
        ref=k-1
        rows=[set(range(k)),{0,1,2},{0,1},{0,1},{2},{0,1,3,ref},{3}]
        initial=[{v:(v,) for v in range(7)} for z in range(k)]
        for z in range(k):
            for v in reversed(range(1,7)):
                if z not in rows[v]:
                    initial,_=move(initial,z,v,'-')
        initial,_=move(initial,3,b,'-')
        if k==5:
            initial,_=move(initial,ref,b,'-')
        initial,_=move(initial,ref,b,'+')
        previous_paths=None
        for empty in (0,1):
            positive=1-empty
            st,_=move(initial,empty,b,'-')
            st,_=move(st,empty,b,'+')
            assert gate(st) is None
            failed=[(i,j) for i,j in combinations(range(k),2) if gate([st[i],st[j]]) is None]
            central,=set.intersection(*(set(edge) for edge in failed))
            incident=set.union(*(set(edge) for edge in failed))
            # The source address is the only shared non-root site of these three roles.
            site,=set.intersection(*(set(st[i]) for i in incident))-{0}
            assert (central,site)==(positive,b)
            good=[]
            legal=0
            for z,row in enumerate(st):
                for v in range(1,7):
                    sign='-' if v in row else '+'
                    try:
                        nxt,packet=move(st,z,v,sign)
                    except ValueError:
                        continue
                    legal+=1
                    if gate(nxt) is not None:
                        good.append((z,v,sign,packet))
            assert good==[(positive,b,'-',(b,))]
            fixed,_=move(st,positive,b,'-')
            for first,second in ((empty,ref),(ref,empty)):
                mid,p=move(st,first,b,'-')
                silent,q=move(mid,second,b,'-')
                assert not p and not q and gate(mid) is None and gate(silent) is not None
                for s in (st,mid,silent,fixed):
                    masks=[sum(1<<v for v in row) for row in s]
                    assert check.profile_check((((),(),()),(),()),k,masks)==[2,2]
            before,paths=replay(st)
            if previous_paths is not None:
                assert previous_paths==paths
            previous_paths=paths
            immediate,_=replay(fixed)
            alternative,_=replay(silent)
            if k==5:
                assert immediate=={'xy'[positive]:12} and alternative=={'xy'[empty]:12}
            results.append(dict(roles=k,empty='xy'[empty],legal_neighbors=legal,unique=good,failed_pairs=failed,decoded=[central,site],
                                source_after_cut=gate(fixed),source_after_silent=gate(silent),
                                unchanged_worker=before,worker_after_cut=immediate,worker_after_silent=alternative))
    return results


if __name__=='__main__':
    print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
