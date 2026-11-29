"""Compare a leaf-choice criterion to the complete archived loss/normalization graph."""
from functools import lru_cache
from itertools import product
import json

from fork_liveness import accepted_losses
from reconstructed_copy import preparation, trees
from replay import producer, verifier
from two_sided_receiver import holdings


def nonempty(row):
    return [frozenset(x for j,x in enumerate(sorted(row)) if mask & (1<<j))
            for mask in range(1,1<<len(row))]


def make_shape(parents):
    children = [tuple(i for i,p in enumerate(parents) if p==v) for v in range(len(parents))]
    order = []
    def walk(v):
        order.append(v)
        return tuple(walk(i) for i in children[v])
    shape = walk(0)
    return children,shape,order


def finish_leaves(rows, children):
    leaves = [i for i,cs in enumerate(children) if not cs]
    for assignment in product(*(sorted(rows[i]) for i in leaves)):
        final = list(rows)
        for i,x in zip(leaves,assignment):
            final[i]=frozenset({x})
        for i in reversed(range(1,len(rows))):
            if children[i]:
                final[i]=frozenset.union(*(final[c] for c in children[i]))
        yield tuple(final)


def maximum_matching(leaves):
    @lru_cache(None)
    def size(i,used):
        if i==len(leaves):
            return 0
        return max([size(i+1,used)]+[1+size(i+1,used|{x}) for x in leaves[i]-used])
    return size(0,frozenset())


def panel(parents,k):
    children,shape,order = make_shape(parents)
    assert all(parent<i for i,parent in enumerate(parents))
    root=frozenset(range(k))
    def states(prefix):
        if len(prefix)==len(parents):
            yield prefix
            return
        for row in nonempty(prefix[parents[len(prefix)]]):
            yield from states(prefix+(row,))
    universe = sorted(states((root,)),key=lambda s:sum(map(len,s)))
    def encode(rows):
        return tuple(sum(1<<j for j,i in enumerate(order) if x in rows[i]) for x in range(k))
    @lru_cache(None)
    def profile(rows):
        return tuple(verifier.profile_check(shape,k,list(encode(rows))))
    goals={}
    for rows in universe:
        raw=list(encode(rows))
        q=list(profile(rows))
        goal=verifier.model(shape,q,k)[2]
        path=producer.normalize(raw,shape,k,q)
        verifier.path_check(shape,k,q,path,raw,goal)
        if tuple(q) in goals:
            assert goals[tuple(q)]==tuple(goal)
        goals[tuple(q)]=tuple(goal)
    assert len(set(goals.values()))==len(goals)
    for goal in set(goals.values()):
        rows=tuple(frozenset(x for x,col in enumerate(goal) if col & (1<<order.index(i)))
                   for i in range(len(parents)))
        assert not accepted_losses(rows,parents)
    outcomes={}
    unique=delayed=0
    for rows in universe:
        q=profile(rows)
        next_rows=[holdings(r['after'],len(rows)) for r in accepted_losses(rows,parents).values()]
        seen={goals[q]}
        for end in next_rows:
            seen.update(outcomes[end])
        outcomes[rows]=seen
        final_profiles={profile(f) for f in finish_leaves(rows,children)}
        assert (len(seen)==1)==(final_profiles=={q})
        unique+=len(seen)==1
        delayed+=len(seen)>1 and all(profile(end)==q for end in next_rows)
        if all(not children[c] for c in children[0]):
            assert (len(seen)==1)==(q[0]==maximum_matching(rows[1:]))
    return dict(parents=parents,palette=k,tables=len(universe),unique_full_endpoint=unique,
                nonunique_without_immediate_profile_change=delayed)


def fork_case():
    names,base,q=preparation()
    p1=names.index('P1')
    pending=tuple(r|{1} if i==p1 else r for i,r in enumerate(base))
    results=[]
    for parent in trees(pending,q):
        kids,_,_=make_shape(parent)
        # Both compatible trees have only one assignment: every tip is already a singleton.
        terminal,=finish_leaves(pending,kids)
        assert terminal==base
        cuts=accepted_losses(pending,parent)
        assert set(cuts)=={(p1,1)} and not cuts[p1,1]['trigger'] and not accepted_losses(base,parent)
        results.append(dict(complete_loss_endpoints=1,initial_options=1,trigger=False))
    return results


if __name__=='__main__':
    panels = [panel(p,k) for p,k in [((-1,0,0),3),((-1,0,0,0),3),((-1,0,0,0,0),2),
                                      ((-1,0,1,1,0),3),((-1,0,1,1,0,4,4),2)]]
    print(json.dumps(dict(panels=panels, P1=fork_case()),indent=2,sort_keys=True))
