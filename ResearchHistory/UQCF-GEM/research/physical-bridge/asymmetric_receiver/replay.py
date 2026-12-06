"""Physical presentation sweep, unordered parent-map enumeration, and literal source omission."""
from collections import Counter
from hashlib import sha256
from itertools import permutations,product
import json
from pathlib import Path
import sys

here=Path(__file__).resolve().parent
demos=here.parents[2]/"demos"
if not demos.is_dir():demos=here.parent/"demos"
sys.path.insert(0,str(demos/"v16.52-recursive-ternary-composition"))
import producer as p
import verifier as v

rows=[set(range(6)),{3},{0,1,2},{0},{0,1},{4,5},{4},{4},{5},{0},{1}]
ranks={0:3,2:1,4:2,5:2}


def maps():
    out=[];filtered=[]
    choices=[[j for j,r in enumerate(rows) if j!=i and s<=r] for i,s in enumerate(rows) if i]
    for tail in product(*choices):
        parent=(-1,)+tail
        children=[[i for i in range(1,11) if parent[i]==w] for w in range(11)]
        if any(len(ch) not in (0,2,3) for ch in children):continue
        seen={0};todo=[0]
        for w in todo:
            seen.update(children[w]);todo.extend(children[w])
        if len(seen)!=11:continue
        out.append(parent)
        profile={w:v.hitting([rows[i] for i in ch]) for w,ch in enumerate(children) if ch}
        if profile==ranks:filtered.append(parent)
    return sorted(out), sorted(filtered)


def prepare(outer,source,wide,star,palette):
    kids={0:outer,2:source,4:wide,5:star}
    sites=[];q=[]
    def visit(i):
        sites.append(i)
        if i in kids:q.append(ranks[i])
        return tuple(visit(j) for j in kids.get(i,()))
    tree=visit(0)
    masks=[sum(1<<i for i,w in enumerate(sites) if z in rows[w]) for z in palette]
    return tree,q,masks,sites


def run():
    out,filtered=maps();counts=Counter();checks=Counter();h=sha256();example=None
    for outer,source,wide,star,pal in product(permutations((1,2,5)),permutations((3,4)),permutations((9,10)),permutations((6,7,8)),permutations(range(6))):
        tree,q,start,sites=prepare(outer,source,wide,star,pal)
        path=p.normalize(start,tree,6,q)
        z=pal.index(2);bits={w:1<<sites.index(w) for w in (2,3,4,9,10)}
        root=bits[2]
        cut=next(i for i,f in enumerate(path[1:],1) if any((a^b)&root for a,b in zip(start,f)))
        cohort=outer.index(2)<outer.index(5) and (path[cut-1][z]^path[cut][z])&root!=0
        end=tuple(w for w in (3,4,9,10) if path[-1][z]&bits[w])
        h.update(bytes([int(cohort),sum(1<<i for i,w in enumerate((3,4,9,10)) if w in end)]))
        if not cohort:continue
        counts['cohort']+=1
        if not end:continue
        counts['positive']+=1
        counts['endpoint '+','.join(map(str,end))]+=1
        read=next(i for i in range(cut+1,len(path)) if path[i][z]&root)
        assert all(not f[z]&sum(bits.values()) for f in path[cut:read])
        assert path[read-1][z]^path[read][z]==root
        for w in end:
            i=next(i for i in range(read,len(path)) if path[i][z]&bits[w])
            if not any(f[z]&bits[w] for f in path[:read]):checks[f'first {w}']+=1
            if all(f[z]&bits[w] for f in path[i:]):checks[f'continuous {w}']+=1
        if not any(f[z]&bits[3] for f in path[cut:]):checks['narrow never after trim']+=1
        if tuple(pal)==tuple(range(6)) and outer==(1,2,5) and source==(3,4) and wide==(9,10) and star==(6,7,8):
            example=focal(tree,q,start,sites,path,z,cut,read)
    assert example
    return dict(maps=out,ranked=filtered,counts=counts,checks=checks,digest=h.hexdigest(),focal=example)


def focal(tree,q,start,sites,path,z,cut,read):
    c=sites.index(2);nodes=p.layout(tree);restored=1<<c
    _,_,end=v.model(tree,q,6)
    peak=v.path_check(tree,6,q,path,start,end)
    src=Path(p.__file__).read_text();line="  for j in labels[w[c]:]:change(j,c,False)"
    assert src.count(line)==1
    variant="""  for j in labels[w[c]:]:
   if t==FOCAL and c==SOURCE and j==ROLE:SKIPPED.append(current[:])
   else:change(j,c,False)"""
    ns=dict(FOCAL=tree,SOURCE=c,ROLE=z,SKIPPED=[])
    exec(compile(src.replace(line,variant),"<omit-outer-trim>",'exec'),ns)
    actual=ns["replace_role"];calls=[]
    def observe(table,layout,child,x,y,out):
        if layout==nodes:calls.append((len(out)-1,child,x,y))
        return actual(table,layout,child,x,y,out)
    ns["replace_role"]=observe
    try:ns["normalize"](start,tree,6,q)
    except ns["ConstructionFailure"] as exc:
        assert str(exc)=="role destination occupied"
        control=exc.path
    else:raise AssertionError("guard did not refuse")
    def restore(f):
        r=f[:];r[z]|=restored;return r
    assert ns["SKIPPED"]==[path[cut-1]]
    assert control==path[:cut]+[restore(f) for f in path[cut+1:read]]
    assert control[-1]==path[read]
    n,child,donor,role=calls[-1];assert (child,role)==(c,z) and n==read-2
    stock=path[read-1][:];writes=[]
    p.replace_role(stock,nodes,c,donor,z,writes)
    assert writes==path[read:read+len(writes)]
    splice=control+path[read+1:]
    assert v.path_check(tree,6,q,splice,start,end)==peak
    def word(seq,w):
        out=[];bit=1<<sites.index(w)
        for f in seq:
            h=[j for j,m in enumerate(f) if m&bit]
            if not out or h!=out[-1]:out.append(h)
        return out
    assert all(word(path,w)==word(splice,w) for w in sites if w!=2)
    return dict(sites=sites,cut=cut,readdition=read,donor=donor,path=path,splice=splice,
                guard_subtree=[sites[i] for i in p.vertices(nodes,c) if path[read-1][donor]&(1<<i)],peak=peak)

if __name__=="__main__":
    print(json.dumps(run(),separators=(",",":"),sort_keys=True))
