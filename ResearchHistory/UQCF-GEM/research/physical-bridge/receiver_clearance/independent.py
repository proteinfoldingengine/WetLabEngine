"""Physical support-set replay, native phase comparison and local exact-path count."""
from collections import Counter, deque
from itertools import combinations, permutations, product
import json
from hashlib import sha256
from pathlib import Path

HERE=Path(__file__).resolve().parent
BASE=[{0,1,2},{2},{2},{0,1},{0,1},{0},{1},{0},{0},{0},{0},{0},{0,1,2},{0,1},{0},{1},{0},{2}]
WIDTH={0:3,3:2,4:2,9:1,12:3,13:2}
RANK={0:2,3:1,4:2,9:1,12:2,13:2}


def cover(sets):
    return next(n for n in range(1,len(sets)+1) for group in combinations(set.union(*sets),n)
                if all(s.intersection(group) for s in sets))


def four(pal,widths,rank):
    return next(roots for roots in product(*(combinations(pal,w) for w in widths))
                if cover([set(root) for root in roots])==rank)


def recreate(pal,tips,heads,mode,initial=None):
    kids={0:([2,1] if heads else [1,2])+[3,12],3:[4,7,8,9],4:[5,6],
          9:([11,10] if tips else [10,11]),12:[13,17],13:[14,15,16]}
    rows=[s.copy() for s in (BASE if initial is None else initial)]
    if mode=='initially_present':
        rows[9].add(1)
    def snapshot():
        return tuple(sum(1<<z for z in s) for s in rows)
    codes=[];states=[snapshot()];marks={};calls=Counter()
    def edit(site,z,add):
        assert (z not in rows[site])==add
        if add: rows[site].add(z)
        else: rows[site].remove(z)
        codes.append(2*(18*z+site)+add)
        states.append(snapshot())
    def region(site):
        return [site]+[v for c in kids.get(site,[]) for v in region(c)]
    def recolor(sites,old,new):
        assert all(new not in rows[v] for v in sites)
        targets=[v for v in sites if old in rows[v]]
        for v in targets: edit(v,new,True)
        for v in reversed(targets): edit(v,old,False)
    def visit(v,order):
        if v not in kids: return
        pal_here=tuple(z for z in order if z in rows[v])
        cs=kids[v]
        calls[v]+=1
        visit_no=calls[v]
        if v in (0,3):
            for child in cs: visit(child,pal_here)
            targets=four(pal_here,[WIDTH.get(c,1) for c in cs],RANK[v])
            for c in cs:
                for z in pal_here:
                    if z not in rows[c]:
                        if v==3 and visit_no==1 and c==9 and z==1 and mode=='passive': continue
                        edit(c,z,True)
            for c,target in zip(cs,targets):
                for z in pal_here:
                    if z not in rows[c] or z in target: continue
                    interior=region(c)[1:]
                    used=set.union(set(),*(rows[w] for w in interior))
                    assert not interior or len(used)==WIDTH[c]
                    if v==3 and c==9:
                        marks['guard'+str(visit_no)]=dict(frame=len(codes),donor=z,used=sorted(used))
                    if z in used:
                        spare=next(j for j in pal_here if j in rows[c] and j not in used)
                        recolor(interior,z,spare)
                    if v==3 and visit_no==1 and c==9 and z==1:
                        marks['cut']=len(codes)
                        if mode=='kept': continue
                    if v==3 and c==9:
                        marks.setdefault('deletions'+str(visit_no),[]).append([z,len(codes)])
                    edit(c,z,False)
            for child in cs: visit(child,pal_here)
            return
        if v==9:  # The two immediate children are leaves of a rank-one parent.
            first=pal_here[0]
            for c in cs:
                for z in pal_here:
                    if z not in rows[c]: edit(c,z,True)
            for c in cs:
                for z in pal_here:
                    if z!=first: edit(c,z,False)
            return
        if v==13:
            pair=next((a,b) for a,b in combinations(cs,2) if rows[a]&rows[b])
            anc=next(z for z in pal_here if all(z in rows[i] for i in pair))
            marks.setdefault('anchor',dict(frame=len(codes),pair=pair,label=anc))
            for c,z in zip(cs,(pal_here[0],pal_here[1],pal_here[0])):
                (old,)=rows[c]
                if old!=z: recolor([c],old,z)
            return
        # Binary disjoint blocks (B and V). Each slot carries the physical
        # child and its role. A within-child exchange uses the other child.
        slots=[]
        for c in cs:
            child_palette=[z for z in pal_here if z in rows[c]]
            visit(c,child_palette)
            assert len(child_palette)==WIDTH.get(c,1)
            slots.extend((c,z) for z in child_palette)
        def move(i,new):
            child,old=slots[i]
            recolor(region(child),old,new)
            slots[i]=(child,new)
        def cross(i,j):
            left,right=slots[i][1],slots[j][1]
            move(i,right);move(j,left)
        for i,z in enumerate(pal_here[:len(slots)]):
            if slots[i][1]==z: continue
            others=[j for j,(_,label) in enumerate(slots) if label==z]
            if not others: move(i,z); continue
            j,=others
            if slots[i][0]!=slots[j][0]: cross(i,j);continue
            pivot=next(a for a,(owner,_) in enumerate(slots) if owner!=slots[i][0])
            cross(i,pivot);cross(j,pivot);cross(i,pivot)
    visit(0,pal)
    return bytes(codes),states,marks


