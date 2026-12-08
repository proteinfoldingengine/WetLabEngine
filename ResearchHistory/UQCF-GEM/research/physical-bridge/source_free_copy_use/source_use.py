"""Identify an address from memberships, then test actual use on fixed live input."""
import ast
import json
import sys
from hashlib import sha256
from itertools import permutations
from pathlib import Path

entry = Path(sys.argv.pop(1))
atomic = Path(sys.argv.pop(1))
def pinned(path, digest):
    assert sha256(path.read_bytes()).hexdigest() == digest

pinned(entry / 'test_entry.py', 'e20073467e7d6ecfdc535dd1c6b2ff52a870509ca66eb5230f49342c33d48c67')
pinned(atomic / 'engine.py', '6502835186740c437b636cb08a63a446614b196df5dc1ca50a0c7ba07e4f6260')
pinned(atomic / 'verify.py', '8aa98fa05f473a10b81439e06aba4c20f5e97138262ae472dd191591d06fd670')
sys.path[:0] = [str(entry), str(atomic)]
import engine
import verify
from test_entry import left, right, native, packed, menu, update, encode, producer, worker, s

FULL = 31
def options(state):
    actual = {(i, b if gain else -b) for i, b, gain in native['menus'](packed(state))[1]}
    assert actual == menu(state, FULL)
    return actual

def probes(state):
    allowed = options(state)
    return [i for i, row in enumerate(state) if row.bit_count() == 1
            and any(j == i and b > 0 for j, b in allowed)]

def responses(state, address):
    initial = options(state)
    data = []
    for e in sorted(initial):
        after = update(state, e)
        if FULL in after:
            data.append(dict(edit=e, boundary=True))
            continue
        new = sorted((j,b) for j,b in options(after)-initial if j != e[0] and j == address)
        data.append(dict(edit=e, new=new, copy=e[1]>0 and after[e[0]] in state))
    return data

def select(state, address):
    return [x['edit'] for x in responses(state, address) if x.get('new')]

address, = probes(left)
choices = select(left, address)
assert address == 0 and choices == [(6,1),(10,4)]
controls = [dict(site=i, proper_supersets=sum(other!=row and row&other==row for other in left),
                 gains=sorted(b for j,b in options(left) if j==i and b>0))
            for i,row in enumerate(left) if row.bit_count()==1]
def relabel(state, sites, labels):
    def label(v):
        return sum(1<<labels[k] for k in range(5) if v&(1<<k))
    out = [0]*len(state)
    for i,row in enumerate(state): out[sites[i]] = label(row)
    return tuple(out),label

orders = [tuple(range(11)),tuple(reversed(range(11)))]
for i in range(10):
    p=list(range(11));p[i],p[i+1]=p[i+1],p[i];orders.append(tuple(p))
for sites in orders:
    for labels in permutations(range(5)):
        state, transform = relabel(left, sites, labels)
        j, = probes(state)
        assert j==sites[address]
        assert set(select(state,j)) == {(sites[i],transform(b)) for i,b in choices}

continuations = []
for e in choices:
    state = update(left,e)
    continuations.append(dict(first=e, identified=probes(state),
        responses_by_probe=[[i,select(state,i)] for i in probes(state)], retained=select(state,address)))

# Run the native receipt generator with the intact pinned certificate and verifier.
initial = (10,7,3,1,4,5,14,15,22,23,11)
trees = native['completions'](packed(initial))
scope = dict(native,engine=engine,atomic_verifier=verify)
exec(compile(ast.Module(body=[s['receipt'],s['events'],s['path']],type_ignores=[]),'study.py','exec'),scope)
tree = trees[0]
receipts = []
for i,end in [(0,left),(8,right)]:
    event=(i,2,False)
    rows=packed(initial)
    assert event in native['menus'](rows)[1] and event in scope['events'](rows,tree)
    receipts.append(scope['receipt'](rows,tree,event))
    rows=native['advance'](rows,event)
    follow=(8,1,True)
    assert follow in native['menus'](rows)[1] and native['advance'](rows,follow)==packed(end)
assert [r['site'] for r in receipts]==[0,8]
def bounded(state):
    calls=[]
    def log(name,fn):
        def run(*args):
            calls.append(name)
            return fn(*args)
        return run
    env=dict(scope)
    for name,fn in [('fixture',lambda depth:packed(state))]+[(n,scope[n]) for n in ('completions','events','receipt','advance')]:
        env[name]=log(name,fn)
    exec(compile(ast.Module(body=[s['path']],type_ignores=[]),'study.py','exec'),env)
    try: env['path'](3)
    except ValueError as exc: error=str(exc)
    else: error=None
    return dict(calls=calls,error=error)

def stock_loss(state, trace):
    edits=[]
    def advance(rows,e):
        edits.append(e)
        return native['advance'](rows,e)
    env=dict(rows=packed(state),trace=trace,advance=advance,menus=native['menus'],depth=3)
    exec(worker,env)
    return edits

# Fixed matched witness from #255. The trace passed to the program is the only
# perturbed input within each child-order control.
fixed=dict(enumerate([6,8,8,11,6,8,7,11,11,11,7]))
assert fixed in native['completions'](packed(left))
def normalize(desc,prefix):
    idx,t,cols,q=encode(left,fixed,desc)
    trace=prefix.copy()
    try: path=producer.normalize(cols,t,5,q,trace=trace);status='complete'
    except producer.ConstructionFailure as ex: path=ex.path;status=type(ex.original).__name__
    assert trace[:len(prefix)]==prefix
    edits=[]
    for a,b in zip(path,path[1:]):
        if a==b: continue
        changes=[(idx[j],1<<k if b[k]>>j&1 else -(1<<k)) for k in range(5) for j in range(len(idx)) if (a[k]^b[k])>>j&1]
        if len(changes)!=1:break
        edits.append(changes[0])
        if len(edits)==2:break
    return dict(status=status, prefix=edits, path_sha=sha256(json.dumps(path).encode()).hexdigest(),
                appended_sha=sha256(json.dumps(trace[len(prefix):]).encode()).hexdigest())
history_controls=[]
for prefix in [[],*[ [dict(receipt=r)] for r in receipts ]]:
    trace=prefix.copy()
    edits=stock_loss(left,trace)
    history_controls.append(dict(normalizer=[normalize(desc,prefix) for desc in (False,True)],
                                 stock_loss_edits=edits,stock_appended=trace[len(prefix):]))
assert history_controls[0]==history_controls[1]==history_controls[2]
assert history_controls[0]['stock_loss_edits']==[]
a,b=history_controls[0]['normalizer']
assert set(a['prefix'])==set(choices) and b['prefix'][0]==(5,2)
print(json.dumps(dict(singletons=controls,identified=address,comparison=responses(left,address),
    relabelings=len(orders)*120,after_first=continuations,control_probe_sites=probes(right),
    receipt_tree=tree,initial_trees=len(trees),receipts=receipts,
    explicit_receipt_consumers=[select(left,r['site']) for r in receipts],
    stock_loss_initial=stock_loss(initial,[]), bounded_initial=bounded(initial),
    bounded_frame=bounded(left),stock_controls=history_controls),sort_keys=True,indent=2))
