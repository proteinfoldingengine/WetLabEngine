"""Read the instructions actually covering the prior equal-holdings custody deadline."""
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'overlap_consumer'))
import onward


def observe(change):
    calls=[]
    def trace(f,event,arg):
        if event!='call' or f.f_code is not onward.stock.replace_role.__code__:
            return
        up=f
        while up and up.f_code is not onward.stock._normalize.__code__:
            up=up.f_back
        if not up or up.f_locals['t']!=onward.OUTER:
            return
        a=f.f_locals
        state=a['current']
        child,x,y=a['child'],a['x'],a['y']
        sites=onward.stock.vertices(a['nodes'],child)
        used=[v for v in sites if state[x]>>v&1]
        before=len(a['path'])-1
        def finish(fr,ev,arg):
            if ev=='return':
                after=len(a['path'])-1
                assert after-before==2*len(used)
                edits=[(v,y,'+') for v in used]+[(v,x,'-') for v in reversed(used)]
                calls.append(dict(start=before,end=after,child=child,x=x,y=y,used=used,edits=edits))
            return finish
        f.f_trace_lines=False
        return finish
    old=sys.gettrace()
    try:
        sys.settrace(trace)
        p=onward.run(change,onward.ORDER)
    finally:
        sys.settrace(old)
    # onward.run re-executes the factual arm once to verify the complete path.
    if not change:
        half=len(calls)//2
        assert calls[:half]==calls[half:]
        calls=calls[:half]
    return p,calls


def audit():
    (a,ca),(b,cb)=[observe(ch) for ch in (False,True)]
    summary=onward.compare(a,b,onward.ORDER,(0,2))
    i,j=summary['shared_suffix_start']
    da,db=summary['protected_loss']['steps']
    seqs=[]
    for path,calls,join,end in ((a,ca,i,da),(b,cb,j,db)):
        records=[]
        for c in calls:
            if c['end']<=join or c['start']>=end:
                continue
            for delta,edit in enumerate(c['edits'],1):
                t=c['start']+delta
                if join<t<=end:
                    v,z,sign=edit
                    assert path[t-1][z]^path[t][z]==1<<v
                    assert bool(path[t][z]>>v&1)==(sign=='+')
                    records.append(dict(offset=t-join,edit=edit,subtree=c['child'],
                                        source=c['x'],destination=c['y'],snapshot=c['used']))
        seqs.append(records)
    assert seqs[0]==seqs[1]
    assert len(seqs[0])==da-i==db-j==10
    return dict(common_edits_before_and_including_coalescence=seqs[0],
                join=[i,j],deadline=[da,db],packet=summary['protected_loss'],
                equal_all_original_owners=summary['whole_original_maps_equal_at_join_after_loss_return'])

if __name__=='__main__':
    print(json.dumps(audit(),indent=2,sort_keys=True))
