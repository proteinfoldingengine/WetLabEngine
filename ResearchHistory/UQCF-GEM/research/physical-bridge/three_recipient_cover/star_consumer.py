"""Archived trim suffixes and counterfactual source retention in the star normalizer."""
from collections import Counter
from itertools import combinations
import gzip
import hashlib
import inspect
import json

from star_entry import HIST, star, audit, expected, columns, PERMS

def row_masks(state):
    return tuple(sum(1<<j for j,z in enumerate(state) if z & (1<<i)) for i in range(1,5))

def changes(path):
    edits=[]
    for a,b in zip(path,path[1:]):
        delta=[(j,(u^v).bit_length()-1,bool(v&(u^v))) for j,(u,v) in enumerate(zip(a,b)) if u!=v]
        edits.append(delta[0] if len(delta)==1 else None)
    return edits

def local(edits,i):
    return tuple((j,int(add)) for e in edits if e and e[1]==i for j,_,add in [e])

def patched():
    src=inspect.getsource(star.normalize)
    def swap(old,new):
        nonlocal src
        assert src.count(old)==(2 if old=='   c=colors();a=c[i]' else 1),old
        src=src.replace(old,new)
    swap('s=list(state);path=[list(s)]', '''s=list(state);path=[list(s)]
 ctl['path']=path
 removed=False
 def delay(point):
  if removed and ctl['at']==point:
   j,v=ctl['bit']
   if s[j]&(1<<v):
    s[j]&=~(1<<v)
    path.append(list(s))
    ctl['released']=point''')
    swap('if j!=keep:change(j,v,False)', '''if j!=keep:
    if ctl['omit'] and not removed:
     assert (j,v)==ctl['bit']
     removed=True
     if ctl['reverse']: change(keep,v,False)
    else:change(j,v,False)''')
    swap(' for a,b in zip',' delay("after_trim")\n for a,b in zip')
    swap('  leaves=[v for v', '''  delay("rename_"+str(a))
  leaves=[v for v''')
    swap('   c=colors();a=c[i]', '''   delay("colors_"+str(i))
   c=colors();a=c[i]
   ctl['reads'].append([i,c[:],a,c.count(a)])''')
    swap('t=next(t for t in range(i+1,m) if c.count(c[t])>1);recolor(t,a)', '''t=next(t for t in range(i+1,m) if c.count(c[t])>1)
    ctl['remote'].append([i,t,a])
    delay("before_pivot_"+str(i))
    recolor(t,a)''')
    swap('   recolor(i,i)','   delay("before_self_"+str(i))\n   recolor(i,i)')
    swap('  for i in range(q,m):recolor(i,0)','  for i in range(q,m):\n   delay("final_"+str(i))\n   recolor(i,0)')
    swap(' return path',' delay("return")\n return path')
    scope=dict(star.__dict__)
    exec(compile(src,'<counterfactual-star>', 'exec'),scope)
    def run(state,q,bit,omit,at,reverse=False):
        ctl=dict(omit=omit,bit=bit,at=at,reverse=reverse,reads=[],remote=[],released=None,error=None)
        scope['ctl']=ctl
        try:
            path=scope['normalize'](state,4,3,q)
        except (IndexError,StopIteration) as exc:
            if not omit: raise
            ctl['error']=type(exc).__name__
            path=ctl['path']
        return path,ctl
    return run

def paired(archive,patched_run):
    g=archive['graph']; states=g['states']
    index={tuple(s):i for i,s in enumerate(states)}
    records=archive['normalizations']
    groups={}
    for name,rows in [('unfixed',(3,3,4,4)),('single_a',(3,3,1,4)),('single_b',(3,3,2,4))]:
        counts=Counter();source_masked=Counter()
        for order,pal in PERMS:
            indexed=tuple(sum(1<<j for j,x in enumerate(pal) if rows[i]&(1<<x)) for i in order)
            sid=index[columns(indexed)]
            rec=records[sid]
            assert rec['q']==2
            factual=[states[i] for i in rec['path']]
            steps=changes(factual)
            (x,s,add),(y,t,fill)=steps[:2]
            assert not add and not fill and x==y
            assert {order[s-1],order[t-1]}=={0,1}
            z=pal[x]
            if name!='unfixed': assert z==(1 if name=='single_a' else 0)
            counts[(order[s-1]+1,z)]+=1
            # Omit only the first source deletion in the parallel-pair fixture.
            control,_=patched_run(factual[0],2,(x,s),True,None)
            assert changes(control)[0]==(y,t,False)
            source_masked['same_first_receiver_edit']+=1
            cids=[index.get(tuple(state),-1) for state in control]
            source_masked['complete_accepted']+=audit.path_valid(cids,sid,rec['path'][-1],g,2,0)
        groups[name]=dict(orientations={str(k):v for k,v in counts.items()},mask=source_masked)

    # Isolate the original verifier's response to the first source edit with fixed
    # receiver, presentation, live rank, initial table and canonical endpoint.
    start=(3,3,4,4);sid=index[columns(start)]
    rec=records[sid]
    endpoint=rec['path'][-1]
    matrix={}
    for x in (0,1):
        for y in (0,1):
            before=list(start);before[0]^=1<<x
            state=before.copy();state[1]^=1<<y
            mid=index[columns(before)];after=index[columns(state)]
            seq=[sid,mid,after,mid,sid]+rec['path'][1:]
            q=g['attained_profiles'][g['profile_ids'][after]][0]
            exact=audit.path_valid(seq,sid,endpoint,g,2,0)
            bounded=audit.path_valid(seq,sid,endpoint,g,2,1)
            assert q==(2 if x==y else 3) and exact==(x==y) and bounded
            matrix[f'{x},{y}']=dict(ids=seq,rank=q,exact=exact,unit=bounded)
    return dict(groups=groups,controls=matrix)

