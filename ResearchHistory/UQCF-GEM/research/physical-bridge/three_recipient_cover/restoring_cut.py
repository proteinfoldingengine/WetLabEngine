"""Classify next exact restorations independently of sibling and palette priorities."""
from collections import Counter, defaultdict, deque
from functools import cache
from itertools import permutations, product
import json

from independent import reconstruct
from replay import outer, raw, seeded, v, p, Q, T

LABELS = range(3)
SITES = range(4)
ASSIGN = tuple(permutations(SITES,3))
SINGLE = (1,2,4)

@cache
def rank(rows):
    return min(mask.bit_count() for mask in range(1,8) if all(mask&r for r in rows))

def code(i,x,add=False):
    return 2*(10*x+2+i)+int(add)

def moves(rows):
    for i,r in enumerate(rows):
        for x in LABELS:
            changed = r^(1<<x)
            if changed:
                nextrows = rows[:i]+(changed,)+rows[i+1:]
                yield code(i,x,not r&(1<<x)),nextrows

@cache
def menus(rows):
    missing = [s for s in SINGLE if s not in rows]
    cuts = set()
    if len(missing)==1:
        s = missing[0]
        for i,r in enumerate(rows):
            if s&r and r.bit_count()==2:
                cuts.add(code(i,(r^s).bit_length()-1))
    measured = {e for e,nxt in moves(rows) if rank(nxt)==3}
    assert cuts == measured
    originals = {code(i,x) for i,r in enumerate(rows) for x in LABELS if r&(1<<x)}
    assignments = [a for a in ASSIGN if all(rows[a[x]] & (1<<x) for x in LABELS)]
    forced = originals.copy()
    for a in assignments:
        forced &= {code(i,x) for i,r in enumerate(rows) for x in LABELS
                   if r&(1<<x) and i in a and a[x]!=i}
    # Direct, independent enumeration of all reachable exact subtables.
    possibilities = [tuple(k for k in range(1,8) if k&r==k) for r in rows]
    endpoints = [e for e in product(*possibilities) if rank(e)==3]
    assert bool(endpoints)==bool(assignments)
    if not endpoints:
        return tuple(sorted(cuts)), None
    direct = {code(i,x) for i,r in enumerate(rows) for x in LABELS if r&(1<<x)
              and all(not end[i]&(1<<x) for end in endpoints)}
    assert forced==direct
    return tuple(sorted(cuts)),tuple(sorted(forced))

def board(initial):
    return raw([range(5),range(3),*[(x,) for x in initial],(3,4),(3,),(4,),(3,)],range(5))

def verify(initial,word,order,pal):
    sites=(0,1,*(2+i for i in order),6,7,8,9)
    cols=pal+(3,4)
    path=seeded(board(initial),word,10)
    permuted=[[sum(1<<j for j,i in enumerate(sites) if st[x]&(1<<i)) for x in cols] for st in path]
    goal=v.model((Q,T),[2,3,2],5)[2]
    return v.path_check((Q,T),5,[2,3,2],permuted,permuted[0],goal)

