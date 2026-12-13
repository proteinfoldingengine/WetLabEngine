"""Interrogate original post-trim multiplicity reads on two archived star domains."""
from collections import Counter
from itertools import combinations
import gzip
import hashlib
import inspect
import json

from star_entry import HIST, audit, star

def rows_of(state):
    return tuple(sum(1<<j for j,col in enumerate(state) if col&(1<<v)) for v in range(1,5))

def columns(rows,k):
    return tuple(1+sum(1<<(i+1) for i,r in enumerate(rows) if r&(1<<z)) for z in range(k))

def events(path):
    out=[]
    for a,b in zip(path,path[1:]):
        diffs=[(x,(u^v).bit_length()-1,int(bool(v&(u^v)))) for x,(u,v) in enumerate(zip(a,b)) if u!=v]
        out.append(diffs[0] if len(diffs)==1 else None)
    return out

def different(first,other,source):
    def word(eds,i):
        return [e for e in eds if e and e[1]==i]
    return [i for i in range(1,5) if i!=source and word(first,i)!=word(other,i)]

def runner():
    src=inspect.getsource(star.normalize)
    def replace(old,new,n=1):
        nonlocal src
        assert src.count(old)==n,old
        src=src.replace(old,new)
    replace('s=list(state);path=[list(s)]','''s=list(state);path=[list(s)]
 ctl['path']=path
 def release(tag):
  if ctl['at']==tag and ctl['omitted'] and not ctl['lost']:
   x,v=ctl['bit']
   assert s[x]&(1<<v)
   change(x,v,False)
   ctl['release']=tag''')
    replace('  if add:s[j]|=1<<v','''  if not add and (j,v)==ctl['bit']: ctl['lost']=True
  if add:s[j]|=1<<v''')
    replace(' for v in range(1,m+1):\n  keep='," ctl['cover']=H\n for v in range(1,m+1):\n  keep=")
    replace('if j!=keep:change(j,v,False)','''if j!=keep:
    if (j,v)==ctl['bit'] and ctl['mode']=='reverse': change(keep,v,False)
    elif (j,v)==ctl['bit'] and ctl['mode']=='omit': ctl['omitted']=True
    else: change(j,v,False)''')
    replace(' for a,b in zip',' release("trim")\n for a,b in zip')
    replace('   c=colors();a=c[i]', '''   release("pre"+str(i))
   c=colors()
   original=c[:]
   if i==0 and ctl['override'] is not None:
    c[ctl['bit'][1]-1]=ctl['override']
   a=c[i]
   ctl['reads'].append(dict(i=i,frame=len(path)-1,actual=original,visible=c[:],value=a,count=c.count(a)))
   release("post"+str(i))''',2)
    replace('t=next(t for t in range(i+1,m) if c.count(c[t])>1);recolor(t,a)', '''t=next(t for t in range(i+1,m) if c.count(c[t])>1)
    ctl['pivots'].append([i,t+1,a,len(path)-1])
    recolor(t,a)
    release("pivot"+str(i))''')
    replace('   recolor(i,i)','   recolor(i,i)\n   release("self"+str(i))')
    replace('  for i in range(q,m):recolor(i,0)','  for i in range(q,m):\n   release("final"+str(i))\n   recolor(i,0)')
    replace(' return path',' release("return")\n return path')
    ns=dict(star.__dict__)
    exec(compile(src,'<star-live-read-control>','exec'),ns)
    def go(st,k,q,bit,mode='stock',at=None,override=None):
        ctl=dict(bit=bit,mode=mode,at=at,override=override,omitted=False,lost=False,
                 release=None,reads=[],pivots=[],error=None)
        ns['ctl']=ctl
        try: ns['normalize'](st,4,k,q)
        except (StopIteration,IndexError) as exc:
            if mode=='stock' and override is None: raise
            ctl['error']=type(exc).__name__
        return ctl
    return go

