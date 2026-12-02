"""Fixed-root inclusion model and its least singleton-leaf extension."""
from functools import lru_cache
from pathlib import Path
import sys

deps = Path(sys.argv[2]).resolve() if len(sys.argv)>2 else Path(__file__).resolve().parent.parent
sys.path.insert(0,str(deps/'balanced_root_delivery'))
from pinned import certificate, producer, verifier, Carrier, Pruning, initial_owners, transfer, move


def rows(table,children):
    return [{j for j,col in enumerate(table) if col & (1<<v)} for v in children]


def columns(sites,k):
    return tuple(sum(1<<v for v,row in enumerate(sites) if j in row) for j in range(k))


@lru_cache(maxsize=100000)
def rank(tree,table):
    return tuple(verifier.profile_check(tree,len(table),list(table)))


def leaf_minimum(tree,table):
    ch=verifier.cached_topology(tree)[0]
    live=rows(table,ch)
    out=[set() for _ in ch]
    for v,kids in reversed(tuple(ch.items())):
        if kids:
            out[v]=set().union(*(out[c] for c in kids))
        else:
            if len(live[v])!=1:
                raise ValueError('singleton leaves required')
            out[v]=live[v]
    out[0]=live[0]
    return columns(out,len(table))


def successors(tree,table,fixed_rank=None):
    ch=verifier.cached_topology(tree)[0]
    result={}
    for j,mask in enumerate(table):
        for v in ch:
            if v==0 or not mask>>v&1:
                continue
            candidate=list(table)
            candidate[j] ^= 1<<v
            nxt=tuple(candidate)
            try:
                q=rank(tree,nxt)
            except verifier.InterfaceNotPreserved:
                continue
            if fixed_rank is None or fixed_rank==q:
                result[j,v]=nxt
    return result


def direct_grade(tree,old,new,values):
    ch=verifier.cached_topology(tree)[0]
    addresses={0:()}
    for p,kids in ch.items():
        for k,c in enumerate(kids):
            addresses[c]=addresses[p]+(k,)
    src=[v for v in ch if old>>v&1]
    dst=[v for v in ch if new>>v&1]
    f=Carrier('fixed-tree-test',tuple(addresses[v] for v in src))
    c=Carrier('fixed-tree-test',tuple(addresses[v] for v in dst))
    assert set(values)==set(src)
    ans=Pruning(f,c).aggregate(tuple(values[v] for v in src))
    return {v:int(a) for v,a in zip(dst,ans)}
