"""Independent reconstruction in physical site rows, with no imports from stock or replay."""
from collections import Counter
from hashlib import sha256
from itertools import combinations,permutations,product
import json
from pathlib import Path

def small():
    L=();B=(L,L);T=(L,L,L);chain=(L,B)
    shapes=[[L],[B],[T,chain],[(L,L,B),(L,T),(B,B),(L,chain)]]
    counts=Counter();digest=sha256()
    for n,group in enumerate(shapes,1):
        for tree in sorted(group):
            kids=[]
            def walk(t):
                i=len(kids);kids.append([])
                for branch in t:kids[i].append(walk(branch))
                return i
            walk(tree)
            inner=[i for i,cs in enumerate(kids) if cs];leaves=[i for i,cs in enumerate(kids) if not cs]
            counts["shapes"]+=1
            for ranks in product(*(range(1,len(kids[i])+1) for i in inner)):
                rank=dict(zip(inner,ranks));width={}
                for v in reversed(range(len(kids))):
                    sizes=[width[c] for c in kids[v]]
                    if not sizes:width[v]=1
                    elif rank[v]==1:width[v]=max(sizes)
                    elif rank[v]==len(sizes):width[v]=sum(sizes)
                    else:width[v]=max(max(sizes),(sum(sizes)+1)//2)
                counts["ranked_shapes"]+=1
                for orders in product(*(permutations(kids[i]) for i in inner)):
                    assignments={0:tuple(range(width[0]))}
                    for v,order in zip(inner,orders):
                        lab=assignments[v];start=0
                        for c in order:
                            cells={(start+j)%len(lab) for j in range(width[c])}
                            assignments[c]=tuple(a for j,a in enumerate(lab) if j in cells)
                            if rank[v]>1:start+=width[c]
                    values=[assignments[v][0] for v in leaves]
                    assert all(len(assignments[v])==1 for v in leaves) and set(values)==set(assignments[0])
                    digest.update(bytes([width[0],*values]))
                    counts["presentations"]+=1;counts["role_leaf_pairs"]+=n*width[0]
    return dict(counts=counts,digest=digest.hexdigest())

def check_record(record,src,wide,star,pal,extended=False):
    raw,cut,readd,wanted_peak,leafset=record
    rows=[63,8,7,1,3,48,16,16,32,1,2]
    children={0:(1,2,5),2:src,4:wide,5:star};target={0:3,2:1,4:2,5:2}
    if extended:
        rows[0]|=64;rows[1]|=64;rows.extend([8,64]);children[1]=(11,12);target[1]=2
    n=len(rows);moves=[]
    for e in bytes.fromhex(raw):
        z,v=divmod(e//2,n);moves.append((v,z,e%2))
    assert moves[cut-1]==(2,2,0) and moves[readd-1]==(2,2,1)
    assert all(v!=2 or z!=2 for v,z,_ in moves[:cut-1]+moves[cut:readd-1])
    block=2 if extended else 1
    a,b=pal[block:block+2];t0,t1=pal[block+2:block+4]
    expected={0:sum(1<<z for z in pal),1:sum(1<<z for z in pal[:block]),2:(1<<a)|(1<<b),
              3:1<<a,4:(1<<a)|(1<<b),wide[0]:1<<a,wide[1]:1<<b,
              5:(1<<t0)|(1<<t1),star[0]:1<<t0,star[1]:1<<t1,star[2]:1<<t0}
    if extended:expected.update({11:1<<pal[0],12:1<<pal[1]})
    def path(edits):
        f=rows[:];states=[tuple(f)];max_defect=0
        for w,z,add in edits:
            bit=1<<z
            assert (not f[w]&bit)==bool(add)
            f[w]^=bit
            assert f[0]==rows[0] and all(f)
            defect=0
            for parent,kids in children.items():
                family=[f[t] for t in kids]
                assert all(s&f[parent]==s for s in family)
                common=family[0]
                for s in family[1:]:common&=s
                rank=1 if common else (2 if len(family)==2 or any(x&y for x,y in combinations(family,2)) else 3)
                defect+=abs(rank-target[parent])
            assert defect<=1
            max_defect=max(max_defect,defect);states.append(tuple(f))
        assert f==[expected[w] for w in range(n)]
        assert [max_defect]*3==wanted_peak
        return states
    factual=path(moves);alternate=path(moves[:cut-1]+moves[cut:readd-1]+moves[readd:])
    assert all(f[2]&4 for f in alternate) and all(not f[2]&4 for f in factual[cut:readd])
    def word(seq,w):
        return [f[w] for i,f in enumerate(seq) if i==0 or f[w]!=seq[i-1][w]]
    assert all(word(factual,w)==word(alternate,w) for w in range(n) if w!=2)
    def joint(seq):
        out=[]
        for state in seq:
            obs=state[:2]+state[3:]
            if not out or obs!=out[-1]:out.append(obs)
        return out
    assert joint(factual)==joint(alternate)
    assert leafset==[w for w in (3,9,10) if expected[w]&4]
    return moves,factual

def validate(data):
    assert data["small"]==small() and len(data["positive"])==288 and len(data["relocation"])==6
    counts=Counter()
    for rec,(src,wide,star,head,tail) in zip(data["positive"],product(permutations((3,4)),permutations((9,10)),
                 permutations((6,7,8)),permutations((0,1)),permutations((3,4,5)))):
        check_record(rec,src,wide,star,head+(2,)+tail)
        counts[rec[-1][0]]+=1
    extra=[]
    for i,v in enumerate((3,9,10)):
        src=(3,4) if v==3 else (4,3)
        wide=(10,9) if v==10 else (9,10)
        for j,pal in enumerate(((0,1,2,3,4,5,6),(0,1,3,2,4,5,6))):
            rec=data["relocation"][2*i+j]
            extra.append(check_record(rec,src,wide,(6,7,8),pal,True))
            assert (v in rec[-1])==(j==0)
    (left,f),(right,g)=extra[:2]
    common=next(i for i,(x,y) in enumerate(zip(left,right)) if x!=y)
    assert common==34 and f[:35]==g[:35]
    footprints=[]
    for moves,donor in ((left,3),(right,6)):
        used=[s for s in (2,3,4,9,10) if f[33][s]&(1<<donor)]
        expected=[(s,2,1) for s in used]+[(s,donor,0) for s in reversed(used)]
        assert moves[33:33+len(expected)]==expected
        footprints.append(used)
    assert data["fixed_helper"]==[dict(donor=3,writes=8,targets=[3,9]),dict(donor=6,writes=6,targets=[10])]
    return dict(cancellations=len(data["positive"]),receiver_counts=dict(counts),new_runs=len(extra),
                small=data["small"],matched_physical_prefix=common,donor_footprints=footprints)

if __name__=="__main__":
    d=json.loads(Path(__file__).with_name("paths.json").read_text())
    result=validate(d)
    from copy import deepcopy
    bad=[{**d,"positive":d["positive"][:-1]},{**d,"positive":d["positive"]+[d["positive"][0]]},
         {**d,"small":{}},{**d,"relocation":list(reversed(d["relocation"]))}]
    for field,value in ((1,1),(-1,[3])):
        corrupt=deepcopy(d);corrupt["positive"][0][field]=value;bad.append(corrupt)
    for case in bad:
        try:validate(case)
        except AssertionError:continue
        raise AssertionError("corruption accepted")
    print(json.dumps({**result,"rejected_controls":len(bad)},sort_keys=True,indent=2))
