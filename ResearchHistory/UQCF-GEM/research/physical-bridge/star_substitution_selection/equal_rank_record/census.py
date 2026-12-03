"""Compare current tables and actual cut histories on two finite domains."""
import gzip
import hashlib
import json
import sys
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path

SRC = Path(sys.argv[1]).resolve()
for name, sha in {
    "producer.py":"be2e9d565127a97a5c40b8dc90b4c7e317001e738e240edfaf994f08b2adbc17",
    "verifier.py":"c470ae1fc854465d088157c2ea95e81d9a5ade25fd18122ef224e61cb314b6bc",
    "coverage.py":"af32c777264d094f044727d581fafe90d37b2888f69e68e42ad9499b18244c67",
}.items():
    assert hashlib.sha256((SRC/name).read_bytes()).hexdigest()==sha
sys.path.insert(0,str(SRC))
import producer
import verifier

def packed(raw, n):
    return sum(z<<(j*n) for j,z in enumerate(raw))

def raw_table(value,n,k):
    return [(value>>(n*j))&((1<<n)-1) for j in range(k)]

def bits(mask):
    while mask:
        bit=mask & -mask
        yield bit
        mask-=bit

def move(raw, nxt):
    delta=raw^nxt
    assert delta.bit_count()==1
    return delta if delta&nxt else -delta

def cell(bit,n):
    return divmod(abs(bit).bit_length()-1,n)

def word(bit,n):
    return (cell(bit,n)[0],cell(bit,n)[1], '+' if bit>0 else '-')

@lru_cache(None)
def profile(shape,raw):
    return tuple(verifier.profile_check(verifier.SHAPES[shape],len(raw),list(raw)))

def certified():
    gz=SRC/"evidence/science/scientific/CERTIFICATE.json.gz"
    assert hashlib.sha256(gz.read_bytes()).hexdigest()=="374769815047dbfeebf14cc73b628ca4510dc385075cfb67e440b5a20533f0b9"
    cases=json.loads(gzip.decompress(gz.read_bytes()))["cases"]
    assert len(cases)==7236
    for ident,case in enumerate(cases):
        s=case["spec"]
        assert case["failure"] is None and case["start"]==case["path"][0]
        yield ident,s["tree"],tuple(s["q"]),case["path"],None

def prepared():
    shapes=verifier.SHAPES["A"]
    sets={m:{j for j in range(3) if m>>j&1} for m in range(1,8)}
    ident=0
    for r,s,d in product(sets,repeat=3):
        if verifier.hitting([sets[r],sets[s],sets[d]])!=2:
            continue
        allowed=[m for m in sets if sets[m]<=sets[r]]
        for tips in product(allowed,repeat=3):
            rows=(7,r,*tips,s,d)
            raw=[sum(1<<v for v,m in enumerate(rows) if m>>j&1) for j in range(3)]
            q=profile("A",tuple(raw))
            assert q[0]==2
            failure=None
            try:
                path=producer.normalize(raw,shapes,3,q)
            except producer.ConstructionFailure as exc:
                failure=str(exc.original)
                path=exc.path
            yield ident,"A",q,path,failure
            ident+=1

