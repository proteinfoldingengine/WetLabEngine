"""Canonical leaf checks, the complete positive #214 set, and a first-slot relocation witness."""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import permutations, product
import json
from pathlib import Path
import sys

here=Path(__file__).resolve().parent
demos=here.parents[2]/"demos"
if not demos.is_dir():demos=here.parent/"demos"
sys.path.insert(0,str(demos/"v16.52-recursive-ternary-composition"))
import producer as p
import verifier as v

@lru_cache(None)
def shapes(n):
    if n==1:return [()]
    seen=set()
    for d in (2,3):
        for sizes in product(range(1,n),repeat=d):
            if sum(sizes)!=n:continue
            for cs in product(*(shapes(size) for size in sizes)):
                seen.add(tuple(sorted(cs)))
    return sorted(seen)

def small():
    counts=Counter();h=sha256()
    for n in range(1,5):
        for shape in shapes(n):
            original=p.layout(shape)
            internals=[i for i,ch in enumerate(original) if ch]
            leaves=[i for i,ch in enumerate(original) if not ch]
            counts["shapes"]+=1
            for ranks in product(*(range(1,len(original[i])+1) for i in internals)):
                rank=dict(zip(internals,ranks));counts["ranked_shapes"]+=1
                for perm in product(*(permutations(original[i]) for i in internals)):
                    kids=dict(zip(internals,perm));sites=[];q=[]
                    def visit(i):
                        sites.append(i)
                        if i in rank:q.append(rank[i])
                        return tuple(visit(j) for j in kids.get(i,()))
                    tree=visit(0);k=p.data(tree,q)[2][0]
                    state=p.canonical(tree,k,q)
                    values=[]
                    for site in leaves:
                        [z]=[j for j,m in enumerate(state) if m&(1<<sites.index(site))]
                        values.append(z)
                    assert set(values)==set(range(k))
                    first=0
                    while first in kids:first=kids[first][0]
                    assert values[leaves.index(first)]==0
                    if k==1:assert values==[0]*n
                    counts["presentations"]+=1;counts["role_leaf_pairs"]+=k*n
                    h.update(bytes([k,*values]))
    return dict(counts=counts,digest=h.hexdigest())

def prepared(src,wide,star,labels,extended=False):
    children={0:(1,2,5),2:src,4:wide,5:star};rank={0:3,2:1,4:2,5:2}
    rows=[set(range(6)),{3},{0,1,2},{0},{0,1},{4,5},{4},{4},{5},{0},{1}]
    if extended:
        rows[0].add(6);rows[1].add(6);rows.extend([{3},{6}]);children[1]=(11,12);rank[1]=2
    sites=[];q=[]
    def visit(w):
        sites.append(w)
        if w in rank:q.append(rank[w])
        return tuple(visit(t) for t in children.get(w,()))
    tree=visit(0);k=len(labels)
    start=[sum(1<<i for i,w in enumerate(sites) if z in rows[w]) for z in labels]
    path=p.normalize(start,tree,k,q)
    _,_,end=v.model(tree,q,k)
    peak=v.path_check(tree,k,q,path,start,end)
    bit=1<<sites.index(2);j=labels.index(2)
    cut=next(i for i in range(1,len(path)) if (path[i][j]^start[j])&bit)
    read=next(i for i in range(cut+1,len(path)) if path[i][j]&bit)
    assert path[cut-1][j]^path[cut][j]==bit and path[read-1][j]^path[read][j]==bit
    assert all(f[j]==1 for f in path[cut:read])
    restored=[f[:] for f in path[cut+1:read]]
    for f in restored:f[j]|=bit
    splice=path[:cut]+restored+path[read+1:]
    assert v.path_check(tree,k,q,splice,start,end)==peak
    assert all(f[j]&bit for f in splice)
    code=[]
    for a,b in zip(path,path[1:]):
        [(z,vbit)]=[(idx,x^y) for idx,(x,y) in enumerate(zip(a,b)) if x!=y]
        assert vbit.bit_count()==1
        w=sites[vbit.bit_length()-1];code.append(2*(len(rows)*labels[z]+w)+int(bool(b[z]&vbit)))
    def word(frames,w):
        result=[];b=1<<sites.index(w)
        for f in frames:
            s=tuple(z for z,m in enumerate(f) if m&b)
            if not result or result[-1]!=s:result.append(s)
        return result
    assert all(word(path,w)==word(splice,w) for w in sites if w!=2)
    leafset=[w for w in (3,9,10) if end[j]&(1<<sites.index(w))]
    return [bytes(code).hex(),cut,read,list(peak),leafset]

def main():
    positives=[]
    # #214's necessary and sufficient positive conditions, preserving physical orders.
    for src,wide,star,head,tail in product(permutations((3,4)),permutations((9,10)),permutations((6,7,8)),
                                          permutations((0,1)),permutations((3,4,5))):
        pal=head+(2,)+tail
        positives.append(prepared(src,wide,star,pal))
    controls=[]
    for target in (3,9,10):
        src=(3,4) if target==3 else (4,3)
        wide=(10,9) if target==10 else (9,10)
        for pal in ((0,1,2,3,4,5,6),(0,1,3,2,4,5,6)):
            rec=prepared(src,wide,(6,7,8),pal,True)
            assert (target in rec[-1])==(pal.index(2)==2)
            controls.append(rec)
    # Post-execution contrast: hold all live operands fixed except the donor.
    # Use the literal helper on the common physical frame before edit 34.
    physical=[[1,2,5],[11,12],[3,4],[],[9,10],[6,7,8],[],[],[],[],[],[],[]]
    published=[127,72,7,1,3,48,16,16,32,1,2,8,64]
    state=[sum(1<<v for v,mask in enumerate(published) if mask&(1<<z)) for z in range(7)]
    codes=[bytes.fromhex(c[0]) for c in controls[:2]]
    assert codes[0][:34]==codes[1][:34] and codes[0][34]!=codes[1][34]
    for e in codes[0][:33]:
        z,w=divmod(e//2,13);state[z]^=1<<w
    helper=[]
    for donor,seq in zip((3,6),codes):
        current=state[:];out=[]
        p.replace_role(current,physical,2,donor,2,out)
        expected=state[:]
        for d,frame in zip(seq[33:],out):
            z,w=divmod(d//2,13);expected[z]^=1<<w
            assert frame==expected
        helper.append(dict(donor=donor,writes=len(out),targets=[i for i in (3,9,10) if out[-1][2]&(1<<i)]))
    return dict(small=small(),positive=positives,relocation=controls,fixed_helper=helper)

if __name__=="__main__":print(json.dumps(main(),sort_keys=True,separators=(",",":")))
