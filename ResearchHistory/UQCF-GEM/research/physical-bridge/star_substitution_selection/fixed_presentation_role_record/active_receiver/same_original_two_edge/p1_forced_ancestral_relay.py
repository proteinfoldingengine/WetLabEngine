"""Endpoint-free legal-cut enumeration on existing v16.26 and exact inherited P1."""
from fractions import Fraction
from hashlib import sha1
import importlib.util
from itertools import permutations
import json
from math import factorial
from pathlib import Path
import sys

D=Path(sys.argv[1])
def pinned(rel,expected,name):
    p=D/rel
    b=p.read_bytes()
    assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==expected
    sp=importlib.util.spec_from_file_location(name,p); m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
    return m
e=pinned("v16.26-consistency-increment-law/engine.py","c10ac57f988a439144e21898bd2b33ece0838a9b","e26")
v=pinned("v16.26-consistency-increment-law/verify.py","91cd1e507e955683e744fbdbb0745cac19d66cb3","v26")
g=pinned("v16.25-pruning-refinement-closure/engine.py","e9c576a2590c8e16812f1b3fa0436111e3648f1c","g25")

def valid_moves(p,ys):
    # Independent relational oracle. No intended endpoint enters.
    graph={(i,x) for i,row in enumerate(ys) for x in row}
    children={x:{a for a in range(1,len(p)) if p[a]==x} for x in range(len(p))}
    independent={(i,x) for i,x in graph if x and not any((i,a) in graph for a in children[x])
        and any((j,x) in graph for j in range(len(ys)) if i!=j)}
    actual={}
    for i in range(len(ys)):
        for x in range(1,len(p)):
            try:d=e.atomic(p,ys,i,x)
            except ValueError:continue
            assert v.verify_atomic(d)[0]==0
            actual[i,x]=d
    assert set(actual)==independent
    return actual

def all_maximal(p,views):
    def search(ys,word):
        choices=valid_moves(p,ys)
        if not choices:
            yield ys,word
            return
        for evt,d in choices.items():
            yield from search(tuple(map(tuple,d["after"])),word+[(evt,d)])
    return list(search(views,[]))

def grade_audit(p,views,word,source_view,sources):
    ys=views
    labels={x:tuple(Fraction(int(y==x)) for y in ys[source_view]) for x in sources}
    owners={x:x for x in sources};way={x:[x] for x in sources}
    records=[]
    for (i,u),d in word:
        assert i==source_view
        nxt=tuple(map(tuple,d["after"]))
        assert p[u] in nxt[i]
        for x,s in list(labels.items()):
            new=g.push_between(p,ys[i],nxt[i],s)
            assert sum(new)==1 and set(new)<={0,1}
            if owners[x]==u:
                owners[x]=p[u]
                way[x].append(owners[x])
            assert new==tuple(Fraction(int(z==owners[x])) for z in nxt[i])
            labels[x]=new
        ys=nxt
        records.append(dict(cut=u,owners=dict(owners)))
    for x in sources:
        initial=[int(y==x) for y in views[source_view]]
        assert g.push_between(p,views[source_view],ys[source_view],initial)==labels[x]
    return records,way

def complete(p,ys,end,words):
    # Cross-check the stock endpoint-taking factor only after finding the endpoint.
    f=e.factor(p,ys,end);assert v.verify_factor(f)
    order=[(s["index"],s["leaf"]) for s in f["steps"]]
    assert order in [[ev for ev,_ in word] for word in words]
    return order

chain={}
for d in range(1,13):
    p=(-1,*range(d+1))
    ys=(tuple(range(d+1)),tuple(range(d+2)))
    answers=all_maximal(p,ys)
    assert len(answers)==1
    end,word=answers[0]
    assert end==((0,),ys[1])
    assert [a for a,b in word]==[(0,x) for x in reversed(range(1,d+1))]
    trace,custody=grade_audit(p,ys,word,0,[d])
    assert custody[d]==list(reversed(range(d+1)))
    order=complete(p,ys,end,[word])
    chain[str(d)]=dict(first_cut=order[0],count=len(order),route=custody[d],terminal=end)

fork={}
for b in range(2,6):
    sources=tuple(range(2,b+2))
    p=(-1,0,*([1]*b),*sources)
    ys=(tuple(range(b+2)),tuple(range(2*b+2)))
    answers=all_maximal(p,ys)
    assert len(answers)==factorial(b)
    sequences=set()
    for end,word in answers:
        assert end==((0,),ys[1])
        assert word[-1][0]==(0,1)
        seq=tuple(x for (i,x),_ in word[:-1])
        sequences.add(seq)
        trace,custody=grade_audit(p,ys,word,0,sources)
        assert all(custody[x]==[x,1,0] for x in sources)
        assert set(trace[-2]["owners"].values())=={1}
        assert set(trace[-1]["owners"].values())=={0}
    assert sequences==set(permutations(sources))
    order=complete(p,ys,end,[word for _,word in answers])
    fork[str(b)]=dict(maximal=len(answers),factor_order=order,all_sources_at_R_before_forwarding=b)
    if b==2:
        # Explicit false occurrence / premature withdrawal controls.
        for view in (ys,tuple(map(tuple,valid_moves(p,ys)[0,sources[0]]["after"]))):
            try:e.atomic(p,view,0,1)
            except ValueError as error:assert str(error)=="non-leaf"
            else:raise AssertionError("receiver incorrectly pruned before both sources")
        try:e.atomic(p,ys,1,b+2)
        except ValueError as error:assert str(error)=="same union"
        else:raise AssertionError("private witness incorrectly pruned")
        # Same accepted path, different grade sent. This is an exact response, not a grade read.
        word=answers[0][1]
        received={}
        for bit in (0,1):
            vals=[Fraction(int(x==1)+bit*int(x==sources[0])) for x in ys[0]]
            for k,(_,step) in enumerate(word):
                vals=g.push_between(p,step["before"][0],step["after"][0],vals)
                if k==b-1: received[bit]=str(vals[1])
            assert vals==(1+bit,)
        assert received=={0:"1",1:"2"}
        # Duplicating the private witnesses makes both views initially eligible.
        assert len(valid_moves(p,(ys[1],ys[1])))==2*b

# Rename all nonroot coordinates and swap view indices on the two-hop chain.
p=(-1,0,1,2);ys=((0,1,2),(0,1,2,3));count=0
for perm in permutations(range(1,4)):
    t=(0,*perm); pp=[-1]*len(t)
    for i in range(1,len(t)):pp[t[i]]=t[p[i]]
    plain=tuple(tuple(t[x] for x in row) for row in ys)
    for flip in (0,1):
        y=plain[::-1] if flip else plain
        ans=all_maximal(tuple(pp),y)
        assert len(ans)==1
        end,word=ans[0]
        assert [k for k,_ in word]==[(flip,t[2]),(flip,t[1])]
        grade_audit(tuple(pp),y,word,flip,[t[2]])
        complete(tuple(pp),y,end,[word]);count+=1
print(json.dumps(dict(chain=chain,fork=fork,rename_and_view_swap=count,fixed_receiver_prior_after_first_fork_stage=received),sort_keys=True,indent=2))
