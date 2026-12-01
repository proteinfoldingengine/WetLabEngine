"""Execute unchanged complete calls; omit one edit in a separate cloned control."""
from hashlib import sha256
import json
from pathlib import Path
import sys
from fixtures import NEW, RANK18, RANK27, ROWS18, ROWS27, new_sample, old_sample, family, run_chunks

HERE=Path(__file__).resolve().parent
DEMOS=HERE.parents[2]/'demos'
if not DEMOS.is_dir(): DEMOS=HERE.parent/'demos'
sys.path.insert(0,str(DEMOS/'v16.53-four-child-boundary'))
import producer as p
import verifier as v


def setup(kids,ranks,rows,pal):
    sites=[];q=[]
    def visit(w):
        sites.append(w)
        if w in ranks: q.append(ranks[w])
        return tuple(visit(c) for c in kids.get(w,()))
    tree=visit(0)
    start=[sum(1<<i for i,w in enumerate(sites) if z in rows[w]) for z in pal]
    return tree,sites,q,start


def run(worker,tree,sites,q,start,pal):
    end=v.model(tree,q,len(pal))[2]
    path=worker(start,tree,len(pal),q)
    peak=v.path_check(tree,len(pal),q,path,start,end)
    edits=[]
    for before,after in zip(path,path[1:]):
        [(j,mask)]=[(j,x^y) for j,(x,y) in enumerate(zip(before,after)) if x!=y]
        assert mask.bit_count()==1
        edits.append(2*(len(sites)*pal[j]+sites[mask.bit_length()-1])+bool(after[j]&mask))
    return bytes(edits),peak


def omission(watched,local_role):
    stock=Path(p.__file__).read_text()
    begin='        for step in root_path[1:]:'
    deletion='                current[x]&=~(1<<child)'
    assert stock.count(begin)==stock.count(deletion)==1
    stock=stock.replace(begin,"""        first_visit = tree == WATCH and not VISITS
        if tree == WATCH: VISITS.append(True)
"""+begin)
    stock=stock.replace(deletion,"""                if first_visit and step is root_path[-1] and i==3 and x==ROLE:
                    SKIPS.append((i,x))
                    continue
"""+deletion)
    ns=dict(WATCH=watched,ROLE=local_role,VISITS=[],SKIPS=[])
    exec(compile(stock,'<hold-single-source-bit>','exec'),ns)
    return ns


def complete_chunk(horder):
    digest=sha256()
    count=0
    for kids,pal in family(horder):
        args=setup(kids,RANK18,ROWS18,pal)
        code,peak=run(p.normalize,*args,pal)
        digest.update(len(code).to_bytes(2,'big')+code+bytes([peak]))
        count+=1
    return count,digest.hexdigest()


def changed_branch():
    forward=(1,3,2,0)
    rows=ROWS27[:19]+[tuple(forward.index(z) for z in row) for row in ROWS27[19:]]
    pal=tuple(range(4))
    tree,sites,q,start=setup(NEW,RANK27,rows,pal)
    factual=run(p.normalize,tree,sites,q,start,pal)
    ns=omission(tree[2],2)
    held=run(ns['normalize'],tree,sites,q,start,pal)
    assert ns['SKIPS']==[(3,2)]
    return dict(stock=factual[0].hex(),held=held[0].hex(),peaks=[factual[1],held[1]])


def main():
    old_hash=sha256();count=0
    for kids,pal in old_sample():
        setup_args=setup(kids,RANK18,ROWS18,pal)
        code,peak=run(p.normalize,*setup_args,pal)
        old_hash.update(len(code).to_bytes(2,'big')+code+bytes([peak]))
        count+=1
    new_hash=sha256();examples={}; new_count=0; omissions=0
    for kids,pal in new_sample():
        tree,sites,q,start=setup(kids,RANK27,ROWS27,pal)
        local=[z for z in pal if z in (0,1,2)]
        arms={}
        arms['stock']=run(p.normalize,tree,sites,q,start,pal)
        if local[-1]==2:
            ns=omission(tree[2],local.index(2))
            arms['held']=run(ns['normalize'],tree,sites,q,start,pal)
            assert ns['SKIPS']==[(3,local.index(2))] and len(ns['VISITS'])==2
            omissions+=1
        vacant=start.copy()
        vacant[pal.index(2)] &= ~(1<<sites.index(16))
        arms['vacant']=run(p.normalize,tree,sites,q,vacant,pal)
        for name,(code,peak) in arms.items():
            new_hash.update(name.encode()+len(code).to_bytes(2,'big')+code+bytes([peak]))
        if pal==(0,1,2,3) and kids[0]==NEW[0]:
            examples[str(kids[16][0])]={k:v[0].hex() for k,v in arms.items()}
        new_count+=1
    chunks=run_chunks(complete_chunk)
    return dict(changed_branch=changed_branch(),exhaustive_runs=sum(n for n,h in chunks),chunk_digests=[h for n,h in chunks],old_runs=count,old_digest=old_hash.hexdigest(),presentations=new_count,
                omissions=omissions,new_digest=new_hash.hexdigest(),focal=examples)


if __name__=='__main__':
    print(json.dumps(main(),sort_keys=True,separators=(',',':')))
