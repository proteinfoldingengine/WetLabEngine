"""Compare actual first edits and the historical source-indexed star certificate."""
import gzip
import hashlib
import importlib.util
import json
import sys
from collections import Counter
from itertools import permutations, product
from pathlib import Path

from replay import DEMOS, Q, T, p, v, raw, codes

HIST = DEMOS/'v16.43-star-fiber-classification'
sys.path.insert(0,str(HIST))
def module(name,file):
    spec=importlib.util.spec_from_file_location(name,HIST/file)
    obj=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj
star=module('star43_producer','producer.py')
audit=module('star43_verifier','verifier.py')
PERMS=list(product(permutations(range(4)),permutations(range(3))))

def columns(rows):
    return tuple(1+sum(1<<(i+1) for i,row in enumerate(rows) if row&(1<<x))
                 for x in range(3))

def expected(rows):
    wide=[(i,r) for i,r in enumerate(rows) if r.bit_count()>1]
    if len(wide)!=1 or wide[0][1].bit_count()!=2:
        return None
    i,pair=wide[0]
    singles=0
    for j,r in enumerate(rows):
        if j!=i: singles|=r
    disappearing=pair&~singles
    if disappearing.bit_count()!=1: return None
    return 2*(5*(disappearing.bit_length()-1)+1+i)

def physical(e,order,pal):
    if e is None: return None
    x,site=divmod(e//2,5)
    return 2*(5*pal[x]+1+order[site-1])+e%2

def parent_control(rows):
    qpath=[]
    for order,pal in PERMS:
        sites=[0,1,*[i+2 for i in order],6,7,8,9]
        palette=pal+(3,4)
        sets=[range(5),range(3),*[[z for z in range(3) if r&(1<<z)] for r in rows],
              (3,4),(3,),(4,),(3,)]
        start=raw([sets[i] for i in sites],palette)
        tr=[]
        path=p.normalize(start,(Q,T),5,[2,2,2],trace=tr)
        peak=v.path_check((Q,T),5,[2,2,2],path,start,v.model((Q,T),[2,2,2],5)[2])
        word=codes(path,sites,palette)
        assert word[0]%2==1
        qpath.append((word[0],peak))
    return dict(calls=len(qpath),first_edits=sorted({e for e,_ in qpath}),
                peaks=sorted({p for _,p in qpath}))

def main():
    certificate=(HIST/'evidence/science/scientific/CERTIFICATE.json.gz').read_bytes()
    digest=hashlib.sha256(certificate).hexdigest()
    assert digest=='f2de35e7f7fea13621c332cae71dbdc69da63cf8dd806827601fa90b07145a25'
    data=json.loads(gzip.decompress(certificate))
    saved=next(e for e in data['entries'] if (e['m'],e['k'])==(4,3))
    replica=star.produce(((4,3),))
    assert replica['entries']==[saved]
    verdict=audit.verify(replica,((4,3),))
    assert verdict['outcome']=='STAR_CLASSIFICATION_VALIDATED'
    g=saved['graph']
    ids={tuple(st):i for i,st in enumerate(g['states'])}
    words, other, ranks = {}, {}, {}
    for rows in product(range(1,8),repeat=4):
        st=columns(rows)
        i=ids[st]
        rec=saved['normalizations'][i]
        q=g['attained_profiles'][g['profile_ids'][i]][0]
        assert rec['q']==q
        path=[g['states'][j] for j in rec['path']]
        words[rows]=codes(path,range(5),range(3))
        ranks[rows]=q
        second=p.normalize(list(st),Q,3,[q])
        assert v.path_check(Q,3,[q],second,list(st),v.model(Q,[q],3)[2])<=1
        other[rows]=codes(second,range(5),range(3))

    counts=Counter()
    forced_by_rank=Counter()
    for rows,word in words.items():
        firsts=set()
        pred=expected(rows)
        for order,pal in PERMS:
            indexed=tuple(sum(1<<j for j,x in enumerate(pal) if rows[i]&(1<<x)) for i in order)
            seq=words[indexed]
            firsts.add(physical(seq[0] if seq else None,order,pal))
            if pred is None: continue
            e=seq[0]
            assert physical(e,order,pal)==pred and e%2==0
            z,site=divmod(e//2,5)
            quiet=list(indexed)
            quiet[site-1]^=1<<z
            quiet=tuple(quiet)
            assert ranks[indexed]==ranks[quiet] and seq[1:]==words[quiet]
            assert other[indexed] and other[indexed][0]%2
            counts['identical_tails']+=1
            if not words[quiet]: counts['silent_quiet_arm']+=1
            if e+1 in seq[1:]:
                counts['source_reacquired']+=1
            if audit.canonical(4,3,ranks[indexed])[z] & (1<<site):
                counts['source_present_at_return']+=1
        # Direct rank test, followed by the constructing presentation for each deletion.
        legal=set()
        for i,r in enumerate(rows):
            for x in range(3):
                bit=1<<x
                if not r&bit or r==bit: continue
                after=list(rows)
                after[i]^=bit
                covers=[mask for mask in range(1,8) if all(mask&row for row in after)]
                if min(mask.bit_count() for mask in covers)!=ranks[rows]: continue
                e=2*(5*x+i+1)
                legal.add(e)
                h=next(mask for mask in covers if mask.bit_count()==ranks[rows])
                y=next(j for j in range(3) if h&after[i]&(1<<j))
                pal=(y,x,3-y-x)
                order=(i,*[t for t in range(4) if t!=i])
                indexed=tuple(sum(1<<j for j,z in enumerate(pal) if rows[t]&(1<<z)) for t in order)
                assert physical(words[indexed][0],order,pal)==e
        assert {e for e in firsts if e is not None and e%2==0}==legal
        counts['exact_deletions_realized']+=len(legal)
        actual=next(iter(firsts)) if len(firsts)==1 else None
        assert (actual if actual is not None and actual%2==0 else None)==pred
        counts['tables']+=1
        if pred is not None:
            counts['forced_tables']+=1
            forced_by_rank[ranks[rows]]+=1

    # A canonical post-cut table makes any later native edit visible in this contrast.
    quiet=(1,2,1,1)
    active=(1,2,1,5)
    sid,qid=(ids[columns(s)] for s in (active,quiet))
    records=saved['normalizations']
    rec=records[sid]
    assert rec['path']==[sid,qid] and records[qid]['path']==[qid]
    added=(1,2,5,5)
    aid=ids[columns(added)]
    control=[sid,aid,sid,qid]
    ok=audit.path_valid(control,sid,qid,g,2,0)
    wrong=audit.path_valid(records[qid]['path'],sid,qid,g,2,0)
    assert ok and not wrong
    focal=(1,1,4,6)
    return dict(counts=counts,forced_by_live_rank=forced_by_rank,
                presentations=len(words)*len(PERMS),certificate_sha256=digest,
                historical_outcome=verdict['outcome'],
                matched_quiet=dict(input=sid,after=qid,detour=control,
                                   archived_path=rec['path'],quiet_path=records[qid]['path'],
                                   detour_accepted=ok,quiet_path_as_active_accepted=wrong),
                focal=dict(rows=focal,live_rank=ranks[focal],
                           star_word=words[focal].hex(),four_child_word=other[focal].hex(),
                           outer_worker=parent_control(focal)))

if __name__=='__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
