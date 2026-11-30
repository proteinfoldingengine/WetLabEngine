"""Enumerate the native, undirected star graph without prescribing an edited site."""
from collections import Counter, defaultdict, deque
from functools import lru_cache
from itertools import combinations, permutations, product
import json
from census import event_counts
from replay import ORDERS, archive, edit, get_route, pretty

PALETTE=frozenset(range(3))


def unpack(state):
    return tuple(frozenset(j for j in PALETTE if mask & (1<<j)) for mask in state)


@lru_cache(None)
def rank(rows):
    for size in (1,2,3):
        if any(all(row.intersection(p) for row in rows) for p in combinations(PALETTE,size)):
            return size
    raise ValueError("empty row")


@lru_cache(None)
def menu(rows,low,high):
    options={}
    for i,old in enumerate(rows):
        for j in PALETTE:
            new=old^{j}
            if not new:
                continue
            state=rows[:i]+(new,)+rows[i+1:]
            if low<=rank(state)<=high:
                options[i,j,1 if j in new else -1]=state
    return options


def distances(start,low,allowed=lambda _:True):
    distance={start:0}
    queue=deque([start])
    while queue:
        here=queue.popleft()
        for nxt in menu(here,low,3).values():
            if nxt not in distance and allowed(nxt):
                distance[nxt]=distance[here]+1
                queue.append(nxt)
    return distance


def shortest(start,goal,low):
    d=distances(goal,low)
    def descend(here):
        if here==goal:
            return [()]
        return [(action,)+tail for action,nxt in menu(here,low,3).items()
                if d[nxt]+1==d[here] for tail in descend(nxt)]
    return set(descend(start)),len(d)


def check_eligibility():
    tested=0
    for s in range(4):
        others=[v for v in range(4) if v!=s]
        for color_order in permutations(range(3)):
            for kept,lost in permutations(range(3),2):
                values=[None]*4
                values[s]=frozenset((kept,lost))
                for v,j in zip(others,color_order):
                    values[v]=frozenset({j})
                before=tuple(values)
                old=menu(before,3,3)
                after=old[s,lost,-1]
                d=others[color_order.index(kept)]
                eligible=set(menu(after,3,3))
                assert {v for v,j,sign in old}=={s}
                assert {e for e in eligible if e[0]!=s}=={(d,j,1) for j in PALETTE-{kept}}
                assert (d,lost,1) not in old and (s,lost,1) in eligible
                tested+=1
    return tested


def check_observed(routes):
    groups=Counter()
    exceptions=[]
    for rows,results in event_counts(routes).items():
        by_first=defaultdict(set)
        for first,second in results:
            by_first[first].add(second)
        start=unpack(rows)
        q=rank(start)
        for first,seconds in by_first.items():
            if first is None or first[2]!=-1 or len(seconds)!=1:
                continue
            second=next(iter(seconds))
            if second is None or first[0]==second[0]:
                continue
            groups["total"]+=1
            groups["second_is_loss" if second[2]==-1 else "second_is_gain"]+=1
            old=menu(start,q,q)
            groups["second_legal_at_start"]+=int(second in old)
            groups["second_first_some_presentation"]+=int(second in by_first)
            groups["stock_reverse_order_pair"]+=int((second,first) in results)
            if second not in old or (second,first) not in results:
                exceptions.append([list(rows),pretty(first),pretty(second)])
    return {"counts":dict(groups),"exceptions":exceptions}


def check_graph(routes):
    start=(5,4,2,1)
    after=(1,4,2,1)
    goal=(1,2,4,1)
    a,b=unpack(after),unpack(goal)
    exact,size=shortest(a,b,3)
    one,_=shortest(a,b,2)
    witnessed=set()
    for sites,labels in ORDERS:
        _,_,path=get_route(routes,start,sites,labels)
        if path[1]==after and path[-1]==goal:
            witnessed.add(tuple(edit(u,v) for u,v in zip(path[1:],path[2:])))
    forbidden=lambda rows: all(rows[i] not in (frozenset({1}),frozenset({2})) for i in (0,3))
    old=menu(unpack(start),3,3)
    new=menu(a,3,3)
    assert witnessed==exact
    return {"initial_menu":sorted(map(pretty,old)),"post_loss_menu":sorted(map(pretty,new)),
            "exact_component_size":size,"exact_shortest_length":len(next(iter(exact))),
            "exact_shortest_routes":sorted([list(map(pretty,w)) for w in exact]),
            "all_shortest_routes_realized_by_stock":True,
            "endpoint_reachable_while_both_S_D_avoid_nonzero_singletons":b in distances(a,3,forbidden),
            "one_unit_shortest_length":len(next(iter(one))),"one_unit_shortest_count":len(one),
            "one_unit_all_shortest_avoid_S_D":all(all(e[0] in (1,2) for e in w) for w in one),
            "one_unit_remote_payload_legal_before_loss":(3,2,1) in menu(unpack(start),2,3)}


if __name__=="__main__":
    routes=archive()
    print(json.dumps({"doubleton_losses_checked":check_eligibility(),"focal_graph":check_graph(routes),
                      "conditional_census":check_observed(routes)},indent=2,sort_keys=True))