def sample(entry,go):
    g=entry['graph']; records=entry['normalizations']; states=g['states'];k=entry['k']
    index={tuple(st):i for i,st in enumerate(states)}
    counts=Counter();delays=Counter();examples={}
    def assess(run,sid,q):
        ids=[index.get(tuple(s),-1) for s in run['path']]
        dst=index[audit.canonical(4,k,q)]
        valid=audit.path_valid(ids,sid,dst,g,q,0) and run['error'] is None
        ranks=[g['attained_profiles'][g['profile_ids'][i]][0] if i>=0 else None for i in ids]
        bad=next((j for j,r in enumerate(ranks) if r!=q or j and sum((u^v).bit_count() for u,v in zip(run['path'][j-1],run['path'][j]))!=1),None)
        return dict(ids=ids,ranks=ranks,valid=valid,first_bad=bad)
    for sid,rec in enumerate(records):
        st=states[sid];rows=rows_of(st);q=rec['q']
        wide=[i for i,r in enumerate(rows) if r.bit_count()>1]
        if len(wide)!=1 or rows[wide[0]].bit_count()!=2: continue
        pos=wide[0];pair=rows[pos]
        union=0
        for i,r in enumerate(rows):
            if i!=pos: union|=r
        in_s=(pair&union).bit_count()
        if (k==3 and in_s!=2) or (k==4 and in_s!=1): continue
        factual=[states[i] for i in rec['path']]
        ev=events(factual)
        x,source,add=ev[0];assert source==pos+1 and not add
        normal=go(st,k,q,(x,source))
        assert normal['path']==factual and audit.path_valid(rec['path'],sid,rec['path'][-1],g,q,0)
        mode='reverse' if k==3 else 'omit'
        other=go(st,k,q,(x,source),mode)
        oe=events(other['path'])
        diff=different(ev,oe,source)
        assessment=assess(other,sid,q)
        counts['inputs']+=1
        counts['remote_local_word_changed']+=bool(diff)
        counts['complete_accepted']+=assessment['valid']
        counts['accepted_changed_remote_word']+=assessment['valid'] and bool(diff)
        counts['exception']+=other['error'] is not None
        counts['all_frames_exact_primitive']+=assessment['first_bad'] is None
        counts['changed_pivot_site_or_label']+=([z[:3] for z in normal['pivots']]!=[z[:3] for z in other['pivots']])
        if k==3:
            assert assessment['valid'] and set(normal['cover'])==set(other['cover'])
            assert records[assessment['ids'][1]]['path']==assessment['ids'][1:]
            assert records[rec['path'][1]]['path']==rec['path'][1:]
            counts['both_native_postcut_suffixes']+=1
        if k==4:
            accepted_diff=False
            points=['trim','return']+[f'{tag}{i}' for tag in ('pre','post','pivot','self','final') for i in range(4)]
            for point in points:
                d=go(st,k,q,(x,source),mode,at=point)
                if d['release'] is None: continue
                check=assess(d,sid,q);ds=different(ev,events(d['path']),source)
                delays['cut_reapplied']+=1
                delays['accepted']+=check['valid']
                delays['accepted_changed_word']+=check['valid'] and bool(ds)
                if check['valid'] and ds:
                    accepted_diff=True
                    examples.setdefault('accepted_delays',[]).append(dict(rows=rows,sid=sid,q=q,bit=(x,source),
                        at=point,sites=ds,factual=rec['path'],alternate=check['ids'],
                        reads=[normal['reads'],d['reads']],pivots=[normal['pivots'],d['pivots']]))
            delays['inputs_with_accepted_changed_word']+=accepted_diff
        if k==4 and sid==11165:
            delayed=go(st,k,q,(x,source),'omit',at='post0')
            delayed_check=assess(delayed,sid,q)
            assert x==0 and source==3 and normal['cover']==delayed['cover']==(1,2,3)
            assert delayed_check['valid'] and delayed['release']=='post0'
            fids=rec['path'];dids=delayed_check['ids']
            assert fids[3]==dids[3]==23773 and fids[-1]==dids[-1]==26689
            assert sorted(events(factual[:4]))==sorted(events(delayed['path'][:4]))
            assert normal['reads'][0]['actual']==[1,2,2,0] and delayed['reads'][0]['actual']==[1,2,0,0]
            compare=[]
            for md,point,val,prefix,opposite in [('stock',None,0,fids,dids),('omit','post0',2,dids,fids)]:
                mixed=go(st,k,q,(x,source),md,at=point,override=val)
                check=assess(mixed,sid,q)
                assert check['valid'] and check['ids'][:4]==prefix[:4] and check['ids'][3:]==opposite[3:]
                compare.append(dict(ids=check['ids'],pivot=mixed['pivots'][0],accepted=True))
            zero_history=[[bool(state[0]&(1<<4)) for state in path] for path in (factual,delayed['path'])]
            assert all(zero_history[0][3:]) and not all(zero_history[1][3:])
            assert zero_history[0][-1] and zero_history[1][-1]
            examples['mediation']=dict(source=sid,decision=fids[3],endpoint=fids[-1],
                held_cover=normal['cover'],stock_events=ev,delayed_events=events(delayed['path']),
                stock_and_delay_reads=[normal['reads'][0],delayed['reads'][0]],
                first_pivots=[normal['pivots'][0],delayed['pivots'][0]],crossovers=compare,
                leaf4_label0=zero_history)
        if rows==((2,4,1,5) if k==3 else (2,4,8,5)):
            factual_check=assess(normal,sid,q)
            cross=[]
            for run,donor,md in ((normal,other,'stock'),(other,normal,mode)):
                transplant=go(st,k,q,(x,source),md,override=donor['reads'][0]['actual'][pos])
                cross.append(dict(pivots=transplant['pivots'],outcome=assess(transplant,sid,q),
                                  first_read=transplant['reads'][0],exception=transplant['error']))
            examples['focal']=dict(source=source,cut=x,q=q,sid=sid,rows=rows,other_mode=mode,
                physical_changes=[ev,oe],remote_changed=diff,cover=list(normal['cover']),
                pivots=[normal['pivots'],other['pivots']],reads=[normal['reads'],other['reads']],
                checks=[factual_check,assessment],transplants=cross)
    return dict(counts=counts,delays=delays,examples=examples)

if __name__=='__main__':
    raw=(HIST/'evidence/science/scientific/CERTIFICATE.json.gz').read_bytes()
    assert hashlib.sha256(raw).hexdigest()=='f2de35e7f7fea13621c332cae71dbdc69da63cf8dd806827601fa90b07145a25'
    doc=json.loads(gzip.decompress(raw));go=runner()
    out={str(e['k']):sample(e,go) for e in doc['entries'] if e['m']==4 and e['k'] in (3,4)}
    entry=next(e for e in doc['entries'] if (e['m'],e['k'])==(4,3))
    out['dot']={}
    for sid,site in ((1778,1),(1781,3),(1785,4)):
        rec=entry['normalizations'][sid]
        path=[entry['graph']['states'][i] for i in rec['path']]
        assert rec['path']==[sid,1777] and rec['q']==2
        assert events(path)==[(2,site,0)]
        out['dot'][str(sid)]=dict(path=rec['path'],label=2,site=site)
    assert entry['normalizations'][1777]['path']==[1777]
    print(json.dumps(out,sort_keys=True,indent=2))
