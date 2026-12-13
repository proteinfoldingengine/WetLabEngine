"""Direct physical-set evolution and comparisons; no imports from the historical worker."""
from collections import Counter,defaultdict
from hashlib import sha256
from itertools import combinations,permutations,product
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
LABELS=(0,1,2)
def packed(v): return json.dumps(v,separators=(',',':')).encode()
def mask(row): return sum(1<<z for z in row)
def rank(rows):
    return next(i for i in range(1,len(rows)+1) for cs in combinations(set.union(*rows),i)
                if all(row.intersection(cs) for row in rows))


def reconstruct(initial,order,pal):
    target=[-1]*4
    for i,z in zip(order,(pal[0],pal[0],pal[1],pal[2])): target[i]=z
    rows=[{z} for z in initial];edits=[];frames=[tuple(map(mask,rows))]
    def edit(w,x,add):
        assert (x not in rows[w])==add
        if add: rows[w].add(x)
        else: rows[w].remove(x)
        assert all(rows) and rank(rows) in (2,3)
        edits.append(2*(10*x+2+w)+int(add))
        frames.append(tuple(map(mask,rows)))
    last={x:next(i for i in order if initial[i]!=x) for x in pal}
    goal={x:next(i for i in order if target[i]!=x) for x in pal}
    for w in order:
        for x in pal:
            if x not in rows[w] and w!=last[x]: edit(w,x,True)
    events=[]
    while last!=goal:
        x=next(z for z in pal if last[z]!=goal[z])
        s,r=goal[x],last[x]
        assert len(rows[s])>1   # No temporary bin is needed in this leaf family.
        assert [i for i in range(4) if x not in rows[i]]==[r]
        active=sum(last[z]!=goal[z] for z in pal)
        legal=[]
        for d in range(4):
            if d==r or len(rows[d])==1: continue
            candidate=[a.copy() for a in rows];candidate[d].remove(x)
            assert rank(candidate) in (2,3)
            candidate[r].add(x)
            assert rank(candidate) in (2,3)
            legal.append(d)
        assert s in legal and len(legal)>=2
        edit(s,x,False);cut=len(edits)
        assert {i for i in range(4) if x not in rows[i]}=={s,r}
        edit(r,x,True);last[x]=s
        events.append([cut,x,s,r,int(initial[s]==x),legal,active])
    for w in order:
        for x in pal:
            if x!=target[w] and x in rows[w]: edit(w,x,False)
    assert [next(iter(row)) for row in rows]==target and rank(rows)==3
    return bytes(edits),frames,events,tuple(target)


def check_two(initial,s,x,omit):
    # Keep the two other peers positive, S fixed and the omitted peer x-free.
    rows=[{z} for z in initial];letters=[]
    if x==initial[omit]:
        y=min(set(LABELS)-{x})
        letters=[(omit,y,1),(omit,x,0)]
    letters += [(i,x,1) for i in range(4) if i not in (s,omit) and initial[i]!=x]
    out=[]
    for i,z,add in letters:
        if add: rows[i].add(z)
        else: rows[i].remove(z)
        assert rows[s]=={x} and all(rows) and 2<=rank(rows)<=3
        out.append(2*(10*z+2+i)+add)
    assert [i for i in range(4) if x not in rows[i]]==[omit]
    return bytes(out).hex()