def scan():
    counts=Counter()
    examples={}
    by_state=defaultdict(dict)
    for initial in product(LABELS,repeat=4):
        if len(set(initial))<3: continue
        for order in permutations(SITES):
            for pal in permutations(LABELS):
                word,frames,events,endpoint=reconstruct(initial,order,pal)
                stock,peak=outer(initial,order,pal,False)
                assert stock==word and peak<=1
                counts['calls']+=1
                transfers={event[0] for event in events}
                for j,rows in enumerate(frames):
                    if rank(rows)!=2: continue
                    cutset,forced=menus(rows)
                    assert forced is not None
                    counts['visits']+=1
                    counts['direct_'+str(len(cutset))]+=1
                    counts['monotone_forced_'+str(len(forced))]+=1
                    e=word[j]
                    orig=(not e%2 and initial[(e//2)%10-2]==(e//2)//10 and e not in word[:j])
                    for yes,key in [(e in forced,'next_monotone_forced'),
                                    (e in forced and orig,'next_original_monotone_forced'),
                                    (e in forced and j+1 in transfers,'transfer_monotone_forced')]:
                        if yes: counts[key]+=1
                    if len(cutset)!=1: continue
                    cut=cutset[0]
                    take=e==cut
                    source=(cut//2)%10-2
                    label=(cut//2)//10
                    prior=initial[source]==label and cut not in word[:j]
                    counts['unique_taken' if take else 'unique_deferred']+=1
                    if cut in forced: counts['unique_monotone_forced']+=1
                    if prior: counts['unique_original']+=1
                    if take and prior: counts['unique_taken_original']+=1
                    if take and j+1 in transfers: counts['unique_taken_transfer']+=1
                    if take and (j+1 not in transfers) and j+2 in transfers: counts['unique_taken_before_transfer']+=1
                    if take and j==len(word)-1: counts['unique_taken_last_edit']+=1
                    if take and all(j+1 > t+1 for t in transfers): counts['unique_taken_after_transfer_loop']+=1
                    if take and not any(b%2 for b in word[j:]): counts['unique_taken_terminal_deletion_suffix']+=1
                    w=dict(initial=initial,order=order,palette=pal,frame=j,rows=rows,
                           word=word.hex(),cut=cut,forced=forced,endpoint=endpoint)
                    if not take and prior: examples.setdefault('deferred_original',w)
                    by_state[(initial,rows,cut)].setdefault((take,prior),w)
                    if take and prior and cut in forced:
                        examples.setdefault('stock_forced_original',w)
    for pair in by_state.values():
        if (True,True) in pair and (False,True) in pair:
            examples['taken_or_deferred_same_start']=[pair[(True,True)],pair[(False,True)]]
            break
    counts['same_start_intact_taken_and_deferred_groups']=sum(
        (True,True) in pair and (False,True) in pair for pair in by_state.values())
    return counts,examples

def signed_reach():
    states=[r for r in product(range(1,8),repeat=4) if rank(r)>=2]
    counts=Counter()
    for rows in states:
        if rank(rows)==2:
            cuts,forced=menus(rows)
            counts['rank_two_tables']+=1
            if forced is None: counts['no_monotone_completion']+=1
            elif forced: counts['some_monotone_forced']+=1
    for i in SITES:
        for x in LABELS:
            able={r for r in states if rank(r)==3 and r[i]&(1<<x)}
            queue=deque(able)
            while queue:
                for _,nxt in moves(queue.popleft()):
                    if nxt[i]&(1<<x) and rank(nxt)>=2 and nxt not in able:
                        able.add(nxt)
                        queue.append(nxt)
            for r in states:
                if rank(r)==2 and r[i]&(1<<x):
                    counts['occupied_rank_two_incidences']+=1
                    if r in able: counts['signed_continuous_to_exact']+=1
    return counts

def focus(w):
    initial=w['initial']
    order=w['order']
    pal=w['palette']
    word=bytes.fromhex(w['word'])
    before=word[:w['frame']]
    assert word[w['frame']:]==bytes([50])
    assert outer(initial,order,pal,True)==(word,1)
    # After the identical prefix, keep physical 2 at site 5 and reach exact rank.
    alternate=bytes([code(2,1,True),code(2,2),code(3,1)])
    preserve=before+alternate
    reverse=bytes(e^1 for e in reversed(alternate))
    delayed=preserve+reverse+bytes([50])
    assert verify(initial,word,order,pal)==verify(initial,delayed,order,pal)==1
    assert verify(initial,preserve,order,(0,1,2))==1
    states=seeded(board(initial),preserve,10)
    assert all(s[2] & (1<<5) for s in states)
    local_nodes=p.layout(Q)
    results=[]
    for segment in (before,word,preserve):
        state=seeded(board(initial),segment,10)[-1]
        local=[(col>>1)&31 for col in state[:3]]
        try:
            p.require_exact_parent(local,local_nodes,3)
        except ValueError as exc:
            assert str(exc)=='recursive call requires exact parent'
            results.append('rejected')
        else:
            results.append('passed')
    assert results==['rejected','passed','passed']
    return dict(factual=word.hex(),preserved=preserve.hex(),same_endpoint=delayed.hex(),
                guard=results,physical_endpoints=[seeded(board(initial),s,10)[-1] for s in (word,preserve)])

if __name__=='__main__':
    counts,examples=scan()
    print(json.dumps(dict(stock=counts,examples=examples,finite_domain=signed_reach(),focal_control=focus(examples["stock_forced_original"])),sort_keys=True,indent=2))
