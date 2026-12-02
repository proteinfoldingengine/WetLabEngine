"""Reproduce archive records and audit the full state after four child calls."""
from collections import Counter, defaultdict
from itertools import product
import json
from worker import archive, edit, holdings, observe, packets, verifier, worker


def branch_bundle(start, label, child, children):
    return sorted(v for v in worker.vertices(children,child) if start[label]>>v&1)


def verify_bundles(run, tree):
    path = run['path']
    ch, par, _ = verifier.topology(tree)
    transfers, _ = packets(path,par)
    seen = set()
    for n, (label,v,payload) in transfers.items():
        expected = [] if (label,v) in seen else branch_bundle(path[0],label,v,ch)
        assert list(payload) == expected
        seen.add((label,v))
    return transfers


def suffix(run):
    return (tuple(map(tuple,run['path'][run['boundary']:])),run['roots'],tuple(run['clear']))


def inventory():
    doc = archive()
    verified = verifier.verify(doc)
    assert verified['status']=='VERIFIED'
    counts = Counter()
    groups = defaultdict(list)
    rich = []
    for i,row in enumerate(doc['records']):
        if row['identity'][0] not in ('N','R'):
            continue
        tree = verifier.frozen(row['tree'])
        q = row['q']
        if len(tree)!=4 or q[0]==4:
            continue
        start = row['start']
        run = observe(tree,q,start)
        assert run['path'] == row['path']
        counts['archived_'+row['identity'][0]] += 1
        transfers = verify_bundles(run,tree)
        ch,par,_ = verifier.topology(tree)
        key = (tree,tuple(q),len(start),tuple(tuple(holdings(start,c)) for c in ch[0]))
        groups[key].append((tuple(start),suffix(run)))
        for n,(x,c,payload) in transfers.items():
            if c not in ch[0] or not (run['boundary']<n<=run['lift_end']) or not payload:
                continue
            earlier = {origin for m,(j,v,origins) in transfers.items()
                       if m<=run['boundary'] and j==x and par[v]==c for origin in origins}
            if earlier:
                assert earlier<=set(payload)
                rich.append((i,n))
    for group in groups.values():
        assert len({s for initial,s in group})==1
    counts['matched_groups_with_distinct_initial_tables'] = sum(
        len({start for start,s in group})>1 for group in groups.values())
    counts['distinct_boundaries'] = len(groups)
    counts['outward_cuts_forwarding_first_pass_originals'] = len(rich)
    counts['archive_calls_with_onward_original'] = len({i for i,n in rich})
    return {'verified_certificate_records':verified['records'],'counts':counts}


def nine_site():
    leaf = ()
    binary = (leaf,leaf)
    tree=(binary,leaf,leaf,binary)
    ch,par,_ = verifier.topology(tree)
    left,peer_a,peer_b,right = ch[0]
    tips=ch[left]+ch[right]
    palette=(frozenset([0]),frozenset([1]),frozenset([0,1]))
    outcomes = Counter()
    distinct_suffixes = set()
    for tip_rows in product(palette,repeat=4):
        if not(tip_rows[0]&tip_rows[1] and tip_rows[2]&tip_rows[3]):
            continue
        rows = {0:{0,1},left:{0,1},right:{0,1},peer_a:{0},peer_b:{1},**dict(zip(tips,tip_rows))}
        start = [sum(1<<v for v,S in rows.items() if j in S) for j in range(2)]
        q = [2,1,1]
        run = observe(tree,q,start)
        transfers = verify_bundles(run,tree)
        distinct_suffixes.add(suffix(run))
        sent, = [ids for n,(x,c,ids) in transfers.items()
                 if x==1 and c==left and n>run['boundary']]
        assert len(sent)==1+sum(1 in row for row in tip_rows[:2])
        _,final=packets(run['path'],par)
        assert len(final[1,0])==2+len(sent)
        outcomes[len(sent)] += 1
    path,roots,clear = next(iter(distinct_suffixes))
    assert len(distinct_suffixes)==1 and sum(outcomes.values())==49
    return {'all_admitted_interiors':sum(outcomes.values()),'identical_suffix_edits':len(path)-1,
            'distinct_suffixes':len(distinct_suffixes),'left_packet_size_histogram':dict(outcomes),
            'clearances':clear}


if __name__=='__main__':
    print(json.dumps({'archive':inventory(),'fixed_boundary':nine_site()},sort_keys=True,indent=2))
