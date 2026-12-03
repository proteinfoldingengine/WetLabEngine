"""Decode P1 origin maps using local edge constraints and audit historical native losses."""
from collections import Counter
from hashlib import sha1
from importlib.util import module_from_spec, spec_from_file_location
from itertools import permutations, product
import json
from pathlib import Path
import sys

REPO=Path(sys.argv[1]).resolve()
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'clearance_order_and_custody'))
from grade import ledger

def original(name,file,digest):
    b=file.read_bytes()
    assert sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==digest
    spec=spec_from_file_location(name,file)
    module=module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

BASE=REPO/'ResearchHistory/UQCF-GEM/demos/v16.26-consistency-increment-law'
engine=original('old_atomic',BASE/'engine.py','c10ac57f988a439144e21898bd2b33ece0838a9b')
verify=original('old_atomic_verifier',BASE/'verify.py','91cd1e507e955683e744fbdbb0745cac19d66cb3')
NAMES=('R','A','B','U','V','S','T','J','K','X','Y')
R,A,B,U,V,S,T,J,K,X,Y=range(len(NAMES))
LABELS=('x','y','t','r')
N=len(NAMES)
INITIAL=('xytr','xyt','xyt','xyt','xt','xy','xy','xt','xt','xy','xy')
WORD=((S,'y'),(T,'y'),(X,'y'),(J,'x'),(K,'x'),(Y,'x'),(U,'t'),(V,'t'))
PARENTS=((-1,R,R,A,B,A,B,A,B,U,U),(-1,R,R,B,A,A,B,A,B,U,U))


def history():
    rows=tuple(frozenset(row) for row in INITIAL)
    out=[rows]
    for v,z in WORD:
        rows=tuple(r-{z} if i==v else r for i,r in enumerate(rows))
        out.append(rows)
    return out


def children(p):
    return tuple(tuple(c for c in range(N) if p[c]==v) for v in range(N))


def views(rows):
    return [tuple(v for v in range(N) if z in rows[v]) for z in LABELS]


def ranks(p,rows):
    ys=views(rows)
    return tuple(engine.tau_at(p,ys,v) for v in range(N))


def mapped(p,start,end):
    # Exact for a monotone history: the final nearest retained original ancestor.
    table={}
    for v,row in enumerate(start):
        for z in row:
            u=v
            while z not in end[u]:
                u=p[u]
                assert u>=0
            table[v,z]=u
    return table


def identity_replay(p,h):
    fixed={(v,z):v for v,row in enumerate(h[0]) for z in row}
    events=ledger([[[LABELS.index(z) for z in LABELS if z in row] for row in f] for f in h],children(p))
    for v,code,sign,units in events:
        z=LABELS[code]
        assert sign=='-'
        for orig in units:
            assert fixed[orig,z]==v
            fixed[orig,z]=p[v]
    assert fixed==mapped(p,h[0],h[-1])
    return fixed


def is_tree(p):
    if any(p.count(v) not in (0,2,3,4) for v in range(N)):
        return False
    for i in range(1,N):
        seen=set()
        while i!=R:
            if i in seen or i<0:
                return False
            seen.add(i)
            i=p[i]
    return True


def compatible(h,pi):
    # Root is the unique full row here. Build all allowed parents without ordering children.
    fst,last=h[0],h[-1]
    assert [i for i,r in enumerate(last) if r==set(LABELS)]==[R]
    choices=[]
    for v in range(1,N):
        allowed=[]
        for u in range(N):
            if u==v or any(not rows[v]<=rows[u] for rows in h):
                continue
            ok=True
            for z in fst[v]:
                if pi[v,z]==v:
                    ok &= pi[u,z]==u
                else:
                    ok &= pi[u,z]==pi[v,z]
            if ok:
                allowed.append(u)
        choices.append(allowed)
    return [p for parents in product(*choices) if is_tree(p:=(-1,*parents))]


def anonymous(h,pi):
    counts=Counter((d,z) for (v,z),d in pi.items())
    current=h[-1]
    mobile=[[(v,z) for v,row in enumerate(h[0]) if z in row and z not in current[v]] for z in LABELS]
    targets=[]
    for z in LABELS:
        recipients=[d for d,row in enumerate(current) if z in row for _ in range(counts[d,z]-1)]
        targets.append(sorted(set(permutations(recipients))))
    fixed={(v,z):v for v,row in enumerate(current) for z in row}
    possible=[]
    for assignment in product(*targets):
        candidate=dict(fixed)
        for origins,owners in zip(mobile,assignment):
            candidate.update(zip(origins,owners))
        possible.extend(compatible(h,candidate))
    assert len(set(possible))==len(possible)
    return sorted(possible)


