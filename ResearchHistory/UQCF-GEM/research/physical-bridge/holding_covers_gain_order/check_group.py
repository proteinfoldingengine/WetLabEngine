"""Separate the membership-cover graph, realized child groups, and the two gain orders."""
from collections import Counter
from functools import cache
from hashlib import sha256
from itertools import permutations
from pathlib import Path
import json
import sys

entry=Path(sys.argv.pop(1))
assert sha256((entry/"test_entry.py").read_bytes()).hexdigest()=="e20073467e7d6ecfdc535dd1c6b2ff52a870509ca66eb5230f49342c33d48c67"
sys.path.insert(0,str(entry))
from test_entry import left, native, packed, menu, update, window, dispatch
FULL=31
def below(a,b):
    return a!=b and a&b==a
def covers(rows,parent):
    lower={r for r in rows if below(r,parent)}
    return sorted(r for r in lower if not any(below(r,s) for s in lower))
def recover(state):
    maxima=covers(state,FULL)
    singles=[r for r in maxima if state.count(r)==1]
    return maxima,singles
def group(state,parent):
    return [i for i,v in enumerate(state) if v in covers(state,parent)]
def candidates(state,parent):
    out=[]
    for i in group(state,parent):
        delta=parent^state[i]
        if delta.bit_count()==1 and (i,delta) in menu(state,FULL):
            out.append((i,delta))
    return out
maxima,singles=recover(left)
parent,=singles
site=left.index(parent)
children=group(left,parent)
assert site==7 and children==[1,6,10]
cover_parents={i:[j for j,r in enumerate((*left,FULL))
                  if left[i] in covers(left,r)] for i in children}
for p in permutations(range(5)):
    transform=lambda mask:sum(1<<p[k] for k in range(5) if mask & (1<<k))
    other=tuple(transform(v) for v in reversed(left))
    assert recover(other)[1]==[transform(parent)]
    assert sorted(10-i for i in group(other,transform(parent)))==children

def maps(state):
    return {tuple(t[i] for i in range(11)) for t in native["completions"](packed(state))}
initial=maps(left)
groups=Counter(tuple(i for i,p in enumerate(t) if p==site) for t in initial)
common=sorted(set.intersection(*(set(g) for g in groups)))
possible=sorted(set.union(*(set(g) for g in groups)))
examples={}
for t in sorted(initial):
    g=[i for i,p in enumerate(t) if p==site]
    examples.setdefault("exact" if g==children else "other",{"children":g,"tree":t})
B=(10,4);A=(6,1)
assert set(candidates(left,parent))=={B,A}
def trace(edits):
    state=left
    frames=[]
    for e in (*edits,None):
        options=candidates(state,parent)
        frames.append({"rows":state,"parent_class":[i for i,v in enumerate(state) if v==parent],
                       "cover_sites":group(state,parent),"allowed_cover_gains":options,
                       "full_menu":sorted(menu(state,FULL)),"loss_worker":dispatch(state)})
        if e is not None:
            assert e in options
            state=update(state,e)
    return frames
ba,ab=trace((B,A)),trace((A,B))
assert ba[-1]==ab[-1]
sB,sA,final=ba[1]["rows"],ab[1]["rows"],ba[-1]["rows"]
btrees,atrees=maps(sB),maps(sA)
assert btrees & atrees == initial
# Count labeled rooted trees by unordered partitions of the descendant set.
def count(state,low,high):
    vals=(*state,FULL)
    @cache
    def tree(p,rest):
        return 1 if not rest else sum(forest(p,rest,k) for k in range(low,min(high,rest.bit_count())+1))
    @cache
    def forest(p,remaining,k):
        if not k:return int(not remaining)
        if remaining.bit_count()<k:return 0
        first=remaining & -remaining
        block=remaining; result=0
        while block:
            if block & first:
                rest=forest(p,remaining^block,k-1)
                if rest:
                    v=block
                    while v:
                        bit=v&-v;v-=bit;i=bit.bit_length()-1
                        if vals[i]&vals[p]==vals[i]:result+=rest*tree(i,block^bit)
            block=(block-1)&remaining
        return result
    return tree(11,2047)
counts={f"{lo}..{hi}":[count(v,lo,hi) for v in (left,sB,sA,final)] for lo,hi in [(2,3),(2,4),(2,5),(1,11)]}
assert counts["2..4"][:3]==[len(initial),len(btrees),len(atrees)]
def copy_moves(state,scope):
    classes=covers(state,FULL) if scope=="maximal" else set(state)
    if scope=="all_with_root":
        classes=set(classes)|{FULL}
    return sorted({e for v in classes for e in candidates(state,v)})
def close(state,path):
    moves=copy_moves(state,"maximal")
    if not moves:
        return [{"gains":path,"end":state,"worker":dispatch(state)}]
    return [leaf for e in moves for leaf in close(update(state,e),path+[e])]
def eager(edits):
    state=left; steps=[]
    for gain in edits:
        if gain not in menu(state,FULL):
            return {"steps":steps,"blocked":gain,"end":state}
        state=update(state,gain)
        losses=dispatch(state)
        steps.append({"gain":gain,"losses":losses})
        for e in losses:
            assert e in menu(state,FULL)
            state=update(state,e)
    return {"steps":steps,"end":state}
scope_moves={k:copy_moves(left,k) for k in ("maximal","all_proper","all_with_root")}
extra=[]
for e in set(scope_moves["all_with_root"])-set(scope_moves["maximal"]):
    nxt=update(left,e)
    extra.append({"gain":e,"hits_boundary":FULL in nxt,
                  "peers_equal_to_receiver":[i for i,v in enumerate(nxt) if i!=1 and v==nxt[1]]})
follow={"candidates":scope_moves,"closure_paths":close(left,[]),"extra_moves":sorted(extra,key=lambda r:r["gain"]),
        "eager":[eager((B,A)),eager((A,B))]}
print(json.dumps({"follow_up":follow,"maximal_masks":maxima,"unique_maximal_mask":parent,"site":site,
    "cover_children":children,"cover_parents":cover_parents,"actual_group_counts":[[g,n] for g,n in sorted(groups.items())],
    "required_children":common,"possible_children":possible,"group_examples":examples,"orders":[ba,ab],"counts":counts,
    "intersection":len(btrees&atrees),"only_site10":len(btrees-atrees),"only_site6":len(atrees-btrees),
    "new_at_final_beyond_union":counts["2..4"][-1]-len(btrees|atrees)},indent=2))
