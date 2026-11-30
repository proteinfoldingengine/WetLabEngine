"""Use the recovered unordered hierarchy as input to the original binary/ternary worker."""
from collections import Counter, defaultdict
from importlib.util import module_from_spec, spec_from_file_location
from itertools import permutations, product
import json
import sys

from hierarchy import census
from replay import HERE, decode, first_and_tail


def predecessor(name):
    directory = HERE.parents[2]/"demos"/"v16.52-recursive-ternary-composition"
    spec = spec_from_file_location("v1652_"+name,directory/(name+".py"))
    module = module_from_spec(spec)
    if name == "verifier":
        saved = sys.modules["coverage"]
        sys.modules["coverage"] = predecessor("coverage")
        try:
            spec.loader.exec_module(module)
        finally:
            sys.modules["coverage"] = saved
    else:
        spec.loader.exec_module(module)
    return module


prod = predecessor("producer")
verify = predecessor("verifier")
labels = tuple("abcdefg")
sites = ("root","M","R","X","Y","Z","inner","d","outer","e")


def recover(src):
    data = tuple(frozenset(r) for r in ("abcdefg","abcdg","abc","c","a","b","ag","d",src+"f","e"))
    answers = []
    for perm in (tuple(range(10)),(3,8,6,1,9,5,0,7,2,4)):
        rows = [data[i] for i in perm]
        count,w = census(rows,{})
        assert count["native_52"] == 1
        root,parents = w["native_52"]
        children = defaultdict(list)
        for i,p in parents.items():
            children[sites[perm[p]]].append(sites[perm[i]])
        answers.append((sites[perm[root]],{k:sorted(v) for k,v in children.items()}))
    assert answers[0]==answers[1]
    return dict(zip(sites,data)), answers[0]


def execute(prep, choices):
    data,(root,ch) = prep
    order_for = dict(zip(sorted(ch),choices))
    sequence = []
    def build(site):
        sequence.append(site)
        children = ch.get(site,[])
        return tuple(build(children[i]) for i in order_for[site]) if children else ()
    tree = build(root)
    start = [sum(1<<i for i,site in enumerate(sequence) if color in data[site]) for color in labels]
    k=len(labels)
    profile = verify.profile_check(tree,k,start)
    assert profile==[2,2,3]
    tips = [site for site in sequence if site in ("X","Y","Z")]
    stack,record = [],[]
    def observe(frame,event,value):
        if frame.f_code is not prod.normalize.__code__:
            return
        if event=="call":
            stack.append(tuple(stack[-1][j] for j in frame.f_back.f_locals["labels"]) if stack else labels)
        elif event=="return":
            colors=stack.pop()
            if frame.f_locals["q"]==[3]:
                ids=[1+tips.index(s) for s in ("X","Y","Z")]
                record.append((colors,tuple(decode(v,colors,ids) for v in value)))
    old=sys.getprofile()
    sys.setprofile(observe)
    try:
        path=prod.normalize(start,tree,k,profile)
    finally:
        sys.setprofile(old)
    end=verify.model(tree,profile,k)[2]
    verify.path_check(tree,k,profile,path,start,end)
    (goals,local),=record
    tip_ids=[sequence.index(s) for s in ("X","Y","Z")]
    physical=[]
    for state in path:
        snap=decode(state,labels,tip_ids)
        if not physical or snap!=physical[-1]:
            physical.append(snap)
    assert tuple(physical[:len(local)])==local
    return goals,local,tips,decode(path[-1],labels,[sequence.index(s) for s in sites])


def main():
    arms=[recover(s) for s in "bc"]
    assert arms[0][1]==arms[1][1]
    counts=Counter()
    controls={}
    for choices in product(permutations(range(3)), repeat=3):
        a,b=[execute(v,choices) for v in arms]
        assert a[0]==tuple("abc") and b[0]==tuple("acb")
        assert a[2:]==b[2:]
        order=[("X","Y","Z").index(t) for t in a[2]]
        h1,t1=first_and_tail(a[1],tuple("cab"),order,"a")
        h2,t2=first_and_tail(b[1],tuple("cab"),order,"a")
        assert h1==h2 and sorted([len(t1),len(t2)])==[1,5]
        counts["verified_common_orders"]+=1
        if a[2][0]=="X":
            pair=[]
            for tail in (t1,t2):
                if len(tail)==1:
                    pair.append("stop")
                else:
                    donor,receiver=order[1:]
                    cargo=tail[0][donor][0]
                    assert tail[-1][receiver]==(cargo,)
                    pair.append(a[2][1]+"->"+a[2][2]+":"+cargo)
            controls["".join(a[2])]=pair
    assert controls=={"XYZ":["Y->Z:c","stop"],"XZY":["stop","Z->Y:b"]}
    return {"tree_recovered_from_both_scramblings":arms[0][1],"counts":counts,
            "first_X_results_by_source_b_then_c":controls}


if __name__=="__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))
