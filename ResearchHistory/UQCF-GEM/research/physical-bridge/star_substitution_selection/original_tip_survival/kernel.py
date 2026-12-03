"""Independent reachability on the two-role binary peer with its parent retained."""
from collections import Counter, defaultdict, deque
import json

# Sites 0,1,2 are H and its left and right tip. -1 is H's retained parent.
# The six original units are indexed by (original site, role).
KEYS=tuple((s,z) for s in range(3) for z in range(2))
INITIAL=((3,3,3),tuple(s for s,z in KEYS))


def successors(state,exact):
    rows,owners=state
    for s in range(3):
        for z in range(2):
            bit=1<<z
            new=list(rows)
            new[s]^=bit
            if not all(new) or (new[1]|new[2]) & ~new[0]:
                continue
            if exact and not new[1]&new[2]:
                continue
            dropping=bool(rows[s]&bit)
            units=tuple(i for i,(_,role) in enumerate(KEYS) if dropping and role==z and owners[i]==s)
            future=list(owners)
            for i in units:
                future[i]= -1 if s==0 else 0
            yield (tuple(new),tuple(future)), (s,z,'-' if dropping else '+'), units


def survivors(state):
    _,owners=state
    return tuple(sum(1<<z for i,(s,z) in enumerate(KEYS) if s==tip and owners[i]==tip) for tip in (1,2))


def compact(state):
    rows,_=state
    return rows in ((1,1,1),(2,2,2))


def solve(exact):
    todo=deque([INITIAL])
    out={}
    incoming=defaultdict(list)
    while todo:
        s=todo.popleft()
        if s in out:
            continue
        moves=list(successors(s,exact))
        out[s]=moves
        for t,edit,units in moves:
            incoming[t].append(s)
            if t not in out:
                todo.append(t)
    ends={s for s in out if compact(s) and all(survivors(s))}
    live=set(ends)
    todo=deque(ends)
    while todo:
        for parent in incoming[todo.popleft()]:
            if parent not in live:
                live.add(parent)
                todo.append(parent)
    assert live=={s for s in out if survivors(s)[0]&survivors(s)[1]}
    all_receipts=[]
    for lost in (0,1):
        boundary=INITIAL
        for sign in ('-','+'):
            boundary,= [t for t,act,_ in out[boundary] if act==(1,lost,sign)]
        assert boundary[0]==INITIAL[0] and survivors(boundary)==(3^(1<<lost),3)
        # Enumerate all words of original-moving events until the first viable compact return.
        start=(boundary,())
        visit={start}
        todo=deque([start])
        words=set()
        while todo:
            s,word=todo.popleft()
            if s in ends:
                words.add(word)
                continue
            for nxt,act,units in out[s]:
                if nxt not in live:
                    continue
                ext=word+((act[0],act[1],tuple(KEYS[i][0] for i in units)),) if units else word
                key=(nxt,ext)
                if key not in visit:
                    visit.add(key)
                    todo.append(key)
        expected=((2,lost,(2,)),(0,lost,(0,1,2)))
        assert words=={expected}
        available=[act for t,act,units in out[boundary] if t in live]
        positive=[act for t,act,units in out[boundary] if units and t in live]
        assert positive==[(2,lost,'-')]
        assert len(available)>1
        all_receipts.append(dict(prior_lost=lost,holdings=boundary[0],owners=boundary[1],
                                 viable_immediate_moves=available,only_positive_word=expected))
    return dict(reachable_augmented_states=len(out),viable=len(live),compact_surviving=len(ends),
                directed_transitions=sum(map(len,out.values())),forks=all_receipts)


if __name__=='__main__':
    print(json.dumps(dict(exact=solve(True),excursion_one=solve(False)),indent=2,sort_keys=True))
