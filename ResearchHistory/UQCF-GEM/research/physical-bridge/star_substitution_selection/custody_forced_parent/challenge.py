"""Independent topology census and a one-gain limit on any parent-local eligibility read."""
from collections import Counter
from itertools import combinations
import json
from recover import A,B,N,NAMES,PARENTS,R,U,V,WORD,children,history,identity_replay,is_tree,mapped,menu,ranks
from local import pair_sums,read
from grade import Carrier

def stripped_count(h):
    # No origin/recipient matching or local inverse constraint is used in generation.
    pi=identity_replay(PARENTS[0],h)
    wanted=Counter((owner,z) for (v,z),owner in pi.items())
    forced={R}|{u for (u,z),n in wanted.items() if n>=2}
    assert forced=={R,A,B,U}
    pool=set()
    sizes=Counter()
    seen=0
    for n in range(len(forced),(N-1)//2+1):
        for extra in combinations(set(range(N))-forced,n-len(forced)):
            internal=forced|set(extra)
            opts={v:[u for u in internal if v!=u and all(row[v]<=row[u] for row in h)] for v in range(1,N)}
            order=sorted(opts,key=lambda u:len(opts[u]))
            p=[-1]*N
            deg=[0]*N
            def walk(i):
                nonlocal seen
                if sum(max(2-deg[u],0) for u in internal)>len(order)-i:
                    return
                if i==len(order):
                    if not is_tree(p):
                        return
                    seen+=1
                    m=mapped(p,h[0],h[-1])
                    if Counter((u,z) for (_,z),u in m.items())==wanted:
                        pool.add(tuple(p))
                    return
                v=order[i]
                for u in opts[v]:
                    if deg[u]==4:
                        continue
                    cur=u
                    while cur!=-1 and cur!=v:
                        cur=p[cur]
                    if cur==v:
                        continue
                    p[v]=u
                    deg[u]+=1
                    walk(i+1)
                    deg[u]-=1
                    p[v]=-1
            walk(0)
    return seen,pool


def test():
    h=history()
    seen,pool=stripped_count(h)
    from recover import anonymous
    assert pool==set(anonymous(h,identity_replay(PARENTS[0],h)))
    out=[]
    for p in PARENTS:
        m=pair_sums(p,h)
        site,role=read(h[-1],m)[0]
        assert p[V]==site and role=='y'
        extra=tuple(row|{'y'} if v==V else row for v,row in enumerate(h[-1]))
        assert all(extra[v]<=extra[p[v]] for v in range(1,N))
        assert ranks(p,extra)==ranks(p,h[-1])
        # An acquired incidence starts with zero for every tag; no other grade moves.
        other=dict(m)
        for w in 'xytr':
            other[V,'y',w]=0
        assert read(extra,other)==[(site,'y')]
        assert (site,'y') not in [e[:2] for e in menu(p,extra)]
        assert ranks(p,h[-1])==ranks(p,extra)
        alt=tuple(row-{'t'} if v==V else row for v,row in enumerate(h[6]))
        intermediate=h[:7]+[alt]
        choices=set(read(alt,pair_sums(p,intermediate)))
        assert choices=={(site,'y'),(U,'t')}=={e[:2] for e in menu(p,alt)}
        final=[]
        for first,second in [(a,b) for a in choices for b in choices if a!=b]:
            word=intermediate[:]
            for v,z in (first,second):
                assert (v,z) in read(word[-1],pair_sums(p,word))
                assert (v,z) in [e[:2] for e in menu(p,word[-1])]
                word.append(tuple(r-{z} if i==v else r for i,r in enumerate(word[-1])))
            final.append((word[-1],identity_replay(p,word)))
        assert final[0]==final[1]
        out.append(dict(parent=NAMES[site],false_positive_after_V_gains_y=True,
                        local_positive_packet_unchanged=2,commuting_losses=sorted((NAMES[v],z) for v,z in choices)))
    return dict(directly_enumerated_candidate_trees=seen,passing_anonymous_custody=len(pool),controls=out)

if __name__=='__main__':
    print(json.dumps(test(),indent=2,sort_keys=True))