def peer_run(doc):
    counts=Counter();hist=sha256();prefixes={};symmetric=0
    # Projection keys. A collision requires different actual next receiving sites.
    names=('half','initial','endpoint','start_end','presentation','start_end_palette','start_and_order')
    tables={n:{} for n in names};mid_witness=None
    for initial,order,pal in product(product(LABELS,repeat=4),permutations(range(4)),permutations(LABELS)):
        if len(set(initial))!=3: continue
        edits,states,events,end=reconstruct(initial,order,pal)
        peak=max(3-rank([{z for z in LABELS if m&(1<<z)} for m in frame]) for frame in states)
        hist.update(bytes([len(edits),peak])+edits+packed(events)+b'\n')
        counts['pairs']+=1
        counts['pairs_with_transfer']+=bool(events)
        counts['pairs_with_initially_held']+=any(e[4] for e in events)
        for cut,x,s,r,held,legal,n in events:
            counts['transfers']+=1;counts['initially_held']+=held
            counts['one_unsettled']+=n==1;counts['initially_held_one_unsettled']+=held and n==1
            counts['sources_'+str(len(legal))]+=1
            if held:
                for omit in range(4):
                    if omit!=s:
                        key=(initial,s,x,omit)
                        if key not in prefixes: prefixes[key]=check_two(*key)
            half=states[cut]
            assert [i for i in range(4) if not (states[cut-1][i] & 1<<x)]==[r]
            assert [i for i in range(4) if not (states[cut+1][i] & 1<<x)]==[s]
            symmetric+=half[s]==half[r]
            witness=dict(initial=initial,order=order,pal=pal,cut=cut,old=r,new=s,edits=edits.hex(),target=end)
            extra=((),initial,end,(initial,end),(order,pal),(initial,end,pal),(initial,order))
            for name,ex in zip(names,extra):
                tables[name].setdefault((half,x,ex),{}).setdefault(r,witness)
            if (initial,order,pal)==((0,1,0,2),(0,1,2,3),LABELS):
                assert len(events)==1 and s==2 and r==1 and x==0 and n==1
                assert half[s]==half[r]==6
                mid_witness=dict(initial=initial,source=s,recipient=r,label=x,
                                 pre=states[cut-1],half=half,post=states[cut+1],cut=cut)
        if initial==(0,1,0,2) and pal==LABELS and str(order) in doc['midpoint']:
            assert dict(edits=edits.hex(),events=events)==doc['midpoint'][str(order)]
    focal=bytes.fromhex(doc['midpoint'][str((0,1,2,3))]['edits']);alt=bytes.fromhex(doc['per_site_splice'])
    for site in range(10): assert bytes(e for e in focal if e//2%10==site)==bytes(e for e in alt if e//2%10==site)
    for seq,source_bit in ((focal,False),(alt,True)):
        start=[{z} for z in (0,1,0,2)]
        for i,e in enumerate(seq,1):
            z,site=divmod(e//2,10);row=start[site-2]
            assert (z not in row)==bool(e%2)
            if e%2: row.add(z)
            else: row.remove(z)
            assert 2<=rank(start)<=3
            if i==7: assert 0 in start[1] and (0 in start[2])==source_bit
        assert start==[{0},{0},{1},{2}]
    assert mid_witness and dict(counts)==doc['counts'] and hist.hexdigest()==doc['digest']
    rows=[[list(key[0]),*key[1:],v] for key,v in sorted(prefixes.items())]
    assert sha256(packed(rows)).hexdigest()==doc['prefix_digest'] and len(rows)==doc['distinct_two_peer_tests']
    examples={};nums={}
    for name,t in tables.items():
        mixed=[(key,val) for key,val in t.items() if len(val)>1]
        nums[name]=dict(groups=len(t),mixed=len(mixed))
        if mixed:
            (half,x,_),v=mixed[0]
            examples[name]=dict(half=half,x=x,pair=list(v.values())[:2])
    return dict(counts=counts,symmetric=symmetric,two_peer_distinct=len(rows),two_peer_instances=3*counts['initially_held'],
                midpoint=mid_witness,collisions=nums,examples=examples)


def dot_run(doc):
    raw=doc['start'];edits=bytes.fromhex(doc['edits'])
    kids={0:(1,14,17,21),1:(2,5,8,11),2:(3,4),5:(6,7),8:(9,10),11:(12,13),14:(15,16),17:(18,19,20)}
    goals={w:(3 if w==0 else 2) for w in kids}
    def decode(code,admit=True):
        state=raw.copy();path=[state.copy()];defects=[]
        for e in code:
            z,i=divmod(e//2,22);assert bool(state[z]&(1<<i))!=bool(e%2)
            state[z]^=1<<i;path.append(state.copy())
            rows=[{j for j in range(5) if state[j]&(1<<v)} for v in range(22)]
            assert all(rows) and rows[0]==set(range(5)) and all(rows[c]<=rows[w] for w,cs in kids.items() for c in cs)
            prof={w:rank([rows[c] for c in cs]) for w,cs in kids.items()}
            defects.append(sum(abs(prof[w]-goals[w]) for w in kids))
        assert state==doc['end'] and defects[-1]==0
        if admit: assert max(defects)==1
        return path,defects
    path,cost=decode(edits)
    assert len(edits)==105 and doc['anchor']==[17,0,[18,19]]
    assert all(path[14][2]&(1<<w) for w in (2,5,11,15,16))
    assert not path[14][2]&(1<<8)
    # Source root is hidden. Every hypothetical row containing 2 makes U rank 1.
    for m in range(32):
        if not (m&4):continue
        rows=[{j for j in range(5) if path[14][j]&(1<<w)} for w in range(22)]
        rows[8]={j for j in range(5) if m & 1<<j}
        assert rank([rows[c] for c in kids[1]])==rank([rows[c] for c in kids[14]])==1
    delayed=edits[:11]+edits[12:13]+edits[11:12]+edits[13:]
    decode(delayed)
    swap=edits[:11]+edits[12:13]+edits[17:21]+edits[11:12]+edits[13:17]+edits[21:]
    swapped,_=decode(swap)
    _,reject=decode(edits[:11]+edits[12:17]+edits[11:12]+edits[17:],False)
    for w in range(22):
        if w!=8:assert [e for e in edits if e//2%22==w]==[e for e in swap if e//2%22==w]
    assert sha256(packed(path)).hexdigest()==doc['hash'] and sha256(packed(swapped)).hexdigest()==doc['swapped_hash']
    assert doc['reused_owner']==[[1,17,47,48],[14,1,55,56]]
    for donor,recipient,cut,fill in doc['reused_owner']:
        roots=(1,14,17,21)
        assert [w for w in roots if not path[cut-1][2]&(1<<w)]==[recipient]
        assert {w for w in roots if not path[cut][2]&(1<<w)}=={recipient,donor}
        assert [w for w in roots if not path[fill][2]&(1<<w)]==[donor]
    return dict(over_budget_indices=[i+1 for i,c in enumerate(reject) if c>1],source_variants=16,
                positive_peers=[2,5,11,15,16],swapped_same_site_words=True)


if __name__=='__main__':
    doc=json.loads((HERE/'paths.json').read_bytes())
    out=dict(cover=peer_run(doc),dot=dot_run(doc['dot']))
    # Reject a wrong recipient, an erased cut, and a count from the other cohort.
    good=out['cover']['midpoint']
    def verify(r,cut,n):
        assert r==good['recipient'] and cut==good['cut'] and n==doc['counts']['initially_held']
    verify(good['recipient'],good['cut'],5184)
    for params in ((good['source'],good['cut'],5184),(good['recipient'],0,5184),(good['recipient'],good['cut'],8352)):
        try:verify(*params)
        except AssertionError:continue
        raise AssertionError('corrupted receipt accepted')
    out['rejected_controls']=3
    print(json.dumps(out,sort_keys=True,separators=(',',':')))