def three_leaves(archive,runner):
    g=archive['graph'];states=g['states'];index={tuple(s):i for i,s in enumerate(states)}
    records=archive['normalizations']
    common=(3,3,3,4);blocks=Counter();checks=Counter();examples={}
    for order,pal in PERMS:
        def path(rows):
            masks=tuple(sum(1<<j for j,x in enumerate(pal) if rows[i]&(1<<x)) for i in order)
            sid=index[columns(masks)]
            assert records[sid]['q']==2
            return [states[j] for j in records[sid]['path']]
        def physical(e):
            x,v,add=e
            return (pal[x],order[v-1]+1,add)
        trace=path(common)
        word=changes(trace)
        block=[physical(e) for e in word[:3]]
        x=block[0][0]
        assert sorted(v for _,v,_ in block)==[1,2,3] and all(z==x and not add for z,_,add in block)
        blocks[(x,tuple(v for _,v,_ in block))]+=1
        if block[0][1]==3:
            checks['leaf_3_first']+=1
            examples.setdefault(str(x),dict(order=order,palette=pal,start=index[tuple(trace[0])],
                ids=[index[tuple(st)] for st in trace[:4]],first_three=block))
        replacement,_=runner(trace[0],2,word[0][:2],True,None,True)
        inverted=changes(replacement)
        assert physical(inverted[0])==(1-x,block[0][1],False)
        assert physical(inverted[1])==block[1]
        qr=[g['attained_profiles'][g['profile_ids'][index[tuple(st)]]][0] for st in replacement[:3]]
        assert qr==[2,2,3]
        checks['inverted_source_holding_old_cover_failed_on_second']+=1
        kept={}
        for z in (0,1):
            pth=path((3,3,1<<z,4))
            arm=[physical(e) for e in changes(pth)[:2]]
            assert all(j==1-z and not add for j,v,add in arm)
            assert sorted(v for _,v,_ in arm)==[1,2]
            kept[z]=arm
        assert [v for _,v,_ in kept[0]]==[v for _,v,_ in kept[1]]
        checks['same_presentation_both_receivers_switch']+=1
    return dict(block_counts={str(k):v for k,v in blocks.items()},checks=checks,examples=examples)

def deletion_graph(archive,start):
    g=archive['graph'];states=g['states'];index={tuple(s):i for i,s in enumerate(states)}
    root=index[columns(start)]
    stack=[root]; successors={}
    while stack:
        u=stack.pop()
        if u in successors: continue
        arcs=[]
        for label,col in enumerate(states[u]):
            for v in range(1,5):
                if not col&(1<<v): continue
                target=list(states[u]);target[label]^=1<<v
                dest=index.get(tuple(target))
                if dest is None or g['attained_profiles'][g['profile_ids'][dest]][0]!=2: continue
                assert g['forward_moves'][dest] & (1<<(label*4+v-1))
                arcs.append(dest);stack.append(dest)
        successors[u]=arcs
    pairs=tuple(i for i,r in enumerate(start) if r==3)
    colors=(0,1) if 1 not in start and 2 not in start else ((1,) if 1 in start else (0,))
    predicted=set()
    for x in colors:
        for n in range(len(pairs)+1):
            for subset in combinations(pairs,n):
                table=list(start)
                for i in subset: table[i]^=1<<x
                predicted.add(index[columns(table)])
    assert set(successors)==predicted
    def maximal(u):
        return sum(maximal(v) for v in successors[u]) if successors[u] else 1
    return dict(vertices=len(successors),edges=sum(map(len,successors.values())),
                terminals=sum(not a for a in successors.values()),maximal_words=maximal(root))

