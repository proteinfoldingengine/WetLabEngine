"""Measure the unavoidable guarded transfers in the stock rank-three normalizer."""
from collections import Counter, defaultdict
from functools import lru_cache
from hashlib import sha1
from itertools import permutations, product
import gzip
import json
from pathlib import Path
import sys
from unittest.mock import patch

from rank_dispatch import edit, load
from guarded_peer_transfer import observe
from guarded_width_record import fixture
from width_selected_destination import layout


def assignment(rows, target):
    """Build a permutation matching the largest possible number of absence owners."""
    k=len(rows)
    owner=[next(i for i in range(4) if not mask & (1<<i)) for mask in rows]
    goal=[next(i for i in range(4) if j not in target[i]) for j in range(k)]
    order=[None]*k
    unused=[]
    openings=[]
    for i in range(4):
        labels=[j for j,u in enumerate(owner) if u==i]
        slots=[j for j,u in enumerate(goal) if u==i]
        common=min(len(labels),len(slots))
        for slot,label in zip(slots,labels):
            order[slot]=label
        unused.extend(labels[common:])
        openings.extend(slots[common:])
    for slot,label in zip(openings,unused):
        order[slot]=label
    return len(unused),order,owner,goal


def presentations(ch,n=0):
    if not ch[n]:
        yield (),[n]
        return
    for children in permutations(ch[n]):
        for variants in product(*(presentations(ch,c) for c in children)):
            yield tuple(t for t,_ in variants),[n]+[i for _,ids in variants for i in ids]