def study(source, extended):
    stats,failures,levels=Counter(),Counter(),Counter()
    groups=defaultdict(list)
    starts={}
    ids_by_start=defaultdict(list)
    endpoints={}
    examples={}
    archive_same_leaf=[]
    def example(tag,entry):
        score=(sum(v[1] for v in entry["visits"]),*entry["visits"])
        if tag not in examples or score<examples[tag][0]:
            examples[tag]=(score,entry)

    for ident,shape,q,path,failure in source:
        stats['inputs']+=1
        if failure is not None:
            failures[failure]+=1
            continue
        k=len(path[0])
        n=len(producer.layout(verifier.SHAPES[shape]))
        key=shape,q,k
        if key not in endpoints:
            endpoints[key]=verifier.model(verifier.SHAPES[shape],q,k)[2]
        assert profile(shape,tuple(path[0]))==q and path[-1]==endpoints[key]
        states=[packed(raw,n) for raw in path]
        starts[ident]=states[0]
        ids_by_start[(key,states[0])].append(ident)
        ever=0
        for i,(raw,x) in enumerate(zip(path,states)):
            p=profile(shape,tuple(raw))
            assert sum(abs(a-b) for a,b in zip(p,q))<=1
            ever|=x
            edit=move(x,states[i+1]) if i+1<len(path) else 0
            groups[key,x].append((ident,i,edit,ever))
        stats['verified_paths']+=1
        stats['visits']+=len(states)
    stats['table_groups']=len(groups)
    for (key,table),rows in groups.items():
        shape,q,k=key
        ch=verifier.topology(verifier.SHAPES[shape])[0]
        n=len(ch)
        moves={row[2] for row in rows}
        if 0 in moves and len(moves)>1:
            stats['stop_and_edit_groups']+=1
        if len(moves-{0})<2:
            continue
        stats['distinct_edit_groups']+=1
        by_id=defaultdict(list)
        for row in rows:
            if row[2]:
                by_id[row[0]].append(row)
        def pairs():
            if not extended:
                yield from combinations((row for row in rows if row[2]),2)
                return
            for ident,visits in by_id.items():
                for bit in bits(starts[ident]):
                    for other in ids_by_start.get((key,starts[ident]^bit),()):
                        for a in visits:
                            for b in by_id.get(other,()):
                                yield a,b
        flags=set()
        for a,b in pairs():
            if a[2]==b[2]:
                continue
            sa,sb=starts[a[0]],starts[b[0]]
            for pos,neg,pstart,nstart in ((a,b,sa,sb),(b,a,sb,sa)):
                # At an absent cell, an earlier presence entails an actual subsequent cut.
                eligible=pos[3] & ~neg[3] & ~table
                if extended:
                    eligible &= pstart^nstart
                if not eligible:
                    continue
                flags.add("cut_vs_never")
                if sa==sb:
                    flags.add("same_initial_table_cut_vs_never")
                one=pstart^nstart
                if one.bit_count()!=1 or not (one & pstart & eligible):
                    continue
                flags.add("one_initial_cell")
                if extended:
                    levels['one_cell_contrasting_visit_pairs']+=1
                source_site=cell(one,n)[1]
                rp,rn=cell(pos[2],n)[1],cell(neg[2],n)[1]
                tags=["one_initial_cell"]
                if source_site not in (rp,rn):
                    tags.append("both_edits_off_source")
                    if rp==rn:
                        tags.append("same_remote_site")
                        if not ch[rp]:
                            tags.append("same_remote_leaf")
                    if not ch[rp] and not ch[rn] and pos[2]>0 and neg[2]>0:
                        tags.append("both_remote_leaf_gains")
                if "same_remote_leaf" in tags and not extended:
                    archive_same_leaf.append(dict(arms=(pos[0],neg[0]),indices=(pos[1],neg[1]),source=cell(one,n),site=rp))
                for name in tags:
                    flags.add(name)
                    example(name,dict(tree=shape,rank=q,k=k,source=cell(one,n),
                                 visits=((pos[0],pos[1]),(neg[0],neg[1])),
                                 start_plus=raw_table(pstart,n,k),start_absent=raw_table(nstart,n,k),
                                 common=raw_table(table,n,k),next_edits=(word(pos[2],n),word(neg[2],n))))
        for name in flags:
            levels[name+"_groups"]+=1
    return dict(counts=stats,strict_controls=levels,construction_failures=failures,
                witnesses={k:v[1] for k,v in examples.items()},archive_same_leaf=archive_same_leaf)

if __name__=="__main__":
    mode=sys.argv[2]
    assert mode in ("campaign","prepared")
    print(json.dumps(study(prepared() if mode=="prepared" else certified(),mode=="prepared"),
                     indent=2,sort_keys=True))