def independent(p,h):
    if any(not F[v]<=F[p[v]] for F in h for v in range(1,N)):
        return False
    return is_tree(p)


def by_fibers(h,pi):
    # Independent for this fixture: each two-unit fiber forces one immediate parent edge.
    p=[None]*N
    p[0]=-1
    for (v,z),d in pi.items():
        if v!=d:
            fiber=[i for (i,w),u in pi.items() if w==z and u==d]
            assert sorted(fiber)==sorted((d,v))
            assert p[v] in (None,d)
            p[v]=d
    open_sites=[i for i in range(1,N) if p[i] is None]
    out=[]
    for assign in product(range(N),repeat=len(open_sites)):
        q=p[:]
        for v,u in zip(open_sites,assign):
            q[v]=u
        if independent(q,h) and mapped(q,h[0],h[-1])==pi:
            out.append(tuple(q))
    return out


def menu(p,rows):
    ys=views(rows)
    ok=[]
    for v,row in enumerate(rows):
        for z in sorted(row):
            try:
                d=engine.atomic(p,ys,LABELS.index(z),v)
            except ValueError:
                continue
            verify.verify_atomic(d)
            ok.append((v,z,d))
    return ok


def study():
    h=history()
    maps=[identity_replay(p,h) for p in PARENTS]
    assert ranks(PARENTS[0],h[0])==ranks(PARENTS[1],h[0])
    common_ranks=[ranks(PARENTS[0],rows) for rows in h]
    assert common_ranks==[ranks(PARENTS[1],rows) for rows in h]
    masses=[Counter((d,z) for (_,z),d in pi.items()) for pi in maps]
    assert masses[0]==masses[1]
    diff=[(NAMES[v],z) for v,z in maps[0] if maps[0][v,z]!=maps[1][v,z]]
    assert sorted(diff)==[('U','t'),('V','t')]
    pool=anonymous(h,maps[0])
    rank_pool=[p for p in pool if [ranks(p,row) for row in h]==common_ranks]
    def summary(trees):
        counts=Counter()
        for p in trees:
            valid=menu(p,h[-1])
            assert len(valid)==1
            v,z,_=valid[0]
            # Origin-resolved test: the parent receiving t from V has the sole surplus y.
            assert (v,z)==(mapped(p,h[0],h[-1])[V,'t'],'y')
            counts[NAMES[v]]+=1
        return dict(trees=len(trees),loss_sources=dict(counts))
    out=[]
    for p,pi in zip(PARENTS,maps):
        # Historic independent receipts for each prepared primitive loss.
        for k,(v,z) in enumerate(WORD):
            e=engine.atomic(p,views(h[k]),LABELS.index(z),v)
            verify.verify_atomic(e)
            assert e['after']==list(map(list,views(h[k+1])))
        exact=compatible(h,pi)
        assert exact==by_fibers(h,pi)==[p]
        assert compatible([h[0],h[-1]],pi)==[p]
        v,z,e=menu(p,h[-1])[0]
        assert len(menu(p,h[-1]))==1
        assert (v,z)==(pi[V,'t'],'y')
        after=tuple(row-{z} if i==v else row for i,row in enumerate(h[-1]))
        assert not menu(p,after)
        unique=engine.factor(p,views(h[-1]),views(after))
        assert verify.verify_factor(unique) and unique['steps']==[e]
        rec=ledger([[[LABELS.index(w) for w in LABELS if w in row] for row in f] for f in h+[after]],children(p))[-1]
        assert len(rec[-1])==2 and p[v]==R and ranks(p,after)==common_ranks[-1]
        out.append(dict(parents={NAMES[i]:NAMES[p[i]] for i in range(1,N)},
                        displaced=[(NAMES[u],w,NAMES[d]) for (u,w),d in sorted(pi.items()) if u!=d],
                        only_loss=(NAMES[v],z),packet=[NAMES[i] for i in rec[-1]],destination=NAMES[p[v]],
                        receipt=e))
    return dict(order=NAMES,labels=LABELS,initial=INITIAL,word=[(NAMES[v],z) for v,z in WORD],
                terminal=[''.join(z for z in LABELS if z in row) for row in h[-1]],
                ranks_by_frame=common_ranks,checkpoint_counts=[[masses[0][v,z] for z in LABELS] for v in range(N)],
                differences=diff,anonymous=summary(pool),anonymous_with_named_ranks=summary(rank_pool),arms=out)


if __name__=='__main__':
    print(json.dumps(study(),indent=2,sort_keys=True))
