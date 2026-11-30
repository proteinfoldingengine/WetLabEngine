"""Trace live v16.43 color-loop boundaries and compare with stored primitive paths."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, permutations, product
import inspect
import json
import sys

from exact_cover_consumer import PALETTE, archive, audit, columns, covers, decode, presented, producer

SOURCE, LINE = inspect.getsourcelines(producer.normalize)
CHECK = LINE + next(j for j,s in enumerate(SOURCE) if 'c=colors();a=c[i]' in s)
TAIL = LINE + next(j for j,s in enumerate(SOURCE) if 'for i in range(q,m):' in s)


@lru_cache(None)
def trace(rows):
    q = covers(rows)[0].bit_count()
    assert q < 4
    points = {}
    def capture(frame, event, arg):
        if frame.f_code != producer.normalize.__code__:
            return None
        if event == 'line' and frame.f_lineno in (CHECK, TAIL):
            loc = frame.f_locals
            stage = loc['i'] if frame.f_lineno == CHECK else q
            points.setdefault(stage, len(loc['path'])-1)
        return capture
    prev = sys.gettrace()
    try:
        sys.settrace(capture)
        path = producer.normalize(columns(rows),4,4,q)
    finally:
        sys.settrace(prev)
    audit(path, rows, q)
    entry, lookup = archive()
    idx = lookup[columns(rows)]
    ids = entry['normalizations'][idx]['path']
    assert path == [entry['graph']['states'][i] for i in ids]
    assert set(points) == set(range(q+1))
    return idx, tuple(map(decode,path)), points


def local(path, site):
    seq = []
    for frame in path:
        if not seq or frame[site] != seq[-1]:
            seq.append(frame[site])
    return tuple(seq)


def census():
    # Fixed ordered receiver labels and positions are exhaustively relabeled.
    totals = Counter()
    for d in PALETTE:
        for x,y in combinations(PALETTE,2):
            groups = defaultdict(lambda: [[],[]])
            for exterior in product(range(1,16),repeat=3):
                rows = list(exterior)
                rows.insert(d, (1<<x) | (1<<y))
                rows = tuple(rows)
                minima = covers(rows)
                q = minima[0].bit_count()
                keep = {h & rows[d] for h in minima}
                if q==4 or keep not in ({1<<x},{1<<y}):
                    continue
                idx, path, points = trace(rows)
                kept, = keep
                other = [j for j in PALETTE if j!=d]
                for i,n in points.items():
                    if local(path[:n+1],d) != (rows[d],kept):
                        continue
                    key = (columns(rows)[x], columns(rows)[y],q,i,tuple(path[n][j] for j in other))
                    next_edit = path[n+1] if n+1<len(path) else None
                    event = None if next_edit is None else tuple((j,path[n][j]^next_edit[j])
                                               for j in PALETTE if next_edit[j]!=path[n][j])
                    tails = tuple(local(path[n:],j) for j in other)
                    groups[key][int(kept==1<<y)].append((idx,event,tails))
            for left,right in groups.values():
                for a,b in product(left,right):
                    totals['matched_pair_stages']+=1
                    totals['different_exterior_local_sequence']+=a[2]!=b[2]
                    totals['different_next_nonempty_edits_both_arms_active']+=(
                        a[1] is not None and b[1] is not None and a[1]!=b[1])
    return dict(totals)


def witness():
    left, right = (2,8,6,1),(8,4,6,1)
    focal = []
    counts = Counter()
    for sites, labels in product(permutations(PALETTE),repeat=2):
        d,e = sites.index(2),sites.index(3)
        trajectories = []
        for original in (left,right):
            rows = presented(original,sites,labels)
            idx,path,points = trace(rows)
            n=points[0]
            trajectories.append((path,n))
            if sites==labels==PALETTE:
                focal.append(dict(record=idx,stage_frame=n,stage=path[n],remote_history=local(path,e)))
        (a,n),(b,m)=trajectories
        counts['presentations']+=1
        counts['different_remote_local_history']+=local(a,e)!=local(b,e)
        survives = (len(local(a[:n+1],d))==len(local(b[:m+1],d))==2 and
                    [j for j in PALETTE if a[n][j]!=b[m][j]]==[d])
        counts['isolated_original_record_at_loop_entry']+=survives
        counts['isolated_record_and_different_remote_history']+=survives and local(a[n:],e)!=local(b[m:],e)
        quiet = local(a[:n+1],e)==local(b[:m+1],e)==(a[0][e],)
        counts['isolated_record_different_remote_history_and_initially_quiet_remote'] += (
            survives and quiet and local(a[n:],e)!=local(b[m:],e))
        assert a[-1]==b[-1]
    assert focal==[dict(record=24405,stage_frame=3,stage=(2,4,2,1),remote_history=(1,5,4,5,1)),
                   dict(record=24261,stage_frame=3,stage=(2,4,4,1),remote_history=(1,))]
    return dict(identity=focal,panel=dict(counts))


def intervention():
    """Change only the live D cell at the boundary. Audit the suffix, not the splice."""
    starts = [(2,8,6,1),(8,4,6,1)]
    checked = 0
    for original,reference in product(starts,repeat=2):
        _,expected,points = trace(reference)
        desired = expected[points[0]]
        marker = []
        def inject(frame,event,arg):
            if frame.f_code != producer.normalize.__code__:
                return None
            if event=='line' and frame.f_lineno==CHECK and not marker:
                loc = frame.f_locals
                prior = decode(loc['s'])
                assert all(prior[i]==desired[i] for i in (0,1,3))
                loc['s'][:] = columns(desired)
                marker.append(len(loc['path']))
            return inject
        prev = sys.gettrace()
        try:
            sys.settrace(inject)
            path = producer.normalize(columns(original),4,4,3)
        finally:
            sys.settrace(prev)
        first, = marker
        suffix = [columns(desired)] + path[first:]
        audit(suffix,desired,3)
        assert tuple(map(decode,suffix))==expected[points[0]:]
        checked += 1
    return checked


def original_panel():
    result = Counter()
    for left,right in [((3,9,6,4),(3,5,10,4)),((3,5,10,8),(3,5,10,4))]:
        for sites, labels in product(permutations(PALETTE),repeat=2):
            d = sites.index(0)
            traces = [trace(presented(rows,sites,labels)) for rows in (left,right)]
            (_,a,ap),(_,b,bp) = traces
            n,m = ap[0],bp[0]
            result['pairs'] += 1
            result['only_D_differs_at_entry'] += [j for j in PALETTE if a[n][j]!=b[m][j]]==[d]
    return dict(result)


if __name__=='__main__':
    print(json.dumps(dict(original=original_panel(),witness=witness(),boundary_interventions=intervention(),fixed_footprint_screen=census()),indent=2,sort_keys=True))
