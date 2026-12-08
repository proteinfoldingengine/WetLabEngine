"""Compare inclusion-based branch reconstruction with actual native entry."""
from collections import Counter
from hashlib import sha256
from itertools import permutations, product
from pathlib import Path
import ast
import json
import sys

entry = Path(sys.argv.pop(1))
assert sha256((entry / 'test_entry.py').read_bytes()).hexdigest() == 'e20073467e7d6ecfdc535dd1c6b2ff52a870509ca66eb5230f49342c33d48c67'
sys.path.insert(0, str(entry))
from test_entry import left, right, packed, native, producer, menu, update, s, worker

FULL = 31
def bits(mask):
    return [1<<k for k in range(5) if mask & (1<<k)]

def below(x,y):
    return x!=y and x&y==x

def describe(state):
    rows=(*state,FULL)
    classes=set(rows)
    uppers={x:{y for y in classes if below(x,y) and
             not any(below(x,z) and below(z,y) for z in classes)} for x in classes}
    out=[]
    for p in sorted(classes):
        lower=[i for i,v in enumerate(state) if p in uppers[v]]
        exclusive=[i for i in lower if uppers[state[i]]=={p}]
        labels=bits(p)
        columns=[sum(1<<i for i,v in enumerate(rows) if v&b) for b in labels]
        edits=[(i,b) for i in exclusive for b in bits(p^state[i])]
        out.append(dict(mask=p,sites=[i for i,v in enumerate(rows) if v==p],
            maximal_proper=uppers[p]=={FULL},lower=lower,exclusive=exclusive,
            coordinate=producer.coordinate(columns,exclusive) if exclusive else None,
            edits=edits,initially_legal=[e for e in edits if e in menu(state,FULL)]))
    return out

def summary(state):
    groups=describe(state)
    unique_max=[x['sites'][0] for x in groups if x['maximal_proper'] and len(x['sites'])==1]
    unit=[x['sites'] for x in groups if 2<=len(x['exclusive'])<=4 and x['coordinate']==1]
    clean=[x['sites'] for x in groups if 2<=len(x['exclusive'])<=3 and x['coordinate']==1
           and x['edits'] and x['edits']==x['initially_legal']]
    return dict(unique_max=unique_max,rank_one_groups=unit,signed_binary_or_ternary=clean,proper_signed_branches=[sites for sites in clean if len(state) not in sites])

groups=describe(left)
site,=summary(left)['unique_max']
parent,=[v for v in groups if v['sites']==[site]]
assert site==7 and parent['exclusive']==[6,10] and parent['lower']==[1,6,10]
tree_counts=Counter()
for tree in native['completions'](packed(left)):
    children=tuple(i for i in sorted(tree) if tree[i]==site)
    tree_counts[children]+=1

def local_replay(group):
    """Build a local star explicitly and decode its first root-expansion phase."""
    labels=bits(left[site])
    totals=Counter()
    examples={}
    for order in permutations(group):
        for palette in permutations(range(len(labels))):
            rows=[left[site],*(left[i] for i in order)]
            cols=[sum(1<<j for j,v in enumerate(rows) if v&b) for b in labels]
            shape=tuple(() for _ in order)
            coordinate=producer.coordinate(cols,list(range(1,len(rows))))
            trace=[]
            path=producer.normalize(cols,shape,len(labels),[coordinate],order=list(palette),trace=trace)
            event=next(x for x in trace if x['kind']=='root_expansion')
            full_state=left
            steps=[]
            legal=True
            for a,b in zip(path[:event['end']],path[1:event['end']+1]):
                k,=[i for i in range(len(labels)) if a[i]!=b[i]]
                flip=a[k]^b[k]
                assert flip.bit_count()==1 and b[k]&flip
                dest=order[flip.bit_length()-2]
                move=dest,labels[k]
                steps.append(move)
                legal=legal and move in menu(full_state,FULL)
                full_state=update(full_state,move)
            key='all_legal' if legal else 'contains_illegal_edit'
            totals[key]+=1
            examples.setdefault(str(steps),dict(steps=steps,endpoint=full_state))
    return dict(totals=totals,orders=list(examples.values()))

def calls(fn):
    seen=Counter()
    def observe(frame,event,arg):
        if event=='call':
            code=frame.f_code
            if code.co_name in ('advance','normalize','_normalize','menus','path','completions','events','receipt'):
                seen[code.co_name]+=1
    sys.setprofile(observe)
    try: answer=fn()
    finally: sys.setprofile(None)
    return answer,dict(seen)

