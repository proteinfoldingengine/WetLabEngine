"""Search complete physical nine-table reverse paths at every terminal ternary star."""
import gzip
import json
from collections import Counter, defaultdict

from provenance import certificate, original, verifier

cases = json.loads(gzip.decompress(certificate.read_bytes()))["cases"]


def edits(path):
    for before, after in zip(path,path[1:]):
        hits = [(i,x^y,y>x) for i,(x,y) in enumerate(zip(before,after)) if x != y]
        assert len(hits)==1
        i,z,plus = hits[0]
        assert z.bit_count()==1
        yield i,z.bit_length()-1,plus


def check_original(visit):
    ident,index,r = visit
    case = cases[ident]
    evs,_ = original(case,verifier.SHAPES[case["spec"]["tree"]])
    block = evs[index:index+8]
    assert all(e["primitive"]=="replace_role" and e["operand_root"]==r and
               e["invocation"]==block[0]["invocation"] for e in block)
    assert len(block[0]["used"])==4
    return dict(case=ident,start=index,tree=case["spec"]["tree"],target=case["spec"]["q"],
                source=block[0]["source"],destination=block[0]["destination"],
                native_operand_sites=block[0]["used"],caller=block[0]["caller"],
                tables=case["path"][index:index+9])


buckets=defaultdict(lambda:[[],[]])
shapes=Counter()
for ident,case in enumerate(cases):
    s=case["spec"]
    ch=verifier.topology(verifier.SHAPES[s["tree"]])[0]
    stars={v:set(children) for v,children in ch.items() if len(children)==3 and all(not ch[c] for c in children)}
    path=case["path"]
    moves=list(edits(path))
    for i,(y,r,plus) in enumerate(moves):
        if not plus or r not in stars or i+8>len(moves):
            continue
        first,last=moves[i:i+4],moves[i+4:i+8]
        sites=[v for _,v,_ in first]
        if set(sites[1:])!=stars[r] or any(j!=y or not add for j,_,add in first):
            continue
        x=last[0][0]
        if x==y or last!=[(x,v,False) for v in reversed(sites)]:
            continue
        mask=sum(1<<v for v in sites)
        assert not path[i][y]&mask and path[i][x]&mask==mask
        window=tuple(tuple(raw) for raw in path[i:i+9])
        reverse=window[::-1]
        smaller=min(window,reverse)
        buckets[(s["tree"],smaller)][window!=smaller].append((ident,i,r))
        shapes[s["tree"]]+=1

counts=Counter()
witness={}
pairs=[]
for (tree,window),(left,right) in buckets.items():
    if not left or not right:
        continue
    flags=set()
    for a in left:
        for b in right:
            pairs.append([a,b])
            names=["same tree"]
            if cases[a[0]]["spec"]["q"]==cases[b[0]]["spec"]["q"]:
                names.append("same tree and all target ranks")
            if a[0]==b[0]:
                names.append("same invocation")
            for label in names:
                counts[label+" visit pairs"]+=1
                witness.setdefault(label,(a,b))
                flags.add(label)
    for label in flags:
        counts[label+" undirected windows"]+=1

a=check_original((44,0,1))
b=check_original((74,0,1))
assert [row[::-1] for row in b["tables"]]==a["tables"][::-1]
witnesses={label:[check_original(v) for v in pair] for label,pair in witness.items()}
print(json.dumps(dict(case_count=len(cases),transfer_visits=sum(shapes.values()),shapes=shapes,
                      undirected_windows=len(buckets),literal_reverse_counts=counts,
                      literal_witnesses=witnesses,literal_pairs=pairs,global_swap_0_2_focal=[a,b]),
                 indent=2,sort_keys=True))
