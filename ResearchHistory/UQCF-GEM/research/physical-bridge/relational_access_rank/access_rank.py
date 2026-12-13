#!/usr/bin/env python3
"""Conditional relational-access rank theorem; independent exact finite audit.
Uses the P1 nearest-retained-prefix fiber rule and original FCV shape universe.
Does not execute original repository modules or infer physical access/activation.
"""
from itertools import product, combinations
from collections import Counter, defaultdict
from fractions import Fraction as F
import json

HIST=[((),(0,),(1,),(0,0),(0,1),(1,0),(1,1)),
      ((),(0,),(0,0),(0,1),(0,0,0),(0,0,1)),
      ((),(0,),(1,),(2,),(1,0),(1,1),(2,0)),
      ((),(0,),(1,),(0,0),(0,0,0),(1,0),(1,0,0))]
def shapes():
    out={}
    for n in range(1,6):
        for p in product(*(range(i) for i in range(1,n))):
            children=[[] for _ in range(n)]
            for i,j in enumerate(p,1):children[j].append(i)
            def code(i):return '('+''.join(sorted(code(j) for j in children[i]))+')'
            if code(0) in out:continue
            keys=[]
            def walk(i,k):
                keys.append(k)
                for j,c in enumerate(sorted(children[i],key=code)):walk(c,k+(j,))
            walk(0,());out[code(0)]=tuple(keys)
    return list(out.values())+HIST

def subsets(a):
    return (tuple(a[i] for i in range(len(a)) if m>>i&1) for m in range(1<<len(a)))
def ancestor(u,Y):return max((y for y in Y if u[:len(y)]==y),key=len)
def cone(v,u):return u[:len(v)]==v

def rank(rows,n):
    a=[list(map(F,r)) for r in rows];r=0
    for c in range(n):
        pivot=next((i for i in range(r,len(a)) if a[i][c]),None)
        if pivot is None:continue
        a[r],a[pivot]=a[pivot],a[r]
        z=a[r][c];a[r]=[x/z for x in a[r]]
        for i in range(r+1,len(a)):
            if a[i][c]:
                z=a[i][c];a[i]=[x-z*y for x,y in zip(a[i],a[r])]
        r+=1
    return r

def components(V,edges):
    parent={v:v for v in V}
    def find(v):
        while parent[v]!=v:v=parent[v]
        return v
    for a,b in edges:parent[find(a)]=find(b)
    out=defaultdict(set)
    for v in V:out[find(v)].add(v)
    return list(out.values())

def audit(X,Y,C):
    # Equal retained singleton grades; compare equal-total contrasts on D only.
    D=tuple(u for u in X if u not in Y);n=len(D)
    owner={u:ancestor(u,Y) for u in D};A=set(owner.values())
    B=[[1]*n]+[[int(cone(v,u)) for u in D] for v in C]
    P=[[int(owner[u]==y) for u in D] for y in Y]
    direct=rank(B+P,n)-rank(B,n)
    # Graph construction independent of matrix rank: cut the observed tree edges.
    blocks=components(X,[(v[:-1],v) for v in X if v and v not in C])
    edge=set();witness=[]
    for cell in blocks:
        ds=cell.intersection(D);owners={owner[u] for u in ds}
        edge.update(combinations(sorted(owners),2))
        for u,v in combinations(sorted(ds),2):
            if owner[u]==owner[v]:continue
            d=[int(x==u)-int(x==v) for x in D]
            assert all(sum(x*y for x,y in zip(row,d))==0 for row in B)
            im=tuple(sum(x*y for x,y in zip(row,d)) for row in P)
            assert sum(abs(x) for x in im)==2 and sum(im)==0
            witness.append(im)
    graph=len(A)-len(components(A,edge))
    # Every owner-edge difference is realized by equal-total positive unit sources.
    assert rank(witness,len(Y))==graph==direct
    return direct,len(A),len(witness)

def main():
    totals=Counter();hist=Counter();by_access=defaultdict(Counter)
    for X in shapes():
        edges=tuple(v for v in X if v)
        for Y in subsets(X):
            if () not in Y or any(v and v[:-1] not in Y for v in Y):continue
            for C in subsets(edges):
                g,a,w=audit(X,Y,C)
                totals['cases']+=1;totals['graph_rank_agreement']+=1
                totals['positive_gain']+=g>0;totals['zero_gain']+=g==0
                totals['unit_pair_witnesses']+=w
                hist[g]+=1
                k=by_access[len(C)];k['cases']+=1;k['positive']+=g>0
                if not C:
                    assert g==max(0,a-1);totals['no_cut_controls']+=1
                if len(C)==len(edges):
                    assert g==0;totals['all_cut_controls']+=1
                if Y==X:
                    assert g==0;totals['identity_controls']+=1
                if a<=1:
                    assert g==0;totals['at_most_one_owner_controls']+=1
    # Explicit example: two lost leaves go to different retained parents.
    X=((),(0,),(1,),(0,0),(1,0));Y=((),(0,),(1,))
    assert audit(X,Y,())[0]==1
    assert audit(X,Y,((0,),))[0]==0
    # Relabel/reorder all carriers for a full covariance replay.
    for X in shapes():
        rename={v:tuple(20-3*x for x in v) for v in X}
        XX=tuple(rename[v] for v in reversed(X))
        edges=tuple(v for v in X if v)
        for Y in subsets(X):
            if () not in Y or any(v and v[:-1] not in Y for v in Y):continue
            YY=tuple(rename[v] for v in reversed(Y))
            for C in subsets(edges):
                assert audit(X,Y,C)==audit(XX,YY,tuple(rename[v] for v in C))
                totals['relabeling_checks']+=1
    # Genuine fixed six-vertex loss pair; same one-leaf unit-grade transfer at source.
    # Neither is recast as a successful receiver acquisition.
    p=(-1,0,0,0,1,1);active=(1,23,47);quiet=(5,23,43)
    def raw_loss(z,s):
        assert z[s]&4
        out=list(z);out[s]&=~4
        return tuple(out)
    def q(z):
        return next(k for k in range(1,4) if any(
            (sum(1<<v for v in (1,2,3) if any(z[j]&(1<<v) for j in S)))==14
            for S in combinations(range(3),k)))
    assert raw_loss(active,2)==raw_loss(quiet,0)==(1,23,43)
    assert (q(active),q(quiet),q(raw_loss(active,2)))==(1,2,2)
    return {'scope':'21 original-shape/historical carriers; all prefix-retained subsets and all pre-cut sets; fixed retained grades and equal total; post-access to full retained grade assumed',
            'instances':len(shapes()),'counts':dict(totals),'gain_rank_histogram':dict(hist),
            'by_number_of_pre_cut_reads':dict(by_access),
            'two_owner_witness':{'fine':[[],[0],[1],[0,0],[1,0]],'coarse':[[],[0],[1]],'no_cut_gain_rank':1,'one_separating_cut_gain_rank':0},
            'fixed_six_vertex_control':{'active_before':active,'quiet_before':quiet,'shared_after':raw_loss(active,2),'active_root_cover':[1,2],'quiet_root_cover':[2,2],'both_source_unit_grade_changes':'same +1 to root upon deleting child2; no claimed native receiver acquisition'},
            'native_bridge_status':'NOT_DERIVED','gemini_called':False}
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))
