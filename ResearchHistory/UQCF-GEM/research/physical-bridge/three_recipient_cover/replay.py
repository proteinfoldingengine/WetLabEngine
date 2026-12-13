"""Unmodified stock calls; local experiments with the actual inherited guards."""
from collections import Counter
from hashlib import sha256
from itertools import combinations, permutations, product
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
DEMOS=HERE.parents[2]/'demos'
if not DEMOS.is_dir(): DEMOS=HERE.parent/'demos'
sys.path.insert(0,str(DEMOS/'v16.53-four-child-boundary'))
import producer as p
import verifier as v
import cover

L=(); B=(L,L); T=(L,L,L); Q=(L,L,L,L)


def raw(rows,labels):
    return [sum(1<<i for i,row in enumerate(rows) if x in row) for x in labels]


def codes(path,sites,palette):
    out=[]
    for a,b in zip(path,path[1:]):
        [(j,d)]=[(i,x^y) for i,(x,y) in enumerate(zip(a,b)) if x!=y]
        assert d.bit_count()==1
        out.append(2*(len(sites)*palette[j]+sites[d.bit_length()-1])+bool(b[j]&d))
    return bytes(out)


def seeded(start,edits,n):
    path=[start.copy()]
    for e in edits:
        z,site=divmod(e//2,n);bit=1<<site
        row=path[-1].copy();assert bool(row[z]&bit)!=bool(e%2)
        row[z]^=bit;path.append(row)
    return path


def dot():
    tree=((B,B,B,B),B,T,L);ranks=[3,2,2,2,2,2,2,2];k=5
    rows=['01234','123','12','1','2','13','1','3','123','1','3','23','2','3','23','3','2','01','0','0','1','4']
    start=raw([set(map(int,s)) for s in rows],range(k))
    factual=p.normalize(start,tree,k,ranks);end=v.model(tree,ranks,k)[2]
    def check(path): return v.path_check(tree,k,ranks,path,start,end)
    assert check(factual)==1
    seq=codes(factual,list(range(22)),list(range(k)))
    assert seq[11]==2*(22*2+8)
    delayed=seq[:11]+seq[12:13]+seq[11:12]+seq[13:]
    swapped=seq[:11]+seq[12:13]+seq[17:21]+seq[11:12]+seq[13:17]+seq[21:]
    assert check(seeded(start,delayed,22))==check(seeded(start,swapped,22))==1
    bad=seq[:11]+seq[12:17]+seq[11:12]+seq[17:]
    try: check(seeded(start,bad,22))
    except v.InterfaceNotPreserved as exc: assert 'excursion' in str(exc)
    else: raise AssertionError('over-budget delay accepted')
    def hash_path(path):return sha256(json.dumps(path,separators=(',',':')).encode()).hexdigest()
    # Rebuild all first-pass boundaries from separate ordinary child calls.
    ch=p.layout(tree);prefix=[start];reads=[]
    for i,c in enumerate(ch[0]):
        curr=prefix[-1];idx=p.vertices(ch,c);labs=[j for j in range(k) if curr[j]&(1<<c)]
        q=[p.data(tree,ranks)[1][w] for w in idx if ch[w]]
        local=[sum(1<<j for j,w in enumerate(idx) if curr[x]&(1<<w)) for x in labs]
        trace=[];chunk=p.normalize(local,tree[i],len(labs),q,trace=trace)
        if i==2:
            event=next(e for e in trace if e['kind']=='anchor')
            reads=[len(prefix)-1,labs[event['label']],[ch[c][j] for j in event['pair']]]
        for state in chunk[1:]:
            out=curr.copy()
            for z,m in zip(labs,state):
                for j,w in enumerate(idx):
                    if m&(1<<j):out[z]|=1<<w
                    else:out[z]&=~(1<<w)
            prefix.append(out)
    assert factual[:len(prefix)]==prefix and reads==[17,0,[18,19]]
    assert all(bytes(e for e in seq if (e//2)%22==w)==bytes(e for e in swapped if (e//2)%22==w)
               for w in range(22) if w!=8)
    # Post-registration cross-check on the same 22-site path: a rewritten
    # owner entry is read by a second transfer of the very same label.
    H=(1,14,17,21);P=set(range(k));widths=(3,2,2,1)
    rootrows=[{z for z in P if start[z]&(1<<c)} for c in H]
    target=p.palettes(list(range(k)),widths,3)
    cb=[P-row for row in rootrows];ce=[P-set(row) for row in target]
    plan=cover.reconfigure(cb,ce,[k-w for w in widths],range(k))
    indices=[i for i,e in enumerate(seq,1) if e//2%22 in H]
    assert len(indices)==len(plan)-1
    for i,zz in zip([0]+indices,plan):
        assert all({z for z in P if factual[i][z]&(1<<c)}==P-row for c,row in zip(H,zz))
    matches=[]
    for j in range(sum(map(len,cb))-k,len(plan)-1-(sum(map(len,ce))-k),2):
        a,b,c=plan[j:j+3]
        [(source,x)]=[(i,z) for i in range(4) for z in b[i]-a[i]]
        [(recipient,y)]=[(i,z) for i in range(4) for z in b[i]-c[i]]
        assert x==y
        if x==2:matches.append([H[source],H[recipient],indices[j],indices[j+1]])
    assert matches==[[1,17,47,48],[14,1,55,56]]
    return dict(edits=seq.hex(),anchor=reads,hash=hash_path(factual),swapped_hash=hash_path(seeded(start,swapped,22)),
                start=start,end=end,steps=len(seq),reused_owner=matches)


def outer(initial,order,pal,reverse):
    qsites=[1,*[2+i for i in order]];tsites=[6,7,8,9]
    tree=(T,Q) if reverse else (Q,T)
    ranks=[2,2,3] if reverse else [2,3,2]
    sites=[0,*(tsites+qsites if reverse else qsites+tsites)]
    palette=tuple((3,4))+pal if reverse else pal+(3,4)
    rows=[range(5),range(3),*[(x,) for x in initial],(3,4),(3,),(4,),(3,)]
    start=raw([rows[w] for w in sites],palette)
    path=p.normalize(start,tree,5,ranks)
    peak=v.path_check(tree,5,ranks,path,start,v.model(tree,ranks,5)[2])
    return codes(path,sites,palette),peak


def cover_probe():
    src=Path(cover.__file__).read_text()
    old='old=owners[x];edit(j,x,True);edit(old,x,False);owners[x]=j'
    assert src.count(old)==1
    # Isolated omission control. The ordinary remove guard is unchanged.
    ns={}
    exec(compile(src.replace(old,'''old=owners[x]
        if len(SEEN)!=SKIP:edit(j,x,True)
        SEEN.append((x,old,j))
        edit(old,x,False);owners[x]=j'''),'<cover-control>','exec'),ns)
    return ns


def local(initial,order,pal,ns):
    P=set(range(3));roots=[{pal.index(initial[j])} for j in order]
    target=[{0},{0},{1},{2}]
    start=[P-A for A in roots];end=[P-A for A in target]
    comp=cover.reconfigure(start,end,[2]*4,range(3))
    rp=[[P-set(a) for a in frame] for frame in comp]
    attempt=p.lift_root_path(raw([P,*roots],range(3)),Q,[3],rp,range(3),[])
    # With leaf children each abstract step lifts to exactly one physical edit.
    actual=[]
    for old,new in zip(rp,rp[1:]):
        [(i,x)]=[(i,x) for i in range(4) for x in old[i]^new[i]]
        actual.append(2*(10*pal[x]+2+order[i])+int(x in new[i]))
    assert attempt==[raw([P,*r],range(3)) for r in rp]
    # Between the prelude and final completion, physical transfers are -x,+x.
    pre=sum(map(len,start))-3;last=len(rp)-1-(sum(map(len,end))-3)
    total=0;stats=Counter();events=[]
    for j in range(pre,last,2):
        a,b,c=rp[j:j+3]
        [(s,x)]=[(i,z) for i in range(4) for z in a[i]-b[i]]
        [(r,y)]=[(i,z) for i in range(4) for z in c[i]-b[i]]
        assert x==y and s!=r and [i for i,row in enumerate(a) if x not in row]==[r]
        assert [i for i,row in enumerate(c) if x not in row]==[s]
        # Try the identical recipient addition with no source deletion.
        wrong=[set(z) for z in a];wrong[r].add(x)
        try:p.lift_root_path(attempt[j],Q,[3],[a,wrong],range(3),[])
        except p.ConstructionFailure as exc:
            assert 'unguarded root path' in str(exc) and exc.path[-1]==raw([P,*wrong],range(3))
        else:raise AssertionError('omitting source cut passed physical guard')
        ns.update(SEEN=[],SKIP=total)
        try:ns['reconfigure'](start,end,[2]*4,range(3))
        except ValueError as exc: assert str(exc)=='cover deletion' and ns['SEEN'][-1]==(x,r,s)
        else:raise AssertionError('omitting source cut passed complementary guard')
        # The half-state also admits undoing the cut at its new vacancy.
        assert p.lift_root_path(attempt[j],Q,[3],[a,b,a],range(3),[])[-1]==attempt[j]
        # Try every donor directly with the same inherited lift and recipient.
        sources=[]
        for d in range(4):
            if d==r:continue
            mid=[z.copy() for z in a];mid[d].remove(x)
            out=[z.copy() for z in mid];out[r].add(x)
            try:p.lift_root_path(attempt[j],Q,[3],[a,mid,out],range(3),[])
            except p.ConstructionFailure as exc:
                assert 'below minimum' in str(exc)
            else:sources.append(order[d])
        assert order[s] in sources
        owners=[next(i for i in range(4) if z not in a[i]) for z in range(3)]
        goals=[next(i for i in range(4) if z not in target[i]) for z in range(3)]
        held=initial[order[s]]==pal[x];unsettled=sum(i!=k for i,k in zip(owners,goals))
        events.append([j+1,pal[x],order[s],order[r],int(held),sorted(sources),unsettled])
        stats['transfers']+=1;stats['initially_held']+=held
        stats['one_unsettled']+=unsettled==1
        stats['initially_held_one_unsettled']+=held and unsettled==1
        stats['sources_'+str(len(sources))]+=1
        total+=1
    return bytes(actual),stats,events


def two_peer_prefix(initial,s,x,omit):
    rows=[{z} for z in initial]
    edits=[]
    def change(site,z,add):
        if add: rows[site].add(z)
        else: rows[site].remove(z)
        edits.append(2*(10*z+2+site)+int(add))
    if x in rows[omit]:
        spare=next(z for z in range(3) if z!=x)
        change(omit,spare,True);change(omit,x,False)
    for w in range(4):
        if w not in (s,omit) and x not in rows[w]: change(w,x,True)
    assert x in rows[s] and x not in rows[omit] and sum(x in a for a in rows)==3
    return bytes(edits)


def verify_prefix(initial,s,x,omit):
    prefix=two_peer_prefix(initial,s,x,omit)
    board=[range(5),range(3),*[(z,) for z in initial],(3,4),(3,),(4,),(3,)]
    tree=(Q,T);ranks=[2,3,2];start=raw(board,range(5))
    outward=seeded(start,prefix,10)
    assert all(state[x]&(1<<(2+s)) for state in outward)
    loop=prefix+bytes(e^1 for e in reversed(prefix))
    prod=p.normalize(start,tree,5,ranks)
    complete=seeded(start,loop,10)+prod[1:]
    assert v.path_check(tree,5,ranks,complete,start,v.model(tree,ranks,5)[2])<=1
    return prefix.hex()


def same_words(midpoint):
    factual=bytes.fromhex(midpoint[str((0,1,2,3))]['edits'])
    assert len(factual)==12 and factual[5]==8 and factual[10]==10
    alternate=factual[:5]+factual[10:11]+factual[6:9]+factual[5:6]+factual[9:10]+factual[11:]
    start=raw([range(5),range(3),(0,),(1,),(0,),(2,),(3,4),(3,),(4,),(3,)],range(5))
    tree=(Q,T);q=[2,3,2];end=v.model(tree,q,5)[2]
    a=seeded(start,factual,10);b=seeded(start,alternate,10)
    assert v.path_check(tree,5,q,b,start,end)==v.path_check(tree,5,q,a,start,end)==1
    assert all([e for e in factual if e//2%10==w]==[e for e in alternate if e//2%10==w] for w in range(10))
    assert a[7][0]&(1<<3) and b[7][0]&(1<<3) and not a[7][0]&(1<<4) and b[7][0]&(1<<4)
    assert not any(all(st[0]&(1<<w) for w in (2,3,5)) for st in b)
    return alternate.hex()


def main():
    ns=cover_probe();counts=Counter();h=sha256();first=None;prefixes={};midpoint={}
    for idx,order,pal in product(product(range(3),repeat=4),permutations(range(4)),permutations(range(3))):
        if len(set(idx))!=3:continue
        code,peak=outer(idx,order,pal,False)
        assert outer(idx,order,pal,True)==(code,peak)
        physical,stats,events=local(idx,order,pal,ns)
        assert code==physical
        h.update(bytes([len(code),peak])+code+json.dumps(events,separators=(',',':')).encode()+b'\n')
        for j,x,s,r,held,options,n in events:
            if not held: continue
            for omit in range(4):
                if omit==s: continue
                key=(idx,s,x,omit)
                if key not in prefixes: prefixes[key]=verify_prefix(*key)
        if idx==(0,1,0,2) and pal==(0,1,2) and order in [(0,1,2,3),(0,2,1,3)]:
            midpoint[str(order)]=dict(edits=code.hex(),events=events)
        counts.update(stats);counts['pairs']+=1
        counts['pairs_with_transfer']+=bool(events)
        counts['pairs_with_initially_held']+=any(e[4] for e in events)
        if first is None and any(e[4] for e in events):
            first=dict(initial=idx,order=order,palette=pal,edits=code.hex(),events=events)
    all_prefixes=[[list(key[0]),*key[1:],val] for key,val in sorted(prefixes.items())]
    prefix_hash=sha256(json.dumps(all_prefixes,separators=(',',':')).encode()).hexdigest()
    return dict(dot=dot(),counts=counts,digest=h.hexdigest(),witness=first,midpoint=midpoint,
                distinct_two_peer_tests=len(prefixes),prefix_digest=prefix_hash,per_site_splice=same_words(midpoint))


if __name__=='__main__': print(json.dumps(main(),sort_keys=True,separators=(',',':')))
