"""One admissible extra source holding around each archived minimum-width compact reversal."""
import gzip
import json
from collections import Counter
from functools import lru_cache
from census import SRC,bits,cell,move,packed,producer,verifier,word
from remote import retained

def ranks(rows,children):
    result=[]
    for cs in children:
        if not cs:
            continue
        a,b,*third=(rows[c] for c in cs)
        if not third:
            result.append(1 if a&b else 2)
        else:
            d=third[0]
            result.append(1 if a&b&d else 2 if a&b or a&d or b&d else 3)
    return tuple(result)

@lru_cache(80000)
def validated(shape,k,raw):
    tree=verifier.SHAPES[shape]
    children,parents,_=verifier.cached_topology(tree)
    n=len(children)
    if any(x<0 or x >= 1<<n for x in raw) or len(raw)!=k:
        return None
    rows=[0]*n
    for j,mask in enumerate(raw):
        for b in bits(mask):
            rows[b.bit_length()-1]|=1<<j
    if rows[0]!=(1<<k)-1 or not all(rows) or any(rows[v]&~rows[p] for v,p in parents.items()):
        return None
    return ranks(rows,children.values())

def analyze():
    from hashlib import sha256
    cert=SRC/"evidence/science/scientific/CERTIFICATE.json.gz"
    assert sha256(cert.read_bytes()).hexdigest()=="374769815047dbfeebf14cc73b628ca4510dc385075cfb67e440b5a20533f0b9"
    cases=json.loads(gzip.decompress(cert.read_bytes()))["cases"]
    counts,shapes,failures=Counter(),Counter(),Counter()
    witnesses={}
    for ident,case in enumerate(cases):
        s=case["spec"]
        k,q,shape=s["k"],tuple(s["q"]),s["tree"]
        if s["mode"]!="compact" or s["permutation"]!="reversal" or k!=case["width"]:
            continue
        counts["seeds"]+=1
        tree=verifier.SHAPES[shape]
        n=len(verifier.cached_topology(tree)[0])
        raw=case["start"]
        assert validated(shape,k,tuple(raw))==q
        base=producer.normalize(raw,tree,k,q)
        assert base==case["path"]
        t=tuple(packed(v,n) for v in base)
        y=tuple(move(a,b) for a,b in zip(t,t[1:]))
        for j in range(k):
            for v in range(1,n):
                if raw[j]>>v&1:
                    continue
                plus=raw[:]
                plus[j]|=1<<v
                if validated(shape,k,tuple(plus))!=q:
                    continue
                counts["admissible_gains"]+=1
                shapes[shape]+=1
                bit=1<<(j*n+v)
                try:
                    path=producer.normalize(plus,tree,k,q)
                except producer.ConstructionFailure as exc:
                    failures["construction "+str(exc.original)]+=1
                    continue
                states=tuple(packed(z,n) for z in path)
                if path[0]!=plus or path[-1]!=base[-1] or any((a^b).bit_count()!=1 for a,b in zip(states,states[1:])):
                    failures["endpoints or primitive path"]+=1
                    continue
                profiles=[validated(shape,k,tuple(z)) for z in path]
                if any(p is None or sum(abs(a-b) for a,b in zip(p,q))>1 for p in profiles):
                    failures["nested supports or rank excursion"]+=1
                    continue
                counts["verified"]+=1
                x=tuple(move(a,b) for a,b in zip(states,states[1:]))
                f=next((i for i,z in enumerate(states) if not z&bit),None)
                if f is not None:
                    counts["source_cut"]+=1
                xx,yy=retained(x,bit),retained(y,bit)
                cut_at=next((i for i in range(min(len(xx),len(yy))) if xx[i][1]!=yy[i][1]),min(len(xx),len(yy)))
                if len(xx)==len(yy)==cut_at:
                    counts["identical_other_membership_word"]+=1
                    continue
                i,e=xx[cut_at] if cut_at<len(xx) else (len(x),None)
                h,g=yy[cut_at] if cut_at<len(yy) else (len(y),None)
                tag="never_cut" if f is None else "before_cut" if i<f else "after_cut"
                counts["first_distinction_"+tag]+=1
                if tag=="after_cut" and not states[i]&bit and not any(z&bit for z in t[:h+1]):
                    assert states[i]==t[h]
                    counts["strict_absence_and_equal_state"]+=1
                    tag="strict"
                    if e and g and v not in (cell(e,n)[1],cell(g,n)[1]):
                        tag="strict_remote"
                        counts[tag]+=1
                if tag not in witnesses:
                    witnesses[tag]=dict(case=ident,addition=(j,v),shape=shape,rank=q,first_cut=f,
                        original_positions=(i,h),next_edits=[word(z,n) if z else "END" for z in (e,g)],
                        physical_states=(path[i],base[h]))
    return dict(counts=counts,admissible_by_shape=shapes,failures=failures,examples=witnesses)

if __name__=="__main__":
    print(json.dumps(analyze(),indent=2,sort_keys=True))
