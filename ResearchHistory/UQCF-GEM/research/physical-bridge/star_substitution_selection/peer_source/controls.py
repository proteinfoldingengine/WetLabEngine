"""Exhaust the exact contractions and the three-role compact interface."""
from collections import Counter
from itertools import combinations, permutations, product
import json
import sys
from replay import (G, H, HERE, K, L, NODES, R, TREE, V, columns, edges,
                    profile, source, stock, table, traced, verifier)

sys.path.insert(0, str(HERE.parent / "clearance_order_and_custody"))
from grade import ledger


def primitive_deletions(start):
    states = [tuple(start)]
    transitions = []
    for state in states:
        for z, mask in enumerate(state):
            for site in range(1, len(NODES)):
                if not mask >> site & 1:
                    continue
                target = list(state)
                target[z] ^= 1 << site
                target = tuple(target)
                try:
                    profile(target)
                except verifier.InterfaceNotPreserved:
                    continue
                if target not in states:
                    states.append(target)
                transitions.append(dict(source=states.index(state), target=states.index(target),
                                        site=site, role=z))
    return states, transitions


def graph(rows):
    return tuple((i,j) for i,j in combinations(range(3),2) if set(rows[i]) & set(rows[j]))


def compact_graphs():
    report = {}
    for widths in ((2,2,2),(2,1,2)):
        count = Counter()
        for rows in product(*(combinations(range(3),w) for w in widths)):
            if verifier.hitting(list(map(set,rows))) != 2:
                continue
            assert len(set.union(*map(set,rows))) == 3
            count[len(graph(rows))] += 1
        report[str(widths)] = count
    assert set(report[str((2,2,2))]) == {3}
    assert set(report[str((2,1,2))]) == {1,2}
    return report


def presentation_at_read(rows):
    counts = Counter()
    for sites, labels in product(permutations((G,H,L)),permutations(rows[V])):
        ordered = [V] + [t for s in sites for t in (s,*NODES[s])]
        raw = columns([[labels.index(z) for z in rows[v]] for v in ordered], 3)
        q = verifier.profile_check(R,3,raw)
        log = []
        path = stock.normalize(raw,R,3,q,trace=log)
        verifier.path_check(R,3,q,path,raw,verifier.model(R,q,3)[2])
        read, = [ev for ev in log if ev['kind'] == 'anchor']
        pair = sorted(sites[i] for i in read['pair'])
        counts[str((tuple(pair),labels[read['label']]))] += 1
    return counts


def verify_onward():
    order = (0,1,3,6,4,2,5)
    outer = (TREE,())
    nodes = stock.layout(outer)
    arms = []
    for extra in (False,True):
        initial = columns([list(range(7))] + table(source(extra),len(NODES)) + [[6]],7)
        q = verifier.profile_check(outer,7,initial)
        path = stock.normalize(initial,outer,7,q,order)
        canonical = verifier.model(outer,q,7)[2]
        verifier.path_check(outer,7,q,path,initial,[canonical[order.index(z)] for z in range(7)])
        # Inside child 1 the stock call uses the induced six-role order.
        inner_order = tuple(z for z in order if z != 6)
        inner = stock.normalize(source(extra),TREE,K, list(profile(tuple(source(extra)))),inner_order)
        project = lambda st: [(x>>1)&((1<<len(NODES))-1) for x in st[:6]]
        assert [project(st) for st in path[:len(inner)]] == inner
        records = ledger([table(st,len(nodes)) for st in path],nodes)
        region = (1+G,1+NODES[G][0],1+NODES[G][1])
        later = [(v,z,sign,list(orig)) for v,z,sign,orig in records[len(inner)-1:] if v in region]
        focal, = [e for e in later if e[:3] == (1+G,4,'-')]
        arms.append(dict(steps=len(path)-1,inner_steps=len(inner)-1,local_continuation=later,
                         packet=focal[-1],receiver=1+V))
    assert [e[:3] for e in arms[0]['local_continuation']] == [e[:3] for e in arms[1]['local_continuation']]
    assert arms[0]['packet'] == [] and arms[1]['packet'] == [1+G,1+NODES[G][1]]
    return arms


def nearest_compact(start):
    q = profile(tuple(start))
    _, _, widths = stock.data(TREE, list(q))
    start = tuple(start)

    def compact(state):
        return all(len(row) == widths[v] for v,row in enumerate(table(state,len(NODES))))

    surplus = [(v,len(row)-widths[v]) for v,row in enumerate(table(start,len(NODES)))
               if len(row) != widths[v]]
    frontier = [(start, [])]
    for depth in range(3):
        hits = [w for s,w in frontier if profile(s) == q and compact(s)]
        if hits:
            return dict(initial_surplus=surplus, distance=depth, shortest_paths=hits)
        if depth == 2:
            break
        following = []
        for state,word in frontier:
            for v in range(1,len(NODES)):
                for z in range(K):
                    target = list(state)
                    target[z] ^= 1 << v
                    target = tuple(target)
                    try:
                        ranks = profile(target)
                    except verifier.InterfaceNotPreserved:
                        continue
                    if sum(abs(r-t) for r,t in zip(ranks,q)) <= 1:
                        op = '+' if target[z] >> v & 1 else '-'
                        following.append((target,word+[(v,z,op)]))
        frontier = following
    raise AssertionError('no compact endpoint within two moves')


