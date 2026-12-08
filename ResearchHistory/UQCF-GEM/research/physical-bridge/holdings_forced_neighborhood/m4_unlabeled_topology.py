"""Exact two-enumerator reconstruction and pinned original M4 replay."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import hashlib,json,sys

ROOT=next(p for p in Path(__file__).resolve().parents if (p/"demos/v16.54-parent-support-connectivity").is_dir())
ARCH=ROOT/"demos/v16.54-parent-support-connectivity"
PINS={"mechanisms":"ab3541cba29d5e1ebd4fe6c56128daf020c1a81f","model":"a4a6407990c36084ab3b6e8e7da9022a4f9d63a8","universe":"517ab8e20bc364c106e9a9b3ffaac23dc3a3b258","verifier":"e19999dfd46cd134d8191a59da7b8bf2cdb74b43"}
for name,oid in PINS.items():
    raw=(ARCH/(name+".py")).read_bytes()
    assert hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==oid,name
sys.path.insert(0,str(ARCH))
from mechanisms import produce
from model import tau
from universe import case
from verifier import verify_record

def preparation(marker,expanded=True):
    h=dict(R=range(10), A=(0,1,2,3,4,8,9), B=(0,1,5,6,7,8,9), C=(2,4,5,7),
           D=(3,6), E=(1,2), F=(2,3), H=(1,5), I=(5,6), X=(0,1), W=(8,9),
           Y=(8,), Z=(9,) if marker is None else (9,marker))
    h={n:frozenset(s) for n,s in h.items()}
    if expanded:
        for n in ('R','A','B','X'): h[n]|={10,11}
        for n in ('R','A','F'): h[n]|={12,13}
        h.update(U=frozenset({10}),V=frozenset({11}),J=frozenset({12}),K=frozenset({13}))
    return h

def root(h):
    assert len(set(h.values()))==len(h) and all(h.values())
    r,=(n for n,s in h.items() if s==frozenset.union(*h.values()))
    return r

def by_parent(h,cap):
    r=root(h); ns=list(set(h)-{r})
    opts={n:[m for m in h if h[n]<h[m]] for n in ns}
    remaining=sorted(ns,key=lambda n:(len(opts[n]),n))
    ans=set(); arity=Counter()
    def rec(i,edges):
        if i==len(remaining):
            if all(c!=1 for c in arity.values()):ans.add(tuple(sorted(edges)))
            return
        n=remaining[i]
        for m in opts[n]:
            if arity[m]<cap:
                arity[m]+=1;rec(i+1,edges+[(n,m)]);arity[m]-=1
    rec(0,[]);return ans

def by_blocks(h,cap):
    r=root(h);sites=frozenset(h)-{r}
    allowed={m:frozenset(n for n in sites if h[n]<h[m]) for m in sites}
    internals=sorted((m for m in sites if len(allowed[m])>=2), key=lambda m:(len(allowed[m]),m))
    out=set()
    def rec(i,unused,edges):
        if i==len(internals):
            if 2<=len(unused)<=cap:
                out.add(tuple(sorted(edges+[(n,r) for n in unused])))
            return
        m=internals[i];below=tuple(sorted(unused & allowed[m]))
        rec(i+1,unused,edges)
        for q in range(2,min(len(below),cap)+1):
            for block in combinations(below,q):
                rec(i+1,unused.difference(block),edges+[(n,m) for n in block])
    rec(0,sites,[]);return out

def canonical(edges,h):
    def rec(v):
        return '('+''.join(sorted(rec(n) for n,p in edges if p==v))+')'
    return rec(root(h))

def intrinsic_signature(edges,h):
    r=root(h)
    kids={p:[n for n,m in edges if m==p] for p in h}
    return sorted(sum(bool(kids[n]) for n in kids[p]) for p in kids[r] if len(kids[p])==4)

def infer(h,cap):
    A=by_parent(h,cap); B=by_blocks(h,cap)
    assert A==B
    return A

def apply(h,cmd,names,L):
    k=len(L);M=[sorted(L[l] for l in h[n]) for n in names]; inv={v:l for l,v in enumerate(L)}
    req=case('M4','clone_sequence',k,[1]*len(M),tau(M),M,
             {'operations':[[L[i] for i in cmd]]})
    T=produce(req)
    assert T['status']=='PASS' and not verify_record(req,T)
    after={n:frozenset(inv[l] for l in S) for n,S in zip(names,T['path'][-1])}
    rec,=T['facts']['clones']
    assert rec['before']==tau(M) and rec['after']==tau(T['path'][-1])
    if cmd==(8,9):assert rec['safe'] and rec['exact'] and rec['before']==rec['after']
    return after,[rec['before'],rec['after'],len(T['path'])-1]

def test():
    cases={}
    for marker in (2,5,None):
        h=preparation(marker); names=list(h); k=14; want=h.copy()
        if marker is not None:want['Y']|={marker}
        expected_q=9 if marker is None else 8
        native_ct=0
        # Each cyclic shift of all fourteen role names and its reflected order,
        # crossed with original/reversed site order. Command labels covary.
        for L in (tuple((a+sign*i)%k for i in range(k)) for sign in (1,-1) for a in range(k)):
            for ns in (names,names[::-1]):
                out,R=apply(h,(8,9),ns,L)
                assert out==want and R==[expected_q,expected_q,int(marker is not None)]
                native_ct+=1
        reverse,rr=apply(h,(9,8),names,tuple(range(k)))
        assert reverse==preparation(None)
        before,post=infer(h,4),infer(want,4)
        relaxed=infer(want,5)
        assert post<=before
        if marker is not None:
            e,=post
            assert dict(e)['X']=={2:'B',5:'A'}[marker] and dict(e)['F']=='A'
            sg=intrinsic_signature(e,want)
            assert sg=={2:[1,1],5:[0,2]}[marker]
        else:
            e=None;sg=None
        swapped={n[::-1]+'!' : frozenset(13-x for x in L) for n,L in reversed(tuple(want.items()))}
        assert {canonical(e,swapped) for e in infer(swapped,4)}=={canonical(e,want) for e in post}
        cases[str(marker)]=dict(before_named=len(before),after_named=len(post),relaxed_named=len(relaxed),
              prior_codes=sorted({canonical(e,h) for e in before}),
              post_codes=sorted({canonical(e,want) for e in post}),
              relaxed_codes=sorted({canonical(e,want) for e in relaxed}),signature=sg,edges=e,
              native_calls=native_ct,cover=[expected_q,expected_q],reverse_control=rr,
              before_rows={n:sorted(y) for n,y in h.items()},after_rows={n:sorted(y) for n,y in want.items()})
    a,b,c=[cases[i] for i in ('2','5','None')]
    assert (a['before_named'],b['before_named'],c['before_named'])==(3,3,17)
    assert (a['after_named'],b['after_named'],c['after_named'])==(1,1,17)
    assert (a['relaxed_named'],b['relaxed_named'],c['relaxed_named'])==(105,129,681)
    assert len(a['prior_codes'])==2 and a['prior_codes']==b['prior_codes']
    assert set(a['post_codes']).isdisjoint(b['post_codes'])
    common=len(set(a['relaxed_codes']) & set(b['relaxed_codes']))
    assert common>0
    reference=[]
    for marker in (2,5):
        h=preparation(marker,False)
        out,R=apply(h,(8,9),list(h),tuple(range(10)))
        e,=infer(out,4)
        reference.append(canonical(e,out))
    assert reference[0]==reference[1]
    return dict(arms=cases,original_13_site_post_codes=reference,common_cap5_shapes=common)

if __name__=="__main__":
    print(json.dumps(test(),sort_keys=True))