def main():
    raw=(HIST/'evidence/science/scientific/CERTIFICATE.json.gz').read_bytes()
    assert hashlib.sha256(raw).hexdigest()=='f2de35e7f7fea13621c332cae71dbdc69da63cf8dd806827601fa90b07145a25'
    doc=json.loads(gzip.decompress(raw))
    archive=next(e for e in doc['entries'] if (e['m'],e['k'])==(4,3))
    replica=star.produce(((4,3),))
    assert replica['entries']==[archive]
    assert audit.verify(replica,((4,3),))['outcome']=='STAR_CLASSIFICATION_VALIDATED'
    g=archive['graph'];states=g['states'];index={tuple(s):i for i,s in enumerate(states)}
    records=archive['normalizations']
    patched_run=patched()
    counts=Counter(); examples={}; delays=Counter()
    for sid,rec in enumerate(records):
        q=rec['q'];ids=rec['path'];path=[states[i] for i in ids];initial=path[0]
        rows=row_masks(initial)
        trim=sum(r.bit_count()-1 for r in rows)
        if trim: counts['calls_with_trim']+=1
        for t in range(1,trim+1):
            frame=ids[t]
            assert records[frame]['path']==ids[t:] and records[frame]['q']==q
            counts['archived_trim_suffixes']+=1
        cut=expected(rows)
        if cut is None: continue
        counts['forced_inputs']+=1
        label,site=divmod(cut//2,5)
        normal,log=patched_run(initial,q,(label,site),False,None)
        assert normal==path
        actual=changes(path)
        assert actual[0]==(label,site,False)
        altered,olog=patched_run(initial,q,(label,site),True,None)
        def assess(alternate):
            aid=[index.get(tuple(s),-1) for s in alternate]
            valid=audit.path_valid(aid,sid,ids[-1],g,q,0)
            bad=next((n for n,i in enumerate(aid) if i<0 or
                      g['attained_profiles'][g['profile_ids'][i]][0]!=q or
                      n and sum((x^y).bit_count() for x,y in zip(alternate[n-1],alternate[n]))!=1),len(aid))
            return aid,valid,bad
        aid,valid,bad=assess(altered)
        valid=valid and olog['error'] is None
        counts['omit_exception']+=olog['error'] is not None
        alt_edits=changes(altered)
        diff=[i for i in range(1,5) if i!=site and local(alt_edits,i)!=local(actual,i)]
        counts['omit_accepted']+=valid
        counts['omit_remote']+=bool(diff)
        counts['omit_accepted_remote']+=bool(diff and valid)
        counts['omit_nonprimitive']+=None in alt_edits
        counts['omit_wrong_endpoint']+=aid[-1]!=ids[-1]
        counts['omit_excursion_or_invalid_state']+=any(i<0 or g['attained_profiles'][g['profile_ids'][i]][0]!=q for i in aid)
        counts['omit_all_frames_admissible']+=bad==len(aid)
        counts['omit_changed_pivot_record']+=olog['remote']!=log['remote']
        def example(other,ctl,remote,at):
            return dict(start=sid,rank=q,rows=rows,cut=[label,site],factual=ids,other=other,
                        remote_sites=remote,stock_reads=log['reads'],control_reads=ctl['reads'],
                        stock_pivots=log['remote'],control_pivots=ctl['remote'],at=at)
        if diff and valid: examples.setdefault('omit_accepted_remote',example(aid,olog,diff,None))
        if diff: examples.setdefault('omit_remote',example(aid,olog,diff,None))
        found=False
        points=['after_trim',*(f'rename_{i}' for i in range(3)),
                *(f'{tag}_{i}' for tag in ('colors','before_pivot','before_self','final') for i in range(4)),'return']
        for point in points:
            delayed,dl=patched_run(initial,q,(label,site),True,point)
            if not dl['released']: continue
            did,passcheck,_=assess(delayed)
            passcheck=passcheck and dl['error'] is None
            delays['exception']+=dl['error'] is not None
            de=changes(delayed)
            different=[i for i in range(1,5) if i!=site and local(de,i)!=local(actual,i)]
            delays['executed']+=1;delays['accepted']+=passcheck
            if passcheck and different:
                found=True;delays['accepted_remote']+=1
                e=example(did,dl,different,point)
                examples.setdefault('delay_remote',e)
                if log['remote']!=dl['remote']: examples.setdefault('delay_pivot',e)
        counts['inputs_accepted_delayed_remote']+=found
    return dict(counts=counts,delays=delays,examples=examples,pairs=paired(archive,patched_run),three=three_leaves(archive,patched_run),
                graphs={str(rows):deletion_graph(archive,rows) for rows in
                        ((3,3,3,4),(3,3,4,4),(3,3,1,4),(3,3,2,4))})
if __name__=='__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