def local(start):
    # Three masks in physical {1,2}; singleton siblings outside S force 1
    # at S to maintain the carrier's exact rank one.
    states=[(s,a,b) for s,a,b in product((2,4,6),repeat=3)
            if s&2 and (a&s)==a and (b&s)==b and a&b]
    goals=[r for r in states if all(k.bit_count()==1 for k in r)]
    assert goals==[(2,2,2)]
    dist={start:0};ways={start:1};queue=deque([start])
    while queue:
        r=queue.popleft()
        for t in states:
            if sum((a^b).bit_count() for a,b in zip(r,t))!=1: continue
            if t not in dist:
                dist[t]=dist[r]+1;ways[t]=0;queue.append(t)
            if dist[t]==dist[r]+1: ways[t]+=ways[r]
    return [dist[goals[0]],ways[goals[0]]]


def delta_sites(a,b):
    return [i for i,(x,y) in enumerate(zip(a,b)) if x!=y]


def analyze(records):
    domain=list(product(permutations(range(3)),(False,True),(False,True)))
    assert len(records)==len(domain)
    counts=Counter();focal={};by_palette={}
    for (pal,tips,heads),row in zip(domain,records):
        assert [list(pal),tips,heads]==[row['palette'],row['tips'],row['heads']]
        eligible=pal.index(0)<pal.index(1)
        assert row['eligible']==eligible
        arms={}
        for mode in ['factual']+(['kept','passive','initially_present'] if eligible else []):
            ed,st,m=recreate(pal,tips,heads,mode)
            assert ed.hex()==row[mode]['edits'] and row[mode]['peak']==1
            arms[mode]=(ed,st,m)
        counts['factual']+=1
        if not eligible: continue
        counts['eligible']+=1
        ed,st,m=arms['factual']
        ke,ks,km=arms['kept']
        ga,gk=m['guard2'],km['guard2']
        a,b=st[ga['frame']],ks[gk['frame']]
        af,ak=m['anchor']['frame'],km['anchor']['frame']
        assert m['cut']<af and delta_sites(st[af],ks[ak])==[9]
        assert (m['anchor']['label'],m['anchor']['pair'])==(km['anchor']['label'],km['anchor']['pair'])
        assert all(st[-1]==arm[1][-1] for arm in arms.values())
        # Passive arm suppresses only S's matched +1 and -1 and retains every other edit.
        cut=m['cut']
        add=ed[:cut].rindex(bytes([2*(18+9)+1]))
        assert ed[:add]+ed[add+1:cut]+ed[cut+1:]==arms['passive'][0]
        assert st[ga['frame']]==arms['passive'][1][arms['passive'][2]['guard2']['frame']]
        assert st[af:]==arms['initially_present'][1][arms['initially_present'][2]['anchor']['frame']:]
        flip=(ga['donor'] in ga['used'])!=(gk['donor'] in gk['used'])
        assert ga['donor']==gk['donor']
        if flip:
            assert delta_sites(a,b)==[10,11] and a[9]==b[9]==6
            assert [a[10],a[11],b[10],b[11]]==[4,4,2,2]
        counts['receiver_only_flip']+=int(flip)
        by_palette[''.join(map(str,pal))]=flip
        if pal==(0,1,2) and not tips and not heads:
            assert ga==dict(frame=39,donor=2,used=[2]) and gk==dict(frame=45,donor=2,used=[1])
            assert delta_sites(st[5],st[6])==[9] and st[5][9]==3 and st[6][9]==1
            branches={0:(1,2,3,12),3:(4,7,8,9),4:(5,6),9:(10,11),12:(13,17),13:(14,15,16)}
            for snap in (st[5],st[6],a,b):
                assert all(cover([{z for z in range(3) if snap[c]&(1<<z)} for c in children])==RANK[parent]
                           for parent,children in branches.items())
            assert all(cover([{z for z in (0,1,2) if t[c]&(1<<z)} for c in (4,7,8,9)])==1 for t in st[5:7])
            focal=dict(cut=6,anchors=[m['anchor'],km['anchor']],guards=[ga,gk],only_different_sites=delta_sites(a,b),
                       source_and_tip_masks=[[a[i] for i in (9,10,11)],[b[i] for i in (9,10,11)]],
                       guard_local_paths=[local(tuple(a[i] for i in (9,10,11))),local(tuple(b[i] for i in (9,10,11)))],
                       last_edits={mode:arm[0][-5:].hex() for mode,arm in arms.items()})
    return dict(counts=counts,by_palette=by_palette,focal=focal)