def workers(state):
    rows=packed(state)
    def bounded():
        ns=dict(native,fixture=lambda depth:rows)
        exec(compile(ast.Module(body=[s['path'],s['events']],type_ignores=[]),'bounded','exec'),ns)
        try: ns['path'](3)
        except ValueError as err: return str(err)
        raise AssertionError('unexpected bounded execution')
    error,b_calls=calls(bounded)
    assert 'too many values to unpack' in error and 'events' not in b_calls
    env=dict(native,rows=rows,depth=3,trace=[])
    _,u_calls=calls(lambda:exec(worker,env))
    return dict(bounded_error=error,bounded=b_calls,unbounded=u_calls,
                universal_losses=env['trace'][0]['universal_losses'],
                unchanged=env['rows']==rows)

precursor=(10,7,3,1,4,5,14,15,22,23,11)
def path_control(seq):
    state=precursor
    frames=[dict(structure=summary(state),workers=workers(state))]
    for move in seq:
        assert move in menu(state,FULL)
        rows=packed(state)
        e=move[0],abs(move[1]),move[1]>0
        assert e in native['menus'](rows)[1]
        actual,access=calls(lambda:native['advance'](rows,e))
        state=update(state,move)
        assert actual==packed(state)
        frames.append(dict(move=move,advance_calls=access,structure=summary(state),workers=workers(state)))
    return dict(frames=frames,end=state)

a,b,c=[path_control(seq) for seq in [[(0,-2),(8,1)],[(8,1),(0,-2)],[(8,-2),(8,1)]]]
assert a['end']==b['end']==left and c['end']==right
# The equality/inclusion construction commutes with permutations of site and label names.
for perm in permutations(range(5)):
    rename=lambda x:sum(1<<perm[k] for k in range(5) if x & (1<<k))
    for order in (list(range(len(left))),list(reversed(range(len(left))))):
        renamed=tuple(rename(left[i]) for i in order)
        v,=summary(renamed)['unique_max']
        grp,=[g for g in describe(renamed) if g['sites']==[v]]
        assert order[v]==site and sorted(order[i] for i in grp['exclusive'])==parent['exclusive']

# A one-label copy to an observed parent preserves every pre-existing inclusion
# exactly when the child has no equal peer and no other immediate upper class.
def check_cover_identity(state, full):
    values=set((*state,full))
    tested=0
    allowed=menu(state, full)
    for i,child in enumerate(state):
        higher={v for v in values if below(child,v)}
        parents={v for v in higher if not any(below(w,v) for w in higher)}
        for parent in parents:
            bit=parent^child
            if bit.bit_count()!=1:continue
            assert ((i,bit) in allowed)==(state.count(child)==1 and parents=={parent})
            tested+=1
    return tested
small_cases=sum(check_cover_identity(state,7) for state in product(range(1,7),repeat=4))
frame_cases=check_cover_identity(left,FULL)
incoming=[]
for i,now in enumerate(left):
    for bit in bits(FULL):
        old=now^bit
        if old in (0,FULL):continue
        prior=left[:i]+(old,)+left[i+1:]
        e=(i,bit if now&bit else -bit)
        if e not in menu(prior,FULL):continue
        actual,access=calls(lambda:native['advance'](packed(prior),(i,bit,e[1]>0)))
        assert actual==packed(left)
        prior_summary=summary(prior)
        incoming.append(dict(move=e,before_unique_max=prior_summary['unique_max'],
                             before_proper_ready=prior_summary['proper_signed_branches'],advance_calls=access))
# Pure simultaneous assignment on a single input snapshot, independent of the replay star.
local=local_replay(parent['exclusive'])
targets={i for i,b in parent['initially_legal']}
simultaneous=tuple(parent['mask'] if i in targets else row for i,row in enumerate(left))
assert local['totals']=={'all_legal':48}
assert len(local['orders'])==2 and all(tuple(v['endpoint'])==simultaneous for v in local['orders'])
print(json.dumps(dict(simultaneous=simultaneous,single_bit_identity_checks=dict(small_states=6**4,small_cover_cases=small_cases,working_cover_cases=frame_cases),incoming=incoming,input=left,groups=groups,parent=parent,site=site,
    statistics=dict(total=sum(tree_counts.values()),leaf=tree_counts[()],exclusive=tree_counts[tuple(parent['exclusive'])],
                    all_covers=tree_counts[tuple(parent['lower'])],child_group_options=len(tree_counts)),
    all_child_groups=[(g,n) for g,n in sorted(tree_counts.items())],
    exclusive_replay=local,all_cover_replay=local_replay(parent['lower']),
    after_each_gain=[summary(update(left,e)) for e in parent['edits']],
    histories=[a,b,c]),sort_keys=True,indent=2))
