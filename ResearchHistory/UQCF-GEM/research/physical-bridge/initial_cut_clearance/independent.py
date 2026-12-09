"""Independent physical-row model, exhaustive presentation calculation, and edit menus."""
from collections import Counter
from functools import cache
from hashlib import sha256
from itertools import combinations, permutations, product
import json
from pathlib import Path
from fixtures import OLD, NEW, RANK18, RANK27, ROWS18, ROWS27, new_sample, old_sample, family, run_chunks

HERE=Path(__file__).resolve().parent


@cache
def cover(masks):
    for count in range(1,5):
        for labels in combinations(range(4),count):
            hit=sum(1<<z for z in labels)
            if all(hit & m for m in masks): return count
    raise AssertionError('empty child')


def mask(s):
    return sum(1<<z for z in s)


@cache
def targets(pal,widths,r):
    return next(row for row in product(*(combinations(pal,w) for w in widths))
                if cover(tuple(mask(s) for s in row))==r)


def model(kids,ranks,initial,pal,mode):
    size=len(initial); old=size==18; src=9 if old else 16
    rows=[set(s) for s in initial]
    if mode=='vacant': rows[src].remove(2)
    def snapshot(): return tuple(map(mask,rows))
    code=[];history=[snapshot()];marks={};visits=0
    def edit(site,z,add):
        assert (z not in rows[site])==add
        if add: rows[site].add(z)
        else: rows[site].remove(z)
        code.append(2*(size*z+site)+add)
        history.append(snapshot())
    @cache
    def region(v):
        return (v,*(w for child in kids.get(v,()) for w in region(child)))
    @cache
    def width(v):
        if v not in kids: return 1
        ws=[width(c) for c in kids[v]]
        if len(ws)==4: return (3 if old else 4) if v==0 else max(ws)
        if ranks[v]==1: return max(ws)
        if ranks[v]==len(ws): return sum(ws)
        return max(max(ws),(sum(ws)+1)//2)
    def copy_role(sites,x,y):
        assert all(y not in rows[v] for v in sites)
        occupied=[v for v in sites if x in rows[v]]
        for v in occupied: edit(v,y,True)
        for v in reversed(occupied): edit(v,x,False)
    def visit(v,palette):
        nonlocal visits
        if v not in kids: return
        cs=kids[v]; ordered=tuple(z for z in palette if z in rows[v])
        if len(cs)==4:
            number=0
            if v==3:
                visits+=1;number=visits
            for c in cs: visit(c,ordered)
            target=targets(ordered,tuple(width(c) for c in cs),ranks[v])
            for c in cs:
                for z in ordered:
                    if z not in rows[c]: edit(c,z,True)
            for c,keep in zip(cs,target):
                for z in ordered:
                    if z in keep: continue
                    interior=region(c)[1:]
                    used=set.union(set(),*(rows[i] for i in interior))
                    if v==3 and c==src:
                        marks[number]=dict(frame=len(code),out=z,used=sorted(used),
                            spare=next(j for j in ordered if j in rows[c] and j not in used) if z in used else None)
                    if z in used:
                        spare=next(j for j in ordered if j in rows[c] and j not in used)
                        copy_role(interior,z,spare)
                    if v==3 and c==src and number==1:
                        marks['cut']=(len(code),z)
                        if mode=='held' and z==2: continue
                    edit(c,z,False)
            for c in cs: visit(c,ordered)
            return
        if ranks[v]==1: # Only the old binary source has this ordinary branch.
            for c in cs:
                for z in ordered:
                    if z not in rows[c]: edit(c,z,True)
            for c in cs:
                for z in ordered[1:]: edit(c,z,False)
            return
        if len(cs)==3 and ranks[v]==2:
            pair=next(pair for pair in combinations(cs,2) if rows[pair[0]]&rows[pair[1]])
            anchor=next(z for z in ordered if all(z in rows[c] for c in pair))
            marks.setdefault('anchor',(len(code),pair,anchor))
            for c,y in zip(cs,(ordered[0],ordered[1],ordered[0])):
                x,=rows[c]
                if x!=y: copy_role((c,),x,y)
            return
        slots=[]
        for c in cs:
            incoming=[z for z in ordered if z in rows[c]]
            visit(c,incoming)
            for z in incoming[width(c):]: edit(c,z,False)
            slots.extend((c,z) for z in incoming[:width(c)])
        def move(i,y):
            c,x=slots[i]
            copy_role(region(c),x,y)
            slots[i]=(c,y)
        def cross(i,j):
            x,y=slots[i][1],slots[j][1]
            move(i,y);move(j,x)
        for i,z in enumerate(ordered[:len(slots)]):
            if slots[i][1]==z: continue
            other=next((j for j,(_,x) in enumerate(slots) if x==z),None)
            if other is None: move(i,z)
            elif slots[i][0]!=slots[other][0]: cross(i,other)
            else:
                pivot=next(j for j,(c,_) in enumerate(slots) if c!=slots[i][0])
                cross(i,pivot);cross(other,pivot);cross(i,pivot)
    visit(0,pal)
    peak=max(sum(abs(cover(tuple(s[c] for c in cs))-ranks[v]) for v,cs in kids.items()) for s in history)
    return bytes(code),peak,history,marks


def classification(kids,pal,m):
    g=m[2]
    if g['out'] not in g['used']: return 'skipped'
    if g['spare'] not in (0,1): return 'incoming_initially_absent'
    cut,label=m['cut']
    assert label==g['spare']
    return 'pre_same_label' if cut<m['anchor'][0] else 'post_same_label'


def formula(h,pal):
    a,b,c=pal; A={0,1}; later=h.index(3)>max(h.index(1),h.index(2))
    if later and {a,b}==A:
        return 'pre_same_label' if h.index(3)<h.index(12) else 'post_same_label'
    if not later and a not in A: return 'incoming_initially_absent'
    return 'skipped'


def exact(s):
    return all(s) and all((s[c]&s[v])==s[c] for v,cs in NEW.items() for c in cs) and all(
        cover(tuple(s[c] for c in cs))==RANK27[v] for v,cs in NEW.items())


def menu(s):
    moves=[]
    for site,z in product(range(1,len(s)),range(4)):
        after=list(s);after[site]^=1<<z
        if exact(after): moves.append([site,z,not bool(s[site]&(1<<z))])
    return moves


def complete_chunk(horder):
    digest=sha256();out=Counter()
    for kids,pal in family(horder):
        code,peak,_,m=model(kids,RANK18,ROWS18,pal,'stock')
        cls=classification(kids,pal,m)
        assert cls==formula(horder,pal)
        out[cls]+=1
        digest.update(len(code).to_bytes(2,'big')+code+bytes([peak]))
    return digest.hexdigest(),out


def first_graph(doc):
    h=sha256();test=Counter()
    for kids,pal in old_sample():
        code,peak,_,m=model(kids,RANK18,ROWS18,pal,'stock')
        cls=classification(kids,pal,m)
        assert cls==formula(kids[0],pal)
        h.update(len(code).to_bytes(2,'big')+code+bytes([peak]))
        test[cls]+=1
    assert h.hexdigest()==doc['old_digest'] and sum(test.values())==doc['old_runs']==1295
    all_counts=Counter()
    for horder,pal in product(permutations(OLD[0]),permutations(range(3))):
        # Count all 24*2*2*2*6 independent presentations within H's children.
        all_counts[formula(horder,pal)]+=1152
    chunks=run_chunks(complete_chunk)
    assert [digest for digest,counts in chunks]==doc['chunk_digests']
    actual=sum((counts for digest,counts in chunks),Counter())
    assert sum(actual.values())==doc['exhaustive_runs'] and actual==all_counts
    return dict(initial_sample=test,full_space=all_counts,exhaustive_verified=sum(actual.values()))


def new_graph(doc):
    digest=sha256();counts=Counter();focals={};outcomes=Counter()
    for kids,pal in new_sample():
        elig=[z for z in pal if z!=3][-1]==2
        result={}
        modes=['stock']+(['held'] if elig else [])+['vacant']
        for mode in modes:
            code,peak,h,m=model(kids,RANK27,ROWS27,pal,mode)
            digest.update(mode.encode()+len(code).to_bytes(2,'big')+code+bytes([peak]))
            result[mode]=(code,h,m)
        code,h,m=result['stock']
        counts['presentations']+=1
        if not elig: continue
        assert m['cut'][1]==2 and m['cut'][0]<m['anchor'][0]
        counts['eligible']+=1
        first=(code[0]==2*(27*2+16))
        counts['cut_first']+=first
        kc,kh,km=result['held'];vcode,vh,vm=result['vacant']
        assert h[-1]==kh[-1]==vh[-1]
        g=m[2];kg=km[2]
        a,b=h[g['frame']],kh[kg['frame']]
        different=[i for i,(x,y) in enumerate(zip(a,b)) if x!=y]
        factual=(g['out'] in g['used']);held=(kg['out'] in kg['used'])
        assert g['out']==kg['out']
        switch=bool(different) and set(different)<={17,18} and factual!=held
        if switch: assert len(different)==1
        counts['one_tip_switch']+=switch
        counts['cut_first_and_switch']+=switch and first
        if switch: outcomes[str(different[0])]+=1
        if pal==(0,1,2,3) and kids[0]==NEW[0]:
            x=str(kids[16][0])
            assert all(c.hex()==doc['focal'][x][k] for k,(c,_,_) in result.items())
            assert vh[vm['cut'][0]+1:]==h[m['cut'][0]+1:]
            assert exact(a) and exact(b)
            moves=menu(h[0])
            assert [r for r in moves if not r[2]]==[[16,2,False]]
            assert exact(h[m['cut'][0]]) and exact(h[m['cut'][0]+1])
            focals[x]=dict(first=first,cut=m['cut'][0]+1,anchors=[m['anchor'],km['anchor']],
                       different=different,match_guard=[g,kg],source_masks=[a[16],b[16]],
                       receiver_masks=[[a[17],a[18]],[b[17],b[18]]],
                       lengths=[len(code),len(kc),len(vcode)],initial_menu=moves)
    assert digest.hexdigest()==doc['new_digest'] and counts['eligible']==doc['omissions']
    assert counts['presentations']==doc['presentations']
    return dict(counts=counts,receivers=outcomes,focal=focals)


def activation(doc):
    labels={0:1,1:3,2:2,3:0}
    sites=list(range(27))
    for middle,last in [(6,7),(10,11),(14,15)]:
        sites[middle],sites[last]=last,middle
    for parent,children in NEW.items():
        assert {sites[c] for c in children}==set(NEW[sites[parent]]) and RANK27[parent]==RANK27[sites[parent]]
    assert all(sites[w]==w for w in (16,17,18)) and labels[2]==2

    changed=[set(r) for r in ROWS27]
    for w in range(19,27):
        changed[w]={z for z,j in labels.items() if j in ROWS27[w]}
    def transport(frame):
        out=[0]*len(frame)
        for w,bits in enumerate(frame):
            out[sites[w]]=sum(1<<j for z,j in labels.items() if bits&(1<<z))
        return tuple(out)
    summary={}
    for name,input_rows in [('original',ROWS27),('changed',changed)]:
        raw,pk,h,m=model(NEW,RANK27,input_rows,(0,1,2,3),'stock')
        ctrl,cp,other,km=model(NEW,RANK27,input_rows,(0,1,2,3),'held')
        gi=m[2]['frame'];ki=km[2]['frame']
        assert raw[0]==2*(27*2+16) and raw[gi]==2*(27*2+18)+1
        assert h[-1]==other[-1] and [i for i,(x,y) in enumerate(zip(h[gi],other[ki])) if x!=y]==[18]
        before,after=menu(h[0]),menu(h[gi])
        assert [r for r in before if not r[2]]==[r for r in after if not r[2]]==[[16,2,False]]
        alternative=list(h[gi]);alternative[16]^=1<<2
        assert exact(alternative) and alternative[16].bit_count()==2
        assert alternative[17:19]==list(h[gi][17:19]) and [x.bit_count() for x in alternative[17:19]]==[1,1]
        diff=[j for j,(a,b) in enumerate(zip(transport(h[0]),h[gi])) if a!=b]
        if name=='changed':
            assert not diff
            assert sorted([sites[w],labels[z],sign] for w,z,sign in before)==sorted(after)
            assert doc['changed_branch']==dict(stock=raw.hex(),held=ctrl.hex(),peaks=[pk,cp])
        else:
            assert diff and all(j>=19 for j in diff)
        summary[name]=dict(guards=[gi,ki],anchor=m['anchor'],mismatch=diff,steps=[len(raw),len(ctrl)],
                           exact_additions=[len(before)-1,len(after)-1],only_deletion=[16,2],
                           alternative=list(alternative[16:19]))
    return summary


if __name__=='__main__':
    doc=json.loads(Path(HERE/'paths.json').read_bytes())
    result=dict(original=first_graph(doc),new=new_graph(doc),activation=activation(doc))
    # Reject a missing physical edit, a swapped locus, and a false full-domain count.
    def require_focal(word,affected,domain):
        correct=result['new']['focal']['17']
        assert word==model(NEW,RANK27,ROWS27,(0,1,2,3),'stock')[0].hex()
        assert affected==correct['different'] and domain==sum(result['original']['full_space'].values())
    good=doc['focal']['17']['stock']
    require_focal(good,[18],165888)
    for w,t,n in [(good[2:],[18],165888),(good,[17],165888),(good,[18],165887)]:
        try: require_focal(w,t,n)
        except AssertionError: continue
        raise AssertionError('invalid evidence accepted')
    result['rejected_controls']=3
    print(json.dumps(result,sort_keys=True,separators=(',',':')))
