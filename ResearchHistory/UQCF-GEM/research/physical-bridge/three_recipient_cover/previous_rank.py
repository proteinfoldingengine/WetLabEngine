"""Two successive physical rank evaluations on the frozen Q-first family."""
from collections import Counter, defaultdict
from itertools import permutations, product
import json

from independent import reconstruct
from replay import outer, p, Q, T, codes, raw, seeded
from unittest.mock import patch
from restoring_cut import board, code, menus, rank, verify


def local_coordinate(rows):
    columns = [1 | sum(1 << (i+1) for i,row in enumerate(rows) if row & (1<<x))
               for x in range(3)]
    return p.coordinate(columns, [1,2,3,4])


def run():
    calls = 0
    cells = Counter()
    group_data = defaultdict(dict)
    examples = {}
    endpoint_matches = Counter()
    unconditional = Counter()
    five_bit = Counter()
    for initial in product(range(3),repeat=4):
        if len(set(initial))!=3:
            continue
        for order in permutations(range(4)):
            for palette in permutations(range(3)):
                word,frames,_,end = reconstruct(initial,order,palette)
                assert outer(initial,order,palette,False)==(word,1)
                calls += 1
                ranks = [local_coordinate(rows) for rows in frames]
                assert ranks==[rank(rows) for rows in frames]
                sizes = [sum(r.bit_count() for r in rows) for rows in frames]
                assert all((r[0]|r[1]|r[2]|r[3])==7 for r in frames)
                end_masks = tuple(1<<x for x in end)
                for j,rows in enumerate(frames):
                    if ranks[j]!=2:
                        continue
                    predicts_return = sizes[j]==5 and ranks[j-1]==2
                    actual_return = ranks[j+1]==3
                    assert predicts_return==actual_return
                    unconditional[actual_return]+=1
                    cuts,_ = menus(rows)
                    if len(cuts)!=1:
                        continue
                    cut = cuts[0]
                    taken = word[j]==cut
                    prev = ranks[j-1]
                    count = sizes[j]
                    cells[(count,prev,taken)] += 1
                    assert taken==(count==5 and prev==2)
                    nxt = list(rows)
                    x,site = divmod(cut//2,10)
                    nxt[site-2] ^= 1<<x
                    if count==5:
                        original = initial[site-2]==x
                        intact = original and cut not in word[:j]
                        assert intact==original
                        if original:
                            assert taken
                        five_bit[(original,taken)] += 1
                    reaches_goal = tuple(nxt)==end_masks
                    endpoint_matches[(reaches_goal,taken)] += 1
                    if taken:
                        assert reaches_goal and j+1==len(word)
                    original_owners = tuple(1 if code(i,z) in word[:j] else i+2
                                            for i,z in enumerate(initial))
                    histories = tuple(bytes(e for e in word[:j] if (e//2)%10==i) for i in range(2,6))
                    case=dict(start=initial,order=order,palette=palette,frame=j,
                              previous_rank=prev,rows=rows,endpoint=end,word=word.hex(),cut=cut)
                    keys={'table':(), 'start':(initial,), 'previous_rank':(prev,),
                          'start_palette':(initial,palette), 'origin_owners':(initial,original_owners), 'site_words':(initial,histories),
                          'goal':(end,), 'start_goal':(initial,end),
                          'start_goal_palette':(initial,end,palette),
                          'same_call':(initial,order,palette)}
                    for name,extra in keys.items():
                        entry = group_data[name].setdefault((rows,*extra),{})
                        if not taken in entry:
                            if entry and name not in examples:
                                examples[name]=[entry[not taken],case]
                            entry[taken]=case
    groups = {name:[len(table),sum(len(v)>1 for v in table.values())]
              for name,table in group_data.items()}
    format_key = lambda key: ','.join(map(str,key))
    return dict(calls=calls,all_rank_two_next_exact={str(k):v for k,v in unconditional.items()},
                five_membership_original_taken={format_key(k):v for k,v in five_bit.items()},
                cells={format_key(k):v for k,v in cells.items()},
                goal_match={format_key(k):v for k,v in endpoint_matches.items()},
                groups=groups,examples=examples)


def alternate():
    initial=(0,0,1,2)
    order=(0,1,2,3)
    palette=(0,2,1)
    stock,_=outer(initial,order,palette,False)
    assert stock[-1]==50
    before=stock[:-1]
    # Reach exact rank while keeping 2@5, return to the original boundary, then finish.
    route=bytes([code(2,1,True),code(2,2),code(3,1)])
    control=before+route+bytes(e^1 for e in reversed(route))+stock[-1:]
    assert verify(initial,stock,order,palette)==verify(initial,control,order,palette)==1
    raw=board(initial)
    paths=[seeded(raw,w,10) for w in (stock,control)]
    def rows(state):
        return tuple(sum(1<<x for x in range(3) if state[x] & (1<<i)) for i in range(2,6))
    traces=[[local_coordinate(rows(s)) for s in path] for path in paths]
    k=len(before)
    assert paths[0][:k+1]==paths[1][:k+1] and paths[0][-1]==paths[1][-1]
    assert traces[0][:k+1]==traces[1][:k+1] and traces[0][k-1:k+1]==[2,2]
    assert traces[1][k+3]==3 and paths[1][k+3][2] & (1<<5)
    return dict(stock=stock.hex(),control=control.hex(),ranks=traces)

def guard_control():
    # Full native normalizer, with a single counterfactual return value in treated runs.
    initial=(0,0,1,2)
    palette=(0,2,1)
    order=(0,1,2,3)
    stock,frames,_,_=reconstruct(initial,order,palette)
    # For the terminal frame 9 decision the preceding rank was measured on frame 8.
    point=frames[-3]
    rows=[{x for x in range(3) if mask & (1<<x)} for mask in point]
    sentinel=raw([range(3),*rows],palette)
    full_palette=palette+(3,4)
    full_input=raw([range(5),range(3),*[(x,) for x in initial],(3,4),(3,),(4,),(3,)],full_palette)
    old=p.coordinate
    outcomes={}
    for reported in (2,3,1):
        hits=[]
        def answer(state,children):
            value=old(state,children)
            if list(children)==[1,2,3,4] and list(state)==sentinel:
                assert value==2
                hits.append(value)
                return reported
            return value
        with patch.object(p,'coordinate',answer):
            try:
                path=p.normalize(full_input,(Q,T),5,[2,3,2])
            except p.ConstructionFailure as exc:
                assert reported==1 and str(exc)=='unguarded root path'
                outcomes[reported]='rejected'
            else:
                assert reported in (2,3)
                assert codes(path,list(range(10)),full_palette)==stock
                outcomes[reported]=stock.hex()
        assert hits==[2]
    return dict(physical_rows=point,results=outcomes)

if __name__=='__main__':
    print(json.dumps(dict(scan=run(),control=alternate(),gate=guard_control()),sort_keys=True,indent=2))