def detour(start):
    q = profile(tuple(start))
    _,_,widths = stock.data(TREE, list(q))
    state = list(start)
    s,t = NODES[H]
    word = [(s,5,'+'),(s,3,'-'),(t,3,'-'),(H,3,'-')]
    for v,z,op in word:
        assert bool(state[z] >> v & 1) == (op == '-')
        state[z] ^= 1 << v
        assert profile(tuple(state)) == q and state[5] >> t & 1
    rows = table(state,len(NODES))
    assert all(len(row)==widths[v] for v,row in enumerate(rows))
    return dict(word=word,terminal_peer=[rows[v] for v in (H,s,t)],
                original_tip_5_continuous=True)


def panel():
    order = (0,1,3,4,2,5)
    high = source(False)
    extra = source(True)
    q = profile(tuple(extra))
    states, moves = primitive_deletions(extra)
    assert len(states)==4 and len(moves)==3
    exact = [e for e in moves if profile(states[e['source']])==profile(states[e['target']])==q]
    tip = NODES[H][1]
    assert [(e['site'],e['role']) for e in exact]==[(tip,5),(H,5)]
    quiet = list(states[exact[0]['target']])
    assert {tuple(high),tuple(quiet)}=={states[e['target']] for e in moves if e['source']==0}
    assert profile(tuple(high)) != q and profile(tuple(quiet)) == q
    assert [e['source'] for e in moves].count(states.index(tuple(high))) == 0
    packets = ledger([table(m,len(NODES)) for m in [extra,quiet,states[exact[1]['target']]]],NODES)
    quiet_packet = ledger([table(m,len(NODES)) for m in [quiet,states[exact[1]['target']]]],NODES)
    assert packets[-1][-1]==(H,tip) and quiet_packet[0][-1]==(H,)

    runs = [traced(src,order) for src in (high,extra,quiet)]
    hist = []
    for run in runs:
        path,visits,reads,word = run
        qs = list(profile(tuple(path[0])))
        end = verifier.model(TREE,qs,K)[2]
        verifier.path_check(TREE,K,qs,path,path[0],[end[order.index(z)] for z in range(K)])
        hist.append(ledger([table(s,len(NODES)) for s in path],NODES))
    xa,xb = runs[1][0],runs[2][0]
    i,j = len(xa),len(xb)
    while i and j and xa[i-1]==xb[j-1]:
        i-=1
        j-=1
    assert xa[i:]==xb[j:] and i<len(xa)-1
    rows = []
    for offset,(a,b) in enumerate(zip(hist[1][i:],hist[2][j:]),1):
        assert a[:3]==b[:3]
        if a[-1]!=b[-1]:
            rows.append(dict(frames=[i+offset,j+offset],site=a[0],role=a[1],op=a[2],
                             extra_origins=a[-1],quiet_origins=b[-1]))
    transfer, = [r for r in rows if (r['site'],r['role'])==(H,5)]
    assert transfer['extra_origins']==(H,tip) and transfer['quiet_origins']==(H,)
    assert edges(xa)[0] == (NODES[H][0],5,'+') and profile(tuple(xa[1]))==q
    distances = [nearest_compact(s) for s in (high,extra,quiet)]
    assert [d['distance'] for d in distances] == [0,2,1]
    assert distances[1]['shortest_paths'] == [[(tip,5,'-'),(H,5,'-')]]
    return dict(nearest_compact=distances,alternative_compact=detour(extra),full_deletion_graph=moves,exact_states=[s for s in range(len(states)) if profile(states[s])==q],
                exact_forced_transfers=packets,quiet_legal_transfer=quiet_packet,
                both_exact_deletion_and_exact_gain_at_start=[exact[0],edges(xa)[0]],
                compact_interface=compact_graphs(),boundary_presentations=[
                    presentation_at_read(table(r[0][r[1][1]],len(NODES))) for r in runs[:2]],
                quiet_control=dict(order=order,common_suffix_frames=[i,j],same_subsequent_edits=len(xa)-1-i,
                                   different_origin_packets=rows,stock_reads=[runs[k][2] for k in (1,2)]),
                larger_call=verify_onward())


if __name__ == "__main__":
    print(json.dumps(panel(),indent=2,sort_keys=True))
