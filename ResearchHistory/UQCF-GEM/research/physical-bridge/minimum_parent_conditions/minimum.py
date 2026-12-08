"""Find globally smallest conjunctions of direct parent assignments forcing two gains."""
from collections import defaultdict
from hashlib import sha256
from itertools import combinations, permutations, product
import json
from pathlib import Path
import sys

entry = Path(sys.argv.pop(1))
assert sha256((entry/"test_entry.py").read_bytes()).hexdigest()=="e20073467e7d6ecfdc535dd1c6b2ff52a870509ca66eb5230f49342c33d48c67"
sys.path.insert(0,str(entry))
from test_entry import left, encode, producer, native, packed, menu, update, window

wanted=((10,4),(6,1))
intermediate=update(left,wanted[0])
assert wanted[0] in menu(left,31) and wanted[1] in menu(intermediate,31)
assert window(intermediate) and window(update(intermediate,wanted[1]))
trees=native["completions"](packed(left))
vectors=[tuple(t[i] for i in range(11)) for t in trees]
assert len(vectors)==len(set(vectors))==7313
reference=(6,7,1,1,6,11,7,11,11,11,7)
ref=vectors.index(reference)
palettes=list(permutations(range(5)))

def succeeds(data, order):
    idx,tree,cols,ranks=data
    try:
        frames=producer.normalize(cols,tree,5,ranks,order=list(order))
    except producer.ConstructionFailure as exc:
        frames=exc.path
    assert frames and frames[0]==cols
    step=0
    for before,after in zip(frames,frames[1:]):
        if before==after:
            continue
        site,mask=wanted[step]
        k=mask.bit_length()-1
        expected=before[:]
        bit=1<<idx.index(site)
        assert not expected[k]&bit
        expected[k]|=bit
        if expected!=after:
            return False
        step+=1
        if step==2:
            return True
    return False

def enc_order(tree,child_lists):
    idx=[]
    def visit(v):
        idx.append(v)
        return tuple(visit(c) for c in child_lists.get(v,()))
    shape=visit(11)
    values=(*left,31)
    cols=[sum(1<<j for j,v in enumerate(idx) if values[v]&(1<<k)) for k in range(5)]
    ranks=[producer.coordinate(cols,c) for c in producer.layout(shape) if c]
    return idx,shape,cols,ranks

fixed=[]; robust=[]; arbitrary=[]
ascending_rejected=0
for i,tree in enumerate(trees):
    data=encode(left,tree,True)
    if not succeeds(data,palettes[0]):
        continue
    fixed.append(i)
    if not all(succeeds(data,p) for p in palettes[1:]):
        continue
    robust.append(i)
    ascending=encode(left,tree,False)
    if not succeeds(ascending,palettes[0]):
        ascending_rejected+=1
        continue
    children=defaultdict(list)
    for child,parent in tree.items():
        children[parent].append(child)
    nodes=sorted(children)
    def every_order():
        for order in product(*(permutations(children[p]) for p in nodes)):
            data=enc_order(tree,dict(zip(nodes,order)))
            if not all(succeeds(data,p) for p in palettes):
                return False
        return True
    if every_order():
        arbitrary.append(i)

allmask=(1<<len(trees))-1
supports=defaultdict(int)
for i,v in enumerate(vectors):
    for edge in enumerate(v):supports[edge]|=1<<i

def extensions(edges):
    mask=allmask
    for e in edges:mask &= supports[e]
    return mask

def minimize(good, focus):
    positive=sum(1<<i for i in good)
    if not focus:return None
    counts=[]
    for k in range(12):
        # Every nonvacuous sufficient condition occurs in some successful tree.
        candidates={q for i in focus for q in combinations(enumerate(vectors[i]),k)}
        winners=[]
        for q in sorted(candidates):
            ext=extensions(q)
            if ext and not ext & ~positive:
                winners.append((q,ext.bit_count()))
        counts.append([k,len(candidates),len(winners)])
        if winners:
            q,n=min(winners,key=lambda w:(-w[1],w[0]))
            counter=[]
            for e in q:
                bad=extensions([other for other in q if other!=e]) & ~positive
                assert bad
                counter.append({"omitted":e,"failing_parent_vector":vectors[(bad&-bad).bit_length()-1]})
            assert sum(all(v[j]==p for j,p in q) for v in vectors)==n
            return {"minimum":k,"levels":counts,"all_minima":winners,"example":q,
                    "extends":n,"deletion_counterexamples":counter}

def policy(ids):
    mask=sum(1<<i for i in ids)
    return {"successful_trees":len(ids),"common_to_successes":sorted(e for e,x in supports.items() if mask and mask&x==mask),
            "global":minimize(ids,ids),"witness":minimize(ids,[ref]) if ref in ids else None}

def partial(focus, ids):
    positive=sum(1<<i for i in ids)
    valid={}
    for i in focus:
        edges=tuple(enumerate(vectors[i]))
        for k in range(1,12):
            for q in combinations(edges,k):
                if q in valid: continue
                mask=extensions(q)
                if mask.bit_count()>=2 and not mask & ~positive:
                    valid[q]=mask.bit_count()
    if not valid:return None
    size=min(map(len,valid))
    ties=sorted((q,n) for q,n in valid.items() if len(q)==size)
    best=max(valid.values())
    widest=min((q for q,n in valid.items() if n==best),key=lambda q:(len(q),q))
    return {"count":len(valid),"minimum":size,"ties":ties,"max_extensions":best,"widest":widest}

assert fixed==robust
common=policy(robust)["common_to_successes"]
supplement={"global":partial(robust,robust),"witness":partial([ref],robust),
            "trees_with_all_common_edges":extensions(common).bit_count(),
            "support_of_single_edges":[[e,m.bit_count()] for e,m in sorted(supports.items())]}
print(json.dumps({"partial_tree":supplement,"trees":len(trees),"forced_parents":sorted(e for e,v in supports.items() if v==allmask),
    "start":left,"descending_default":policy(fixed),"descending_all_palettes":policy(robust),
    "all_orders":policy(arbitrary),"ascending_default_rejects_among_palette_robust":ascending_rejected},indent=2))
