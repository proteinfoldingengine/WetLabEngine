"""Trace stock nested calls and original custody through two peer-sharing preparations."""
from collections import Counter
from functools import lru_cache
from itertools import permutations
import gzip
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"occupied_sibling"))
from test import BINARY, CERT, SOURCE, chains, columns, edited_site, stock, table, verifier
sys.path.insert(0,str(HERE.parent/"clearance_order_and_custody"))
from grade import ledger

RECEIVER=(BINARY,BINARY,())
TREE=(BINARY,BINARY,BINARY,RECEIVER)
NODES=stock.layout(TREE)
V=NODES[0][-1]
G,H,L=NODES[V]
U,W=NODES[G]
TGT=[3,2,2,2,2,2,2]
K=6
C=2
PARENT={t:v for v,ts in enumerate(NODES) for t in ts}
COUNT=len(NODES)


def preparation():
    rows=[list(range(K))]
    for r in ((0,1),(0,2),(1,2)):
        rows.extend([list(r)]+[[z] for z in r])
    rows.extend([[3,4,5],[3,4],[3],[4],[3,5],[3],[5],[4]])
    return columns(rows,K)


def peer_change(masks,a,b):
    rows=table(masks,COUNT)
    rename={a:b,b:a}
    for t in (H,*NODES[H],L):
        rows[t]=sorted(rename.get(z,z) for z in rows[t])
    return columns(rows,K)


@lru_cache(None)
def profile(masks):
    return tuple(verifier.profile_check(TREE,K,list(masks)))


def check(path,order):
    assert profile(tuple(path[0]))==profile(tuple(path[-1]))==tuple(TGT)
    assert path[-1]==permute_canonical(order)
    for a,b in zip(path,path[1:]):
        edited_site(a,b)
        assert sum(abs(x-y) for x,y in zip(profile(tuple(b)),TGT))<=1


@lru_cache(None)
def permute_canonical(order):
    _,_,end=verifier.model(TREE,TGT,K)
    return [end[order.index(z)] for z in range(K)]


def last_visit(path):
    changed=[edited_site(a,b) for a,b in zip(path,path[1:])]
    last=max((i for i,v in enumerate(changed,1) if v in NODES[0]),default=0)
    # The final child pass visits the other three branches before V.
    rest=changed[last:]
    n=sum(v<V for v in rest)
    assert all(v<V for v in rest[:n]) and all(v>V for v in rest[n:])
    return last+n


def receipts(src,order):
    reads=[]
    def collect(frame,event,_):
        if event!="call" or frame.f_code is not stock.normalize.__code__:
            return
        parent=frame.f_back
        if parent.f_code is not stock._normalize.__code__:
            return
        a=parent.f_locals
        if a["t"]!=RECEIVER or a["c"]!=a["children"][0]:
            return
        up=parent.f_back
        while up and up.f_code.co_name!="child_call":
            up=up.f_back
        assert up and up.f_locals["c"]==V
        enc=up.f_locals["labels"]
        sites=up.f_locals["vs"]
        child_frame=frame.f_locals
        reads.append(dict(selected=[sites[a["children"][j]] for j in a["chosen"]],
                          anchor=enc[a["anchor"]],ordered_child_input=[enc[z] for z in a["labels"]],
                          unordered_child_palette=sorted(enc[z] for z in a["labels"]),
                          local_tip_masks=child_frame["state"]))
    previous=sys.getprofile()
    try:
        sys.setprofile(collect)
        path=stock.normalize(src,TREE,K,TGT,order)
    finally:
        sys.setprofile(previous)
    assert path==stock.normalize(src,TREE,K,TGT,order)
    check(path,order)
    assert len(reads)==2
    return path,reads


def edit(path,i):
    before,after=path[i-1:i+1]
    site=edited_site(before,after)
    z,=[z for z in range(K) if before[z]!=after[z]]
    return [i,site,z,"+" if after[z]&(1<<site) else "-"]


def owners(path,checked=False):
    # Follow only original units on the identical branch G in both preparations.
    keep={(t,z):t for t in (G,U,W) for z in range(K) if path[0][z]&(1<<t)}
    history=[tuple(keep.values())]
    for a,b in zip(path,path[1:]):
        site=edited_site(a,b)
        z,=[z for z in range(K) if a[z]!=b[z]]
        if not (b[z] & (1<<site)):
            for key,loc in keep.items():
                if key[1]==z and loc==site:
                    keep[key]=PARENT[site]
        history.append(tuple(keep.values()))
    if checked:
        frames=[table(s,COUNT) for s in path]
        slow={key:key[0] for key in keep}
        for i,(t,z,action,origins) in enumerate(ledger(frames,NODES),1):
            if action=="-":
                for orig in origins:
                    if (orig,z) in slow:
                        assert slow[orig,z]==t
                        slow[orig,z]=PARENT[t]
            assert tuple(slow.values())==history[i]
    return list(keep),history


