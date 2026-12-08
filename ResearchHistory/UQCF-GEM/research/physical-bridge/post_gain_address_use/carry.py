"""Recover the best-supported singleton and trace the two actual writes."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json
import sys

entry = Path(sys.argv.pop(1))
assert sha256((entry / "test_entry.py").read_bytes()).hexdigest() == "e20073467e7d6ecfdc535dd1c6b2ff52a870509ca66eb5230f49342c33d48c67"
sys.path.insert(0, str(entry))
from test_entry import left, native, packed, menu, update, encode, producer, dispatch

FULL = 31
first, second = (6, 1), (10, 4)
parents = dict(enumerate([6,8,8,11,6,8,7,11,11,11,7]))
assert parents in native["completions"](packed(left))
def options(state):
    signed = {(i, k if add else -k) for i,k,add in native["menus"](packed(state))[1]}
    assert signed == menu(state, FULL)
    return signed

def diagnose(state):
    initial = options(state)
    counts = {i:sum(j==i and b>0 for j,b in initial)
              for i,row in enumerate(state) if row.bit_count()==1}
    maximum = max(counts.values(), default=0)
    winners = [i for i in counts if maximum and counts[i]==maximum]
    selected = {}
    for address in winners:
        selected[address] = []
        for e in sorted(initial):
            after = update(state,e)
            if FULL in after or e[0]==address:
                continue
            if any(j==address for j,b in options(after)-initial):
                selected[address].append(e)
    return dict(counts=counts, winners=winners, choices=selected)

def trace_writes(frame,event,arg):
    if event != "call" or frame.f_code.co_name!="change" or len(writes)>=2:
        return
    caller = frame.f_back
    if caller.f_code is not producer._normalize.__code__:
        return
    env = caller.f_locals
    # Map the subtree and palette back through the active native recursive calls.
    sites = list(index)
    labels = list(range(5))
    active = []
    parent = caller.f_back
    while parent:
        if parent.f_code.co_name in ('child_call','_normalize') and 'vs' in parent.f_locals:
            active.append(parent.f_locals)
        parent=parent.f_back
    for outer in reversed(active):
        sites = [sites[pos] for pos in outer['vs']]
        labels = [labels[k] for k in outer['labels']]
    loc=frame.f_locals
    writes.append(dict(branch=sites[0], children=[sites[c] for c in env['children']],
                       palette=[1<<labels[k] for k in env['P']], coordinate=env['r'],
                       line=caller.f_lineno, edit=(sites[loc['c']],(1<<labels[loc['j']])*(1 if loc['add'] else -1))))

def replay(state, observe=False, limit=2):
    global index,writes
    index, tree, cols, q = encode(state,parents,False)
    writes=[]
    if observe: sys.setprofile(trace_writes)
    try:
        try: path=producer.normalize(cols,tree,5,q)
        except producer.ConstructionFailure as exc:
            if observe: raise
            path=exc.path
    finally:
        if observe: sys.setprofile(None)
    raw=[]; legal=[]
    current=state
    for a,b in zip(path,path[1:]):
        if a==b:continue
        diff=[(index[p],(1<<k) if b[k]>>p&1 else -(1<<k))
              for k in range(5) for p in range(len(index)) if (a[k]^b[k])>>p&1]
        if len(diff)!=1:break
        e=diff[0]
        if len(legal)==len(raw) and e in options(current):
            current=update(current,e)
            legal.append(e)
        raw.append(e)
        if len(raw)==limit:break
    if observe:
        assert [w['edit'] for w in writes[:limit]]==raw
    return dict(raw=raw,legal=legal,path_sha256=sha256(json.dumps(path).encode()).hexdigest(),write_trace=writes[:limit] if observe else [])

after6=update(left,first); after10=update(left,second); both=update(after6,second)
assert both==update(after10,first)
states=[left,after6,after10,both]
initial_q=encode(left,parents,False)[3]
initial_run=replay(left,True)
restart=replay(after6,True,1)
assert initial_run["raw"]==initial_run["legal"]==[first,second]
assert restart["raw"]==restart["legal"]==[second]
for state,run in ((left,initial_run),(after6,restart)):
    assert run["path_sha256"]==replay(state)["path_sha256"]
records=[]
for site in (0,4):
    for mask in range(1,FULL):
        if mask==left[site]:continue
        changed=left[:site]+(mask,)+left[site+1:]
        rooted=(*changed,FULL)
        if any(rooted[i]&rooted[p]!=rooted[i] for i,p in parents.items()):continue
        if encode(changed,parents,False)[3]!=initial_q:continue
        run=replay(changed)
        post=update(changed,first)
        records.append(dict(site=site,mask=mask,initial=diagnose(changed),
            after6=diagnose(post),raw=run['raw'],legal=run['legal']))

def misses(record):
    diag=record['after6']
    return not any(second in moves for moves in diag['choices'].values())

summary=Counter()
for row in records:
    summary['variants']+=1
    summary['raw_pair']+=row['raw']==[first,second]
    summary['legal_pair']+=row['legal']==[first,second]
    if row['legal']==[first,second]:
        summary['legal_pair_without_site0_among_post_gain_winners']+=0 not in row['after6']['winners']
        summary['legal_pair_without_diagnostic_selecting_second']+=misses(row)
out=dict(tree=parents,coordinates=initial_q,frames=[diagnose(state) for state in states],
         prepared_loss_worker=dispatch(both),initial_run=initial_run,post6_restart=restart,
         post6_restart_coordinates=encode(after6,parents,False)[3],
         summary=summary,variants=records)
print(json.dumps(out,indent=2,sort_keys=True))
