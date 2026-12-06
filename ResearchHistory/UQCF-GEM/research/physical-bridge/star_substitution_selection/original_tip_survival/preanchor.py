"""Passive readout of original transfers before the first ternary anchor of v16.53."""
from collections import Counter
from functools import lru_cache
from itertools import permutations
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'peer_source'))
from replay import BINARY, G, H, K, NODES, R, TREE, V, columns, edges, profile, source, stock, table, verifier
sys.path.insert(0, str(HERE.parent / 'clearance_order_and_custody'))
from grade import ledger


def run(start, tree, order):
    nodes = stock.layout(tree)
    v_node = next(c for i,c in enumerate(nodes[0]) if tree[i] == R)
    q = tuple(verifier.profile_check(tree,K,start))
    reads = []
    def inspect(frame,event,arg):
        if event != 'call' or frame.f_code is not stock.normalize.__code__:
            return
        parent = frame.f_back
        if parent.f_code.co_name != 'child_call' or parent.f_locals['c'] != v_node:
            return
        outer_path = parent.f_back.f_locals['path']
        reads.append(len(outer_path)-1)

    previous = sys.getprofile()
    try:
        sys.setprofile(inspect)
        path = stock.normalize(start,tree,K,list(q),order)
    finally:
        sys.setprofile(previous)
    assert len(reads)==2
    assert path[-1] == [canonical(tree,q)[order.index(z)] for z in range(K)]
    assert all(sum(abs(a-b) for a,b in zip(checked(tree,tuple(s)),q))<=1 for s in path)
    events = edges(path)
    return path, reads, events


@lru_cache(None)
def checked(tree,state):
    return tuple(verifier.profile_check(tree,K,list(state)))


@lru_cache(None)
def canonical(tree,q):
    return verifier.model(tree,list(q),K)[2]


def prepare(rich, perm=(0,1,2,3)):
    # Keep the 20-site ternary receiver intact. Prepare its earlier sibling instead.
    rows = table(source(True),len(NODES))
    rows[2:4] = [[0,1] if i==rich else [0] for i in range(2)]
    packed = [rows[0]]+[rows[i] for j in perm for i in stock.vertices(NODES,NODES[0][j])]
    return columns(packed,K)


def study():
    prepared = [prepare(s) for s in (0,1)]
    counts = Counter()
    examples = {}
    for order in permutations(range(K)):
        runs = [run(s,TREE,order) for s in prepared]
        (p,read,ed),(b,other_read,other_ed) = runs
        assert read == other_read and p[1:] == b[1:]
        assert set(table(p[1],len(NODES))[2])==set(table(p[1],len(NODES))[3])=={0,1}
        keep, cut = sorted((0,1),key=order.index)
        assert ed[1:3] == other_ed[1:3] == [(2,cut,'-'),(3,cut,'-')]
        assert read[0]>=3
        units = [[int(cut in table(s,len(NODES))[tip]) for tip in (2,3)] for s in prepared]
        assert units == ([[1,0],[0,1]] if cut==1 else [[1,1],[1,1]])
        counts['same_full_state_and_remaining_physical_path']+=1
        counts['opposite_first_positive_source_after_table_agrees']+=units[0]!=units[1]
        counts['same_two_positive_sources_after_table_agrees']+=units[0]==units[1]
        if cut not in examples:
            audit=[]
            for start,(path,reads,events) in zip(prepared,runs):
                q=list(checked(TREE,tuple(start)))
                verifier.path_check(TREE,K,q,path,start,[canonical(TREE,tuple(q))[order.index(z)] for z in range(K)])
                assert path==stock.normalize(start,TREE,K,q,order)
                hist=ledger([table(m,len(NODES)) for m in path],NODES)
                assert [e[:3] for e in hist] == events
                audit.append(dict(first_three=hist[:3],anchor_frames=reads,
                                  original_at_each_tip_on_first_read=[
                                      [z for z in range(K) if all(s[z]>>t&1 for s in path[:reads[0]+1])]
                                      for t in (2,3)], steps=len(events)))
            examples[cut]=dict(order=order, histories=audit)
    order=(0,1,2,3,4,5)
    timing=Counter()
    for perm in permutations(range(4)):
        tree=tuple(TREE[i] for i in perm)
        nodes=stock.layout(tree)
        a=nodes[0][perm.index(0)]
        tips=nodes[a]
        path,reads,ed=run(prepare(0,perm),tree,order)
        loss=next(i for i,e in enumerate(ed,1) if e == (tips[0],1,'-'))
        before=loss<=reads[0]  # read at state after this many edits
        assert before == (perm.index(0)<perm.index(3))
        timing['source_before_anchor' if before else 'anchor_before_source']+=1
    return dict(counts=counts,examples=examples,outer_child_order_control=timing)


if __name__=='__main__':
    print(json.dumps(study(),indent=2,sort_keys=True))