def join(a,b):
    i,j=len(a),len(b)
    while i and j and a[i-1]==b[j-1]:
        i-=1
        j-=1
    assert i<len(a) and j<len(b)
    return i,j


def binary_window():
    doc=json.load(gzip.open(SOURCE/CERT))
    r=next(r for r in doc["records"] if r["identity"]==["N","C",[3,2],3,"reversal","compact"])
    calls=[]
    def observe(f,event,_):
        if event!="call" or f.f_code.co_filename!=stock.__file__:
            return
        stack=f
        while stack and (stack.f_code.co_name!="cross" or stack.f_code.co_filename!=stock.__file__):
            stack=stack.f_back
        if stack:
            calls.append(f.f_code.co_name)
    prev=sys.getprofile()
    try:
        sys.setprofile(observe)
        path=stock.normalize(r["start"],stock.TREES["C"],3,[3,2])
    finally:sys.setprofile(prev)
    assert path==r["path"]
    names=Counter(calls)
    assert names["cross"]==2 and names["replace_role"]==4
    assert set(names)<={"cross","replace","replace_role","vertices","<genexpr>","<listcomp>"}
    return dict(frames=[19,20,21,22],functions_across_both_binary_swaps=names,
                simultaneous_tip_counts=[sum(bool(path[i][0]&(1<<t)) for t in (2,3)) for i in (19,20,21,22)])


def panel():
    src=preparation()
    alt=peer_change(src,3,4)
    counts=Counter()
    example=None
    persistent=None
    for order in permutations(range(K)):
        paths=[stock.normalize(s,TREE,K,TGT,order) for s in (src,alt)]
        for p in paths:check(p,order)
        counts["paired_complete_presentations"]+=1
        p,other=paths
        i,j=join(p,other)
        keys,hist=owners(p)
        keys2,hist2=owners(other)
        assert keys==keys2
        at_join=hist[i]!=hist2[j]
        at_end=hist[-1]!=hist2[-1]
        counts["different_G_original_owners_at_suffix_join"]+=at_join
        counts["different_G_original_owners_at_return"]+=at_end
        if at_end and persistent is None:
            persistent=dict(order=order,joins=[i,j],suffix_frames=len(p)-i,originals=keys,
                            at_join=[hist[i],hist2[j]],at_return=[hist[-1],hist2[-1]])
        boundary=last_visit(p)
        f=table(p[boundary],COUNT)
        shared,=set(f[G])&set(f[H])
        assert f[U]==[shared]
        if shared!=C:continue
        counts["acquired_c_read_on_G_and_H"]+=1
        keep=[e for e in chains(p,V,(G,H),C) if e["second_gain"]<=boundary and
              all(s[C]&(1<<G) and s[C]&(1<<H) for s in p[e["second_gain"]:boundary+1])]
        assert len(keep)==1
        candidate=[z for z in order if z in f[G]]
        if candidate[0]==C:continue
        counts["c_read_overrides_ordinary_palette_at_G"]+=1
        if example is None:
            example=dict(order=order,entry=boundary,acquisition=keep[0])
    for data in (example,persistent):
        if data is None:continue
        order=tuple(data["order"])
        path,reads=receipts(src,order)
        altpath,altreads=receipts(alt,order)
        for p in (path,altpath):owners(p,checked=True)
        data.update(original_reads=reads,peer_variant_reads=altreads)
    assert example
    o=tuple(example["order"])
    p,_=receipts(src,o)
    i=example["entry"]
    f=table(p[i],COUNT)
    other_role,=set(f[G])-{C}
    arm=peer_change(p[i],C,other_role)
    original,base_reads=receipts(p[i],o)
    changed,changed_reads=receipts(arm,o)
    assert base_reads[0]["anchor"]==C and changed_reads[0]["anchor"]==other_role
    # Both reentries use the same tree, order, rank profile and canonical endpoint.
    # Compare their first pass through V to the original on G, excluding any other branch work.
    def g_edits(path):
        return [edit(path,k)[1:] for k in range(1,len(path)) if edited_site(path[k-1],path[k]) in (G,U,W)]
    prefix=next((k for k in range(1,len(original)) if edited_site(original[k-1],original[k]) in NODES[0]),len(original))
    cp=next((k for k in range(1,len(changed)) if edited_site(changed[k-1],changed[k]) in NODES[0]),len(changed))
    factual=g_edits(original[:prefix])
    assert g_edits(p[i:])==factual and factual!=g_edits(changed[:cp])
    example.update(holding_at_read={str(t):f[t] for t in (V,G,U,W,H,*NODES[H],L)},
                   unchanged_G_read=base_reads[0],intervened_G_read=changed_reads[0],
                   factual_G_edits=factual,peer_control_G_edits=g_edits(changed[:cp]),
                   changed_control_sites=[v for v in range(COUNT) if f[v]!=table(arm,COUNT)[v]])
    return dict(nodes=NODES,counts=counts,positive=example,persistent_ownership=persistent,
                original_binary=binary_window())


if __name__=="__main__":
    print(json.dumps(panel(),indent=2,sort_keys=True))
