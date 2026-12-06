"""Global exact-cut candidates and a matched-total provenance family on original shape G."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations
import json
from pathlib import Path
import sys

from pinned import producer, verifier, certificate, initial_owners, transfer, move, root_ids, typed_step
deps = Path(sys.argv[2]).resolve() if len(sys.argv)>2 else Path(__file__).resolve().parent.parent
sys.path.insert(0,str(deps/'sibling_compensation'))
from anchor import first_read, representation, eligible
from balanced import compare


@lru_cache(maxsize=120000)
def legal_losses(tree, q, state):
    # A one-site reduction can only change the cover number at the site's parent.
    ch, par, internal = verifier.cached_topology(tree)
    ranks=dict(zip(internal,q))
    rows = [{j for j,mask in enumerate(state) if mask >> v & 1} for v in ch]
    result=[]
    for v,p in par.items():
        if len(rows[v])<2:
            continue
        for j in sorted(rows[v]):
            if any(j in rows[c] for c in ch[v]):
                continue
            affected=[rows[c]-{j} if c==v else rows[c] for c in ch[p]]
            if verifier.hitting(affected)==ranks[p]:
                result.append((j,v))
    return tuple(result)


def brute(tree,q,state):
    result=[]
    for j,mask in enumerate(state):
        for v in range(1,len(verifier.cached_topology(tree)[0])):
            if not mask >> v & 1:
                continue
            alt=list(state)
            alt[j] ^= 1<<v
            try:
                if verifier.profile_check(tree,len(state),alt)==list(q):
                    result.append((j,v))
            except verifier.InterfaceNotPreserved:
                continue
    return sorted(result)


def positive(legal,owners):
    active={(label,site) for (label,_),site in owners.items()}
    return [cut for cut in legal if cut in active]


def prepared():
    tree=verifier.SHAPES['G']
    ch,_,internal=verifier.cached_topology(tree)
    q=(1,2,2,2)
    y,z,x=0,1,2
    starts=[]
    paths=[]
    arms=[]
    for held in ch[0]:
        rows=[{y,z,x}]
        for v in ch[0]:
            rows.extend(([y,z,x] if v==held else [y,z], [y],[y],[z]))
        state=[sum(1<<v for v,row in enumerate(rows) if j in row) for j in (y,z,x)]
        assert verifier.profile_check(tree,3,state)==list(q)
        path=producer.normalize(state,tree,3,list(q))
        starts.append(state)
        paths.append(path)
        common=path[2]
        owners=initial_owners(state)
        legal=sorted(legal_losses(tree,q,tuple(common)))
        assert legal==brute(tree,q,common)==[(x,v) for v in ch[0]]
        assert positive(legal,owners)==[(x,held)]
        selected, reads, edits=first_read(state,representation(ch,dict(zip(internal,q))))
        assert all(add for _,_,add in edits) and len(edits)==2
        forced=common[:]
        forced[x]^=1<<held
        before, after=typed_step(common,forced,owners,x,ch)
        assert (before,after)==(1,2)
        verifier.path_check(tree,3,list(q),[common,forced],common,forced)
        arms.append(dict(original_at=held,start=state,common=common,all_legal_losses=legal,
                         unique_positive=positive(legal,owners)[0],parent_prior=sorted(root_ids(owners)),
                         grade_on_positive_cut=[before,after],hypothetical_post=forced,
                         actual_first_anchor=selected,actual_anchor_reads=reads,actual_next_edit=move(path[2],path[3])))
    assert paths[0][2:]==paths[1][2:]==paths[2][2:]
    # Enumerate the action on the unordered roles and branch names after expansion.
    # Relabel every column and permute the three identical rooted branches back to physical sites.
    ns=0
    for perm_sites in permutations(ch[0]):
        site_map={0:0}
        for v,w in zip(ch[0],perm_sites):
            site_map[v]=w
            site_map.update(zip(ch[v],ch[w]))
        for labels in permutations(range(3)):
            for state,arm in zip(starts,arms):
                def transport(table):
                    out=[0]*3
                    for j,mask in enumerate(table):
                        out[labels[j]]=sum(1<<site_map[v] for v in ch if mask >> v & 1)
                    return out
                reordered=transport(state)
                pth=producer.normalize(reordered,tree,3,list(q))
                assert pth[2]==transport(arm['common'])
                losses=brute(tree,q,pth[2])
                assert positive(losses,initial_owners(reordered))==[(labels[x],site_map[arm['original_at']])]
                ns+=1
    pairs=[]
    for a,b in combinations(range(3),2):
        v,w=ch[0][a],ch[0][b]
        result=compare(tree,list(q),starts[a],starts[b],paths[a],x,v,w)
        pairs.append(dict(sites=[v,w],**result))
    return dict(shape='G',ranks=q,labels=dict(x=x,y=y,z=z),arms=arms,pairs=pairs,
                renamed_preparations_checked=ns,stock_common_suffix=paths[0][2:])


def archived():
    counts=Counter()
    examples={}
    for num,c in enumerate(certificate()['cases']):
        s=c['spec'];tree=verifier.SHAPES[s['tree']];q=tuple(s['q'])
        ch,par,internal=verifier.cached_topology(tree)
        rank=dict(zip(internal,q))
        start=c['start']
        if not eligible(ch,par,rank,start):
            continue
        _,_,edits=first_read(start,representation(ch,rank))
        owners=initial_owners(start)
        tags=set()
        for i,row in enumerate(c['path'][:len(edits)+1]):
            if tuple(verifier.profile_check(tree,len(row),row))==q:
                counts['exact_frame_visits']+=1
                legal=legal_losses(tree,q,tuple(row))
                available=positive(legal,owners)
                if len(available)==1:
                    def add(tag):
                        counts[tag]+=1
                        tags.add(tag)
                        examples.setdefault(tag,dict(case=num,frame=i,at_anchor_read=i==len(edits),
                            all_legal=legal,positive=available,stock_next_prefix_edit=edits[i] if i<len(edits) else None))
                    add('unique_positive')
                    if len(legal)>1:
                        add('unique_only_after_grade_test')
                    if i==len(edits):
                        add('unique_at_anchor_read')
                    elif tuple(edits[i])==(*available[0],False):
                        add('stock_next_is_the_unique_positive')
                        if len(legal)>1:
                            add('stock_next_matches_only_after_grade_test')
                    else:
                        add('stock_next_is_another_edit')
            if i<len(edits):
                transfer(owners,*edits[i],par)
        counts.update('cases_'+tag for tag in tags)
    return dict(counts=counts,examples=examples)


if __name__=='__main__':
    print(json.dumps(dict(prepared=prepared(),archived=archived()),indent=2,sort_keys=True))
