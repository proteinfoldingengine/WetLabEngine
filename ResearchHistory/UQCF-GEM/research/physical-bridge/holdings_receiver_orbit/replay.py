"""Exact parent-map enumeration and paired stock executions on physical site/label identities."""
import hashlib
from itertools import permutations,product
import json
from pathlib import Path
import sys

here=Path(__file__).resolve().parent
demos=here.parents[2]/"demos"
if not demos.is_dir():demos=here.parent/"demos"
sys.path.insert(0,str(demos/"v16.52-recursive-ternary-composition"))
import producer
import verifier

rows=[set(range(6)),{3},{0,1,2},{0},{1},{4,5},{4},{4},{5}]
site_swap={3:4,4:3}
label_swap={0:1,1:0}
def digest(b):
    return hashlib.sha256(b).hexdigest()

def maps():
    choices=[[j for j,r in enumerate(rows) if j!=i and s<=r] for i,s in enumerate(rows) if i]
    out=[]
    for parents in product(*choices):
        p=(-1,)+parents
        for v in range(1,9):
            chain=set()
            while v and v not in chain:
                chain.add(v);v=p[v]
            if v:break
        else:
            if all(p.count(v)!=1 for v in range(9)):out.append(p)
    bounded=[p for p in out if all(p.count(v)<=3 for v in range(9))]
    return bounded,out

def encode_key(outer,binary,ternary,palette):
    return ''.join(map(str,outer+binary+ternary+palette))

def run(outer,binary,ternary,palette,topology):
    tips={v:tuple(i for i in range(1,9) if topology[i]==v) for v in outer}
    assert set(binary)==set(tips[2]) and set(ternary)==set(tips[5])
    tips.update({2:binary,5:ternary})
    sites=(0,)+tuple(s for c in outer for s in (c,)+tips[c])
    tree=tuple(tuple(() for _ in tips[c]) for c in outer)
    q=[3]+[2 for c in outer if tips[c]]
    start=[sum(1<<i for i,s in enumerate(sites) if z in rows[s]) for z in palette]
    path=producer.normalize(start,tree,6,q)
    word=bytearray()
    for a,b in zip(path,path[1:]):
        changed=[(j,x^y) for j,(x,y) in enumerate(zip(a,b)) if x!=y]
        [(j,bit)]=changed
        assert bit.bit_count()==1
        v=sites[bit.bit_length()-1]
        word.append(2*(9*palette[j]+v)+int(bool(b[j]&bit)))
    j=palette.index(2)
    receivers=[v for v in binary if path[-1][j]&(1<<sites.index(v))]
    assert len(receivers)<=1
    leaf=receivers[0] if receivers else 0
    continuous=False
    if leaf:
        mask=1<<sites.index(leaf)
        flags=[bool(f[j]&mask) for f in path]
        assert not flags[0]
        continuous=all(flags[flags.index(True):])
    cohort=bool(word and word[0]==2*(9*2+2) and outer.index(2)<outer.index(5))
    return bytes(word),[int(cohort),leaf,int(continuous)],(tree,q,start,path)

def main():
    bounded,unbounded=maps()
    [topology]=bounded
    records={};focal={}
    for outer in permutations((1,2,5)):
        for ternary in permutations((6,7,8)):
            for labels in permutations(range(6)):
                # Generate each pair of physical presentations once.
                left=(3,4);right=(4,3)
                other=tuple(label_swap.get(z,z) for z in labels)
                word,a,raw=run(outer,left,ternary,labels,topology)
                mate,b,raw_b=run(outer,right,ternary,other,topology)
                def flip(v):
                    sign=v%2; z,s=divmod(v//2,9)
                    return 2*(9*label_swap.get(z,z)+site_swap.get(s,s))+sign
                assert bytes(map(flip,word))==mate
                assert b==[a[0],site_swap.get(a[1],a[1]),a[2]]
                for tips,pal,seq,res,args in [(left,labels,word,a,raw),(right,other,mate,b,raw_b)]:
                    key=encode_key(outer,tips,ternary,pal)
                    assert key not in records
                    records[key]=res
                    if outer==(1,2,5) and ternary==(6,7,8) and labels==tuple(range(6)):
                        t,q,s,path=args
                        _,_,end=verifier.model(t,q,6)
                        peak=verifier.path_check(t,6,q,path,s,end)
                        focal[key]=dict(edits=list(seq),outcome=res,peak=peak)
    assert len(records)==51840
    # One digit per outcome retains every presentation in the declared lexicographic key order.
    packed=''.join(str(100*a+10*b+c).zfill(3) for a,b,c in (records[k] for k in sorted(records)))
    # Retain the primary cohort outcomes losslessly and bind the full other results as a digest.
    primary=''.join(str(records[k][1]) if records[k][0] else '-' for k in sorted(records))
    print(json.dumps(dict(bounded=bounded,unbounded=unbounded,paired=len(records)//2,
                          all_outcomes_sha256=digest(packed.encode()),
                          endpoints_sha256=digest("".join(str(records[k][1]) for k in sorted(records)).encode()),
                          cohort=primary,
                          cohort_retention=sum(a*c for a,b,c in records.values()),focal=focal),
                     separators=(",",":"),sort_keys=True))

if __name__=="__main__":main()
