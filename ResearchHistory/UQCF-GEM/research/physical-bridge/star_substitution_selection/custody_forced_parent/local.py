"""Transport pairwise birth membership by the unmodified P1 fiber sum."""
from collections import Counter
from itertools import combinations,permutations
import json
from recover import A,B,HERE,INITIAL,LABELS,N,NAMES,PARENTS,R,U,V,WORD,anonymous,children,engine,history,identity_replay,menu,ranks
from grade import Carrier,Pruning

def pair_sums(p,frames):
    initial=frames[0]
    address={}
    def locate(i):
        if i not in address:
            address[i]=() if i==R else locate(p[i])+(i,)
        return address[i]
    def carrier(z,rows):
        return Carrier('origin-pair-'+z,tuple(locate(i) for i,row in enumerate(rows) if z in row))
    data={}
    for z in LABELS:
        for w in LABELS:
            vals=tuple(int(w in row) for row in initial if z in row)
            for rows,after in zip(frames,frames[1:]):
                vals=Pruning(carrier(z,rows),carrier(z,after)).aggregate(vals)
            for i,m in zip((i for i,row in enumerate(frames[-1]) if z in row),vals):
                data[i,z,w]=int(m)
    return data


def read(rows,data):
    picks=[]
    for i,row in enumerate(rows):
        for w in row:
            if sum(data[i,z,w]<data[i,z,z] for z in row-{w})>=2:
                picks.append((i,w))
    return picks


def panel():
    h=history()
    maps=[identity_replay(p,h) for p in PARENTS]
    pool=anonymous(h,maps[0])
    changed=Counter()
    for p in pool:
        pi=identity_replay(p,h)
        m=pair_sums(p,h)
        for (i,z,w),val in m.items():
            assert val==sum(d==i and q==z and w in h[0][v] for (v,q),d in pi.items())
        unique,=menu(p,h[-1])
        assert read(h[-1],m)==[unique[:2]]
        changed[NAMES[unique[0]]]+=1
    # Six preparatory losses have occurred but neither tracer has left its original site.
    early=h[:7]
    assert identity_replay(PARENTS[0],early)==identity_replay(PARENTS[1],early)
    assert pair_sums(PARENTS[0],early)==pair_sums(PARENTS[1],early)
    assert read(early[-1],pair_sums(PARENTS[0],early))==[(U,'t')]
    early_menus=[]
    examples=[]
    recodings=0
    for p in PARENTS:
        before=[(NAMES[v],z) for v,z,_ in menu(p,early[-1])]
        early_menus.append(before)
        assert sum(z=='y' for v,z in before)==1
        m=pair_sums(p,h)
        pick,=read(h[-1],m)
        examples.append(dict(source=NAMES[pick[0]],role=pick[1],score_rows={
            NAMES[i]:{w:[z for z in LABELS if z in h[-1][i]-{w} and m[i,z,w]<m[i,z,z]]
            for w in LABELS if w in h[-1][i]} for i in (A,B)}))
        for perm in permutations(LABELS):
            ren=dict(zip(LABELS,perm))
            for shift in range(N):
                ordered=[(i+shift)%N for i in range(N)]
                rows=tuple(frozenset(ren[z] for z in h[-1][i]) for i in ordered)
                data={(ordered.index(i),ren[z],ren[w]):n for (i,z,w),n in m.items()}
                assert read(rows,data)==[(ordered.index(pick[0]),ren[pick[1]])]
                recodings+=1
        # Break the birth-tag binding while keeping every unweighted grade and parent fixed.
        other=A if pick[0]==B else B
        m[pick[0],'t','y'],m[other,'t','y']=m[other,'t','y'],m[pick[0],'t','y']
        assert read(h[-1],m)==[(other,'y')]
        assert (other,'y') not in [(v,z) for v,z,_ in menu(p,h[-1])]
    assert early_menus[0]!=early_menus[1]
    # Every subset is nested, and both trees have exactly the same named rank vector there.
    # Thus every permutation of the eight single losses is legal in both realizations.
    states={}
    for mask in range(1<<len(WORD)):
        rows=[set(r) for r in h[0]]
        for bit,(v,z) in enumerate(WORD):
            if mask>>bit&1:
                rows[v].remove(z)
        assert all(rows) and all(rows[v]<=rows[p[v]] for p in PARENTS for v in range(1,N))
        assert ranks(PARENTS[0],rows)==ranks(PARENTS[1],rows)
        states[mask]=tuple(map(frozenset,rows))
    for mask,rows in states.items():
        for bit,(v,z) in enumerate(WORD):
            if not mask>>bit&1:
                for p in PARENTS:
                    engine.atomic(p,[tuple(i for i,r in enumerate(rows) if w in r) for w in LABELS],LABELS.index(z),v)
    return dict(pool_census=changed,examples=examples,recodings=recodings,subset_states=len(states),
                directed_subset_edges=len(WORD)*(2**(len(WORD)-1)),all_orders=40320,
                before_tracers=early_menus)

if __name__=='__main__':
    print(json.dumps(panel(),indent=2,sort_keys=True))