def main(demos):
    sys.path.insert(0,str(demos/"v16.53-four-child-boundary"))
    import cover
    import producer as p
    import verifier as v

    @lru_cache(None)
    def replay(shape,q,st):
        calls=[]
        original=cover.reconfigure
        def observed(start,target,caps,order):
            # Watch only transfers at this tree's root.
            if sys._getframe(1).f_locals["t"]!=shape:
                return original(start,target,caps,order)
            def watch(f,event,arg):
                if event=="call" and f.f_globals is cover.__dict__ and f.f_code.co_name=="transfer":
                    s=f.f_locals
                    calls.append((s["x"],s["j"],s["owners"][s["x"]]))
            old=sys.getprofile()
            try:
                sys.setprofile(watch)
                return original(start,target,caps,order)
            finally:
                sys.setprofile(old)
        with patch.object(cover,"reconfigure",observed):
            path=p.normalize(list(st),shape,len(st),list(q))
        v.path_check(shape,len(st),list(q),path,list(st),v.model(shape,list(q),len(st))[2])
        assert all(3 not in (s,t) for _,s,t in calls)
        return tuple(calls)

    doc=p.produce()
    raw=gzip.compress((json.dumps(doc,sort_keys=True,separators=(",",":"))+"\n").encode(),mtime=0)
    blob=sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
    assert blob=="9dd2e4445bca36dfe59f10fc7b7debd1ee2bc81e"
    roots=tuple(permutations(range(4)))
    def orbit(masks):
        return min(tuple(sorted(sum(1<<i for i,n in enumerate(o) if z>>n&1) for z in masks)) for o in roots)
    flat={}
    for k in (3,4):
        obs=defaultdict(list)
        for row in product(range(1,1<<k),repeat=4):
            masks=tuple(sum(1<<i for i,r in enumerate(row) if r>>j&1) for j in range(k))
            st=tuple(1+2*z for z in masks)
            if p.coordinate(st,[1,2,3,4])!=3:
                continue
            calls=replay(p.Q,(3,),st)
            A,B=row[:2]
            assert len(calls)==(A&~1).bit_count()+int(not (A&B&1))
            floor=min(r.bit_count()-int(any(r&other for i,other in enumerate(row) if i!=n)) for n,r in enumerate(row))
            obs[orbit(masks)].append((floor,len(calls)))
        counts=Counter()
        for hits in obs.values():
            floor=min(value for _,value in hits)
            assert all(m==floor for m,_ in hits)
            counts[floor]+=len(hits)
        flat[k]=dict(by_minimum=counts,orbits=len(obs))
    # Locate native transitions from a switchable to a compulsory preparation.
    def flat_min(state):
        holdings=[{j for j,z in enumerate(state) if z & (1<<n)} for n in range(1,5)]
        return min(len(a)-int(any(a&b for t,b in enumerate(holdings) if t!=i)) for i,a in enumerate(holdings))
    transitions=[]
    for row in product(range(1,16),repeat=4):
        st=[1+sum(2<<i for i,r in enumerate(row) if r>>j&1) for j in range(4)]
        if p.coordinate(st,[1,2,3,4])!=3 or flat_min(st)!=0:
            continue
        path,calls=observe(p,st,[3])
        for n,(a,b) in enumerate(zip(path,path[1:]),1):
            if (p.coordinate(a,[1,2,3,4])!=3 or p.coordinate(b,[1,2,3,4])!=3
                    or flat_min(a)!=0 or flat_min(b)==0):
                continue
            later=[c for c in calls if c[0]>=n]
            if not later:
                continue
            assert n==1 and edit(a,b)[2] and p.normalize(b,p.Q,4,[3])==path[n:]
            v.path_check(p.Q,4,[3],path,st,v.model(p.Q,[3],4)[2])
            transitions.append(dict(start=st,edit=edit(a,b),after=b,remaining_transfers=later))
    assert len(transitions)==72
    # Independently certify the single deletion in the four-label matched comparison.
    a=p.encode_roots(4,[{0},{1},{0,2,3},{2,3}])
    b=p.encode_roots(4,[{0},{1},{2,3},{2,3}])
    atom=load("floor_atom",demos/"v16.26-consistency-increment-law/engine.py")
    av=load("floor_verify",demos/"v16.26-consistency-increment-law/verify.py")
    deletion=atom.atomic([-1,0,0,0,0],[[n for n in range(5) if z>>n&1] for z in a],0,3)
    av.verify_atomic(deletion)
    assert [sum(1<<n for n in view) for view in deletion["after"]]==b
    cut={}
    for label,rows in [("pre",({0},{1},{0,2,3},{2,3})),("post",({0},{1},{2,3},{2,3})),
                       ("crossing",({0,1},{0,1},{2,3},{4,5}))]:
        k=len(set.union(*rows))
        sizes=Counter()
        flux=Counter()
        witness={}
        for o in roots:
            for palette in permutations(range(k)):
                st=tuple(1+sum(2<<i for i,n in enumerate(o) if j in rows[n]) for j in palette)
                calls=replay(p.Q,(3,),st)
                physical=[(palette[j],o[s],o[t]) for j,s,t in calls]
                sizes[len(calls)]+=1
                if label=="crossing":
                    net=sum(int(s<2)-int(t<2) for _,s,t in physical)
                    assert net!=0
                    flux[net]+=1
                witness.setdefault(len(calls),dict(branches=o,palette=palette,transfers=physical))
        cut[label]=dict(counts=sizes,net=flux,min_witness=witness[min(sizes)])
    # Test the unrestricted-width bound using actual minimum-attaining palettes.
    broad=Counter()
    for wide in "AB":
        for order in permutations("SABU"):
            tree,supports=fixture(wide,order)
            shape,nodes=layout(tree)
            q=(3,)+( (2,4,1,1) if order.index(wide)<order.index("B" if wide=="A" else "A") else (1,1,2,4))
            physical=tuple(sum(1<<i for i,n in enumerate(nodes) if x in supports[n]) for x in range(8))
            assert list(q)==v.profile_check(shape,8,list(physical))
            ch=p.layout(shape)[0]
            widths=[5 if n==wide else 1 for n in order]
            target=p.palettes(list(range(8)),widths,3)
            masks=[sum(1<<i for i,n in enumerate(ch) if z>>n&1) for z in physical]
            floor,palette,_,_=assignment(masks,target)
            assert sorted(palette)==list(range(8))
            assert len(replay(shape,q,tuple(physical[x] for x in palette)))==floor
            broad[floor]+=1

    case=doc["records"][2786]
    k=case["k"]
    before=case["start"]
    counts=Counter()
    tagged=[]
    for shape,nodes in presentations(p.layout(case["tree"])):
        lifted=[sum(1<<i for i,n in enumerate(nodes) if mask>>n&1) for mask in before]
        q=tuple(v.profile_check(shape,k,lifted))
        for mode,perm in product(("compact","inflated"),("identity","reversal","cyclic")):
            candidate=p.initial(shape,k,list(q),perm,mode)
            if sorted(candidate)!=sorted(lifted):
                continue
            for palette in permutations(range(k)):
                if [lifted[j] for j in palette]!=candidate:
                    continue
                j,s,t=replay(shape,q,tuple(candidate))[0]
                ch=p.layout(shape)[0]
                source,receiver=nodes[ch[s]],nodes[ch[t]]
                counts[mode,perm,source,receiver,palette[j]]+=1
                if [perm,mode]==case["identity"][-2:]:
                    tagged.append(dict(nodes=nodes,palette=palette,source=source,receiver=receiver,label=palette[j]))
    assert len(tagged)==4 and {(v["source"],v["receiver"]) for v in tagged}=={(4,5)}
    path=p.normalize(before,case["tree"],k,case["q"])
    assert path==case["path"] and [edit(path[i],path[i+1]) for i in (8,9)]==[(4,1,False),(5,1,True)]
    return dict(blob=blob,flat=flat,native_transitions=transitions,matched_deletion=deletion,examples=cut,unequal_width_minima=broad,case_2786=dict(
                start=before,tag=case["identity"],compatible=tagged,all_modes=[[*key,n] for key,n in sorted(counts.items())]))


if __name__=="__main__":
    print(json.dumps(main(Path(sys.argv[1]).resolve()),indent=2,sort_keys=True))