def check_stock(cases):
    totals=Counter()
    expected=list((priority,A,full) for priority in permutations(range(3))
                  for A in [*combinations(priority,2),priority] for full in (False,True))
    assert len(expected)==len(cases)
    for i, (pal,A,full) in enumerate(expected):
        a,b,c=pal
        first,second=A[:2]
        rows=[set(pal),{a},{b},set(A),{first,second},{first},{second},{first},{first},{first},
              {first},{first},set(pal),{a,b},{a},{b},{a},{c}]
        if full: rows[9]=set(A)
        ed,st,m=recreate(pal,False,False,'factual',rows)
        entry=cases[i]
        assert [entry['palette'],entry['A'],entry['full']]==[list(pal),list(A),full]
        assert entry['steps']==len(ed) and entry['digest']==sha256(ed).hexdigest() and entry['peak']==1
        deletes=m.get('deletions1',[])
        early=any(z==b and frame < m['anchor']['frame'] for z,frame in deletes)
        guard=m['guard2']
        assert guard['donor']==c and len(guard['used'])==1
        late=c in guard['used']
        assert late==early==({a,b}<=set(A))
        frame=st[guard['frame']]
        assert frame[9]==(1<<b | 1<<c)
        assert frame[10]==frame[11]==1<<(c if late else b)
        if late:
            assert ed[guard['frame']:guard['frame']+5]==bytes(
                [2*(18*b+10)+1,2*(18*b+11)+1,2*(18*c+11),2*(18*c+10),2*(18*c+9)])
        else:
            assert ed[guard['frame']]==2*(18*c+9)
        totals['early_and_clear' if late else 'neither']+=1
        if early and deletes[-1][0]!=b: totals['early_not_last']+=1
    return totals


if __name__=='__main__':
    doc=json.loads((HERE/'paths.json').read_bytes())
    records=doc['paired']
    out=analyze(records)
    out['stock_histories']=check_stock(doc['stock'])
    import copy
    rejected=[]
    for fault in ('duplicate presentation','missing control edit','flip eligibility'):
        bad=copy.deepcopy(records)
        if fault=='duplicate presentation': bad[1]=bad[0]
        elif fault=='missing control edit': bad[0]['kept']['edits']=bad[0]['kept']['edits'][:-2]
        else: bad[0]['eligible']=False
        try: analyze(bad)
        except AssertionError: rejected.append(fault)
        else: raise AssertionError('corrupt record accepted')
    out['rejected']=rejected
    print(json.dumps(out,sort_keys=True,separators=(',',':')))
