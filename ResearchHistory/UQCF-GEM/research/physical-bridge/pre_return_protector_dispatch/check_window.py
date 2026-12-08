"""Trace the stock loss worker inside the registered #249 pre-return window."""
import ast
from collections import Counter, deque
from functools import cache
from hashlib import sha256
import json
from pathlib import Path
import sys

prior, archive = map(Path, sys.argv[1:])
assert sha256((prior / "check.py").read_bytes()).hexdigest() == "1f1f1dffe9cca942e258081dc093e0d2fc58525a9df9aa5b27cc11d3d0155ad8"
sys.path.insert(0, str(prior))
from check import bits, guard, menu, update

def functions(name, digest):
    data = (archive/name).read_bytes()
    assert sha256(data).hexdigest() == digest
    return {f.name:f for f in ast.parse(data).body if isinstance(f, ast.FunctionDef)}

u = functions("unbounded.py", "25914db0c9fbdc23021ffa4b14800965988bcacc6b25cc70976becc6a34ca4ac")
s = functions("study.py", "ededfe394f4a25e16e33525d35404adcc40c8e2f8c0c6ec00413d42ae4823a88")
def code(nodes):
    return compile(ast.Module(body=nodes,type_ignores=[]), "hashed-archive", "exec")
native = {"Counter": Counter}
exec(code([u["menus"], s["advance"], s["completions"]]), native)
loop, = [n for n in ast.walk(u["main"]) if isinstance(n, ast.While)]
run_loop = code([loop])
full, x, z = 31, 2, 8
protector, receiver, source_z = (2,-x), (1,-x), (0,-z)
initial = (10,7,3,1,4,5,14,15,22,23,11)
left = update(update(initial,(0,-x)),(8,1))
right = update(update(initial,(8,-x)),(8,1))

def packed(state):
    return {i:frozenset(bits(row)) for i,row in enumerate((*state,full))}
def unpack(rows):
    return tuple(sum(rows[i]) for i in range(len(rows)-1))
def sign(event):
    i,b,gain = event
    return i,b if gain else -b
@cache
def moves(state):
    archived = frozenset(map(sign,native["menus"](packed(state))[1]))
    assert archived == menu(state,full)
    return archived
def inside(state):
    return bool(state[0]&z) and not state[0]&x and source_z not in moves(state)
def replay(state, edits):
    for edit in edits:
        assert edit in moves(state)
        rows = native["advance"](packed(state),(edit[0],abs(edit[1]),edit[1]>0))
        state = update(state, edit)
        assert state == unpack(rows)
    return state
def dispatch(state):
    events = []
    def advance(rows, edit):
        events.append(sign(edit))
        return native["advance"](rows,edit)
    ns = {"rows":packed(state),"depth":3,"menus":native["menus"],"advance":advance,"trace":[]}
    exec(run_loop,ns)
    assert replay(state,events)==unpack(ns["rows"])
    return {"edits":events, "signed_menu_sizes":[v["universal_count"] for v in ns["trace"]],
            "loss_counts":[len(v["universal_losses"]) for v in ns["trace"]], "end":unpack(ns["rows"])}
assert replay(initial,[(0,-x),(8,1)]) == left
assert replay(initial,[(8,-x),(8,1)]) == right

parents = {left:None}
queue = deque([left])
cap = 100000
clipped = False
witness = {}
counts = Counter()
edges = {}
def path(state):
    backward = []
    while parents[state] is not None:
        state,edit = parents[state]
        backward.append(edit)
    return list(reversed(backward))

def save(key,state,extra=()):
    if key not in witness:
        steps = path(state)+list(extra)
        end = replay(left,steps)
        witness[key] = {"path":steps,"end":end}

