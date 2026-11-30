"""Screen stock v16.43 histories for a one-source relay at a matched live stage."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
import gzip
import hashlib
import json
import sys

from receiver_record_consumption import CHECK, TAIL, local, producer
from exact_cover_consumer import verifier


@lru_cache(None)
def artifact():
    path = Path(producer.__file__).parent/'evidence/science/scientific/CERTIFICATE.json.gz'
    data = path.read_bytes()
    assert hashlib.sha256(data).hexdigest()=='f2de35e7f7fea13621c332cae71dbdc69da63cf8dd806827601fa90b07145a25'
    return json.loads(gzip.decompress(data))['entries']


def decode(state,m):
    return tuple(sum(1<<x for x,col in enumerate(state) if col & 1<<i)
                 for i in range(1,m+1))


def minima(rows,k):
    return next(options for size in range(1,k+1)
                if (options:=[h for h in range(1,1<<k) if h.bit_count()==size and all(h&r for r in rows)]))


def screen(m,k):
    entry, = [e for e in artifact() if (e['m'],e['k'])==(m,k)]
    graph = entry['graph']
    states = graph['states']
    by_state = {tuple(s):i for i,s in enumerate(states)}
    groups = defaultdict(list)
    totals = Counter()
    witness = {}
    for record in entry['normalizations']:
        idx,q,ids = record['state'],record['q'],record['path']
        state = states[idx]
        rows = decode(state,m)
        if q>=m or not any(r.bit_count()==2 for r in rows) or not any(r.bit_count()==1 for r in rows):
            continue
        points = {}
        def observe(frame,event,arg):
            if frame.f_code != producer.normalize.__code__:
                return None
            if event=='line' and frame.f_lineno in (CHECK,TAIL):
                var=frame.f_locals
                points.setdefault(var['i'] if frame.f_lineno==CHECK else q,len(var['path'])-1)
            return observe
        old=sys.gettrace()
        try:
            sys.settrace(observe)
            raw=producer.normalize(state,m,k,q)
        finally:
            sys.settrace(old)
        assert raw==[states[i] for i in ids] and set(points)==set(range(q+1))
        assert verifier.path_valid(ids,idx,by_state[verifier.canonical(m,k,q)],graph,q,0)
        path=[decode(s,m) for s in raw]
        hs=minima(rows,k)
        assert hs[0].bit_count()==q
        totals['archive_routes_checked']+=1
        for d,r in enumerate(rows):
            if r.bit_count()!=2:
                continue
            for stage,n in points.items():
                hist=local(path[:n+1],d)
                if len(hist)!=2 or hist[1].bit_count()!=1 or hist[1]&r!=hist[1]:
                    continue
                retained=hist[1]
                forced=all(h&r==retained for h in hs)
                outside=path[n][:d]+path[n][d+1:]
                quiet={e:local(path[n:],e) for e in range(m) if rows[e].bit_count()==1
                       and len(local(path[:n+1],e))==1}
                if not quiet:
                    continue
                for s in range(m):
                    if s==d or not any(e!=s for e in quiet):
                        continue
                    key=(s,d,rows[:s]+rows[s+1:],q,stage,outside)
                    for j,other,other_forced,other_quiet in groups[key]:
                        if retained==other:
                            continue
                        for e in sorted((quiet.keys() & other_quiet.keys()) - {s}):
                            name='forced' if forced and other_forced else 'order_selected'
                            totals[name+'_matched']+=1
                            if quiet[e]!=other_quiet[e]:
                                totals[name+'_positive']+=1
                                flips=(decode(states[j],m)[s]^rows[s]).bit_count()
                                totals['positive_source_bits_'+str(flips)]+=1
                                if flips==1:
                                    witness.setdefault('one_bit',dict(records=[j,idx],source=s,first_receiver=d,
                                                                       second_receiver=e,stage=stage))
                                witness.setdefault(name,dict(records=[j,idx],source=s,first_receiver=d,
                                                             second_receiver=e,stage=stage))
                    groups[key].append((idx,retained,forced,quiet))
    return dict(counts=totals,first_examples=witness)


if __name__=='__main__':
    print(json.dumps({str((m,k)):screen(m,k) for m,k in ((4,4),(5,3))},indent=2,sort_keys=True))
