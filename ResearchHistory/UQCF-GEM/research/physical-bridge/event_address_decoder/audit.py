"""Original miss_event decoder; independent reconstruction of v16.26 loss admissibility.
The diagnostic record is named parent + before/after miss-field difference + indexed posttable.
No receiver availability or native invocation is granted by the computation.
"""
from itertools import product, combinations
from collections import Counter
from pathlib import Path
import hashlib,json
from miss_event import queries,field,decode
PINS={'miss_event.py':'bf314fa82f3dc7a59a90a5d80c133b91399a0fb1','pins.py':'1fd993972e539a91bd04f0412bcebb1a9886684d'}
for name,sha in PINS.items():
    b=Path(__file__).with_name(name).read_bytes()
    assert hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()==sha

def union(z):
    out=0
    for m in z:out|=m
    return out

def support(z,v):return sum(1<<i for i,m in enumerate(z) if m>>v&1)
def children(p,v):return [i for i,q in enumerate(p) if q==v]
def legal_views(p):return [m for m in range(1,1<<len(p),2) if all(v==0 or not(m>>v&1) or m>>q&1 for v,q in enumerate(p))]
def legal_loss(p,z,s,c):
    return c>0 and bool(z[s]>>c&1) and not any(z[s]>>v&1 for v in children(p,c)) and support(z,c).bit_count()>1

def covers(p,z,v):
    kids=children(p,v)
    if not kids:return (0,())
    for k in range(1,len(z)+1):
        found=tuple(S for S in combinations(range(len(z)),k) if all(any(z[i]>>c&1 for i in S) for c in kids))
        if found:return k,found
    raise AssertionError('uncovered carrier')
def menu(p,z,s):return {(r,c) for r in range(len(z)) if r!=s for c in range(1,len(p)) if legal_loss(p,z,r,c)}
def row_field(p,z,v):return field([support(z,c) for c in children(p,v)],len(z))
def event(p,z,s,c):
    assert legal_loss(p,z,s,c)
    w=list(z);w[s]&=~(1<<c);w=tuple(w);parent=p[c]
    before=row_field(p,z,parent);after=row_field(p,w,parent)
    delta=tuple(b-a for a,b in zip(before,after));d=decode(list(delta),len(z))
    assert d=={'label':s,'direction':'delete','before':support(z,c),'after':support(w,c)}
    return w,parent,delta,d

def infer(p,w,parent,d):
    s=d['label'];old=d['before'];new=d['after'];results=[]
    for c in children(p,parent):
        if support(w,c)!=new or not(w[s]>>parent&1):continue
        z=list(w);z[s]|=1<<c;z=tuple(z)
        assert support(z,c)==old and legal_loss(p,z,s,c)
        results.append((c,z))
    return results

def check(p,z,s,c):
    w,parent,delta,d=event(p,z,s,c);cand=infer(p,w,parent,d)
    assert (c,z) in cand
    after=menu(p,w,s);oldq=covers(p,z,parent)[0];newq=covers(p,w,parent)[0]
    trigger=newq>oldq
    actual=menu(p,z,s)-after
    # No other receiver's menu opens under a loss; only last other holder of a global leaf can lose a command.
    assert after<=menu(p,z,s)
    predicted={(d['after'].bit_length()-1,c)} if d['after'].bit_count()==1 and not children(p,c) else set()
    assert actual==predicted
    effects=set();qset=set();dset=set()
    for x,pre in cand:
        w2,pa,de,dd=event(p,pre,s,x)
        assert (w2,pa,de,dd)==(w,parent,delta,d)
        assert row_field(p,pre,parent)==row_field(p,z,parent)
        qset.add(covers(p,pre,parent)[0]);dset.add(covers(p,pre,parent)[0]<newq)
        effects.add(tuple(sorted(menu(p,pre,s)-after)))
    assert qset=={oldq} and dset=={trigger}
    return dict(p=p,before=z,after=w,source=s,lost=c,parent=parent,decoded=d,delta=delta,candidate_addresses=[x for x,pre in cand],candidate_before=[pre for x,pre in cand],oldq=oldq,newq=newq,trigger=trigger,possible_receiver_menu_losses=sorted(effects),actual=sorted(actual))

def main():
    counts=Counter();by_shape={};witness={}
    domains=[((-1,0,0,0),3),((-1,0,0,2),3),((-1,0,0,1,1),3),((-1,0,0,0,1,1),3),((-1,0,0,2),4)]
    for p,k in domains:
        C=Counter();V=legal_views(p)
        for z in product(V,repeat=k):
            if union(z)!=(1<<len(p))-1:continue
            for s in range(k):
                for c in range(1,len(p)):
                    if not legal_loss(p,z,s,c):continue
                    r=check(p,z,s,c);C['events']+=1
                    C['candidate_checks']+=len(r['candidate_addresses']);C['trigger_invariant']+=1
                    if len(r['candidate_addresses'])==1:C['unique_address']+=1
                    else:
                        C['ambiguous_address']+=1
                        if len(r['possible_receiver_menu_losses'])>1:
                            C['ambiguous_menu']+=1;witness.setdefault('ambiguous_menu',r)
                            if () in r['possible_receiver_menu_losses']:
                                C['ambiguous_existence']+=1;witness.setdefault('ambiguous_existence',r)
                    if r['actual']:C['actual_receiver_menu_loss']+=1
                    if r['trigger']:C['trigger']+=1
        counts.update(C);by_shape[str((p,k))]=dict(C)
    # Fixed active/quiet, common endpoint but different actual records.
    p=(-1,0,0,0,1,1)
    fixed=[check(p,(1,23,47),2,2),check(p,(5,23,43),0,2)]
    assert fixed[0]['after']==fixed[1]['after'] and fixed[0]['trigger'] and not fixed[1]['trigger']
    assert fixed[0]['delta']!=fixed[1]['delta'] and fixed[0]['actual']==fixed[1]['actual']==[(1,2)]
    # Two distinct losses with same anonymous record, indexed posttable and parent; different effect existence.
    p=(-1,0,0,2)
    a,b=check(p,(3,15),0,1),check(p,(5,15),0,2)
    assert a['after']==b['after']==(1,15) and a['delta']==b['delta']
    assert a['decoded']==b['decoded'] and a['actual']==[(1,1)] and b['actual']==[]
    return dict(pins=PINS,counts=dict(counts),by_shape=by_shape,witnesses=witness,fixed_controls=fixed,explicit_same_record_collision=[a,b],scope='Unchanged miss_event field/decode executed; v16.26 leaf admission, covers and raw menus independently reconstructed, not original engine or verifier. Diagnostic access to parent field difference and complete indexed posttable supplied. No event-to-receiver invocation derived.',native_bridge_status='NOT_DERIVED',gemini_called=False)
if __name__=='__main__':print(json.dumps(main(),sort_keys=True,indent=2))