while queue:
    state = queue.popleft()
    opts = moves(state)
    losses = {e for e in opts if e[1]<0}
    kind = "unique_signed" if opts=={protector} else "unique_loss" if losses=={protector} else "neither"
    counts[kind] += 1
    if kind!="neither":
        save(kind,state)
    if not opts:
        save("quiet",state)
    successors = []
    for edit in sorted(opts):
        nxt = update(state,edit)
        if edit==protector:
            counts["protector_edges"] += 1
        elif full in nxt:
            counts["boundary_edges"] += 1
            save("boundary",state,[edit])
        elif not inside(nxt):
            counts["ordinary_closures"] += 1
            save("closure",state,[edit])
        else:
            successors.append(nxt)
            if (edit[0],-edit[1]) in moves(nxt):
                save("two_move_cycle",state,[edit,(edit[0],-edit[1])])
            if nxt not in parents:
                if len(parents)==cap:
                    clipped = True
                else:
                    parents[nxt] = (state,edit)
                    queue.append(nxt)
    edges[state]=successors

# Ordinary cycle existence in the finite visited graph (even if no two-step witness).
degree = Counter({v:0 for v in parents})
for children in edges.values():
    degree.update(v for v in children if v in parents)
roots = deque(v for v in parents if degree[v]==0)
removed=0
while roots:
    removed+=1
    for w in edges[roots.popleft()]:
        if w in parents:
            degree[w]-=1
            if not degree[w]:
                roots.append(w)
cycle = removed<len(parents)
assert "two_move_cycle" not in witness or cycle
for kind in ("unique_signed","unique_loss"):
    if kind not in witness:
        continue
    item = witness[kind]
    item["worker"] = dispatch(item["end"])
    assert item["worker"]["edits"][0] == protector
    other = right
    for e in item["path"]:
        if e not in moves(other):
            item["control_first_illegal"] = e
            break
        other = replay(other,[e])
    else:
        item["control_worker"] = dispatch(other)
def all_loss_orders(start):
    outcomes = Counter()
    endpoints = set()
    steps = {name:Counter() for name in ("P","R","S")}
    labels = {protector:"P", receiver:"R", source_z:"S"}
    def visit(state, history):
        losses = sorted(e for e in moves(state) if e[1]<0)
        if losses:
            for e in losses:
                visit(update(state,e),history+[e])
        else:
            endpoints.add(state)
            outcomes["".join(labels[e] for e in history if e in labels) or "none"] += 1
            for i,e in enumerate(history,1):
                if e in labels:
                    steps[labels[e]][i] += 1
    visit(start,[])
    return {"paths":sum(outcomes.values()),"endpoints":len(endpoints),"event_orders":outcomes,
            "event_steps":steps}

ready = [state for state in parents if {e for e in moves(state) if e[1]<0}=={protector}]
groups = Counter()
cascade = None
for state in ready:
    run = dispatch(state)
    assert run["edits"][0]==protector
    releases = receiver in run["edits"]
    groups["releases_receiver" if releases else "no_receiver_release"] += 1
    if releases and cascade is None:
        steps = path(state)
        other = right
        control = {}
        for i,e in enumerate(steps):
            if e not in moves(other):
                control = {"first_illegal":e,"step":i+1}
                break
            other = replay(other,[e])
        else:
            control = {"worker":dispatch(other)}
        cascade = {"preparation":steps,"state":state,"worker":run,
                   "competing_signed_edits":sorted(moves(state)-{protector}), "control":control}
supplement = {"all_ready_workers":groups,"shortest_cascade":cascade,
              "loss_orders":[all_loss_orders(left),all_loss_orders(right)]}

factorial = []
for src in (8,10):
    for site8 in (21,23):
        state = (src,*left[1:8],site8,*left[9:])
        blockers = [i for i,row in guard(state,6)[1] if row & x]
        record = {"source":src,"site8":site8,"blockers":blockers,"receiver_guard":guard(state,1),
                  "initial_menu":sorted(moves(state)),"initial_worker":dispatch(state)}
        for e in ((6,-2),(10,4)):
            if e not in moves(state):
                record["first_illegal"]=e
                break
            state=replay(state,[e])
        else:
            record["prepared_worker"]=dispatch(state)
        factorial.append(record)
print(json.dumps({"two_site_controls":factorial,"followup":supplement,"left":left, "right":right, "initial_workers":[dispatch(left),dispatch(right)],
    "initial_bounded_tree_counts":[len(native["completions"](packed(v))) for v in (left,right)],
    "states":len(parents), "clipped":clipped, "counts":counts, "cycle":cycle,"witness":witness},indent=2))
