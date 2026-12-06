"""Check endpoint-forced reads on the local transition graph including every spare choice."""
from collections import deque
from itertools import permutations, combinations
import json
from witness import TARGET
from panel import case_at, run, Trace


def moves(state):
    row, tips=state
    for label in range(5):
        if label not in row:
            yield (row|{label},tips), None
        elif len(row)>2:
            if label in tips:
                recipient=tips.index(label)
                for spare in sorted(row-set(tips)):
                    new=list(tips)
                    new[recipient]=spare
                    yield (row-{label},tuple(new)),(recipient,label,spare)
            else:
                yield (row-{label},tips),None


def reach(initial,target,forbidden=None):
    queue=deque([initial])
    visited={initial}
    while queue:
        cur=queue.popleft()
        for nxt,edit in moves(cur):
            if edit is not None and edit[:2]==forbidden:
                continue
            if nxt not in visited:
                visited.add(nxt)
                queue.append(nxt)
    return len(visited),sorted(tips for row,tips in visited if row==target)


def check():
    target=frozenset(TARGET[5])
    detailed=[]
    for shift,join,edge in [(2,22,28),(4,30,36)]:
        c=case_at(0,tuple(range(5)),shift)
        c["identity"][3]["target"]=TARGET
        r,errors=run(c)
        assert not errors
        t=Trace(0,tuple(range(5)),shift,r)
        def local(k):
            return frozenset(t.roots[k][5]),tuple(row[0] for row in t.fine[k][17:19])
        joined=local(join)
        owner4=joined[1].index(4)
        assert reach(joined,target)[1] and not reach(joined,target,(owner4,4))[1]
        pre=local(edge)
        owner2=pre[1].index(2)
        alternatives={}
        for after,e in moves(pre):
            if e is None or e[:2]!=(owner2,2):continue
            mark=e[2]
            all_count,ends=reach(after,target)
            blocked_count,blocked_ends=reach(after,target,(owner2,mark))
            assert ends and not blocked_ends
            alternatives[mark]=dict(all_reachable_states=all_count,without_read=blocked_count,
                                    marked_tip=17+owner2)
        assert set(alternatives)=={0,1}
        assert reach(pre,target,(owner2,2))[1] # Local completion keeping the original role 2.
        detailed.append(dict(shift=shift,forced_tip_for_role_4_from_join=17+owner4,
                             compulsory_read_of_either_replacement=alternatives))
    # For every starting state, the reachable component that avoids a particular tip loss
    # has exactly the states keeping that tip unchanged. Its possible final rows give the converse.
    cases=0
    for n in range(2,6):
        for row in combinations(range(5),n):
            for tips in permutations(row,2):
                start=frozenset(row),tips
                for idx,x in enumerate(tips):
                    # All rows accessible without this loss follow also by a direct
                    # union-before-removal construction. Confirm by a single graph traversal.
                    queue=deque([start])
                    seen={start}
                    while queue:
                        for nxt,e in moves(queue.popleft()):
                            if (e is not None and e[:2]==(idx,x)) or nxt in seen:continue
                            seen.add(nxt)
                            queue.append(nxt)
                    expected={(frozenset(R),z) for k in range(2,6) for R in combinations(range(5),k)
                              for z in permutations(R,2) if z[idx]==x}
                    assert seen==expected
                    cases+=1
    return dict(local_start_and_mark_cases=cases,complete_call_boundaries=detailed)

if __name__=="__main__":
    print(json.dumps(check(),sort_keys=True,indent=2))
