"""Verify full sliding windows and solve distance equations from the parent holdings paths."""
import argparse
import gzip
import hashlib
import importlib.util
import json
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
PARENT = HERE.parent / "interrupted_receiver_normalization"
MANIFEST_SHA = "e58256cb1249cc8295bba9910fb3c717d82aff4b54269d106645c97d678c378d"
SPEC = importlib.util.spec_from_file_location("parent_audit", PARENT / "audit.py")
parent = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(parent)


@lru_cache(maxsize=120000)
def encode(cols):
    # Transpose seven column masks into one string of 24 seven-bit site rows.
    rows = [int("".join(str(col >> i & 1) for col in reversed(cols)),2) for i in range(24)]
    return int("".join(format(r, "07b") for r in reversed(rows)),2)


def read_gz(path):
    return json.loads(gzip.decompress(path.read_bytes()))


def load_inputs(key):
    manifest = (PARENT / "SHA256SUMS").read_bytes()
    assert hashlib.sha256(manifest).hexdigest() == MANIFEST_SHA
    for line in manifest.decode().splitlines():
        digest, name = line.split("  ",1)
        assert hashlib.sha256((PARENT/name).read_bytes()).hexdigest() == digest
    parent.check_input()
    data = read_gz(PARENT/"results"/(key+".json.gz"))
    fixture = read_gz(parent.BASE/"results"/(parent.ARCHIVES[key]+".json.gz"))
    audit = parent.Audit(data,fixture)
    audit.validate_plans()
    paths = [[encode(state) for state in path] for path in audit.paths]
    words = [bytes((s^v).bit_length()-1 for s,v in zip(path,path[1:])) for path in paths]
    targets = [tuple(p["target"]) for p in data["plans"]]
    return data,paths,words,targets


def descriptor(paths, words, targets, with_target, h, plan, t):
    return (paths[plan][t], targets[plan] if with_target else (), words[plan][max(0,t-h):t])


def action(words, i, t):
    return words[i][t] if t < len(words[i]) else 255


def window(paths,words,targets,with_target,h,descriptive=False):
    masks = {}
    counts = Counter()
    for i,path in enumerate(paths):
        for t in range(len(path)):
            key = descriptor(paths,words,targets,with_target,h,i,t)
            bit = 1 << action(words,i,t)
            old = masks.get(key,0)
            if not descriptive and old and old != bit:
                return False
            masks[key] = old | bit
            if descriptive:
                counts[key] += 1
    if not descriptive:
        return True
    conflicts = [k for k,m in masks.items() if m.bit_count()>1]
    return dict(keys=len(masks),conflicting_keys=len(conflicts),
                affected_positions=sum(counts[k] for k in conflicts),
                max_outputs=max(v.bit_count() for v in masks.values()))


def verify_witness(result, paths, words, targets, with_target):
    h = result["horizon"]
    if h == 0:
        assert result["witness"] is None
        return
    seen = []
    outputs = []
    for item in result["witness"]:
        i,t = item["plan"],item["position"]
        assert 0 <= i < len(paths) and 0 <= t < len(paths[i])
        assert item["next_code"] == action(words,i,t)
        seen.append(descriptor(paths,words,targets,with_target,h-1,i,t))
        outputs.append(item["next_code"])
    assert len(seen) == 2 and seen[0] == seen[1] and outputs[0] != outputs[1]


def verify_memory(result, paths, words, targets, with_target):
    measured = window(paths,words,targets,with_target,0,True)
    assert all(result[k] == v for k,v in measured.items())
    assert isinstance(result["horizon"],int) and result["horizon"] >= 0
    assert window(paths,words,targets,with_target,result["horizon"])
    verify_witness(result,paths,words,targets,with_target)


def require_bellman(distance,edges,goal):
    assert distance.keys() == edges.keys() and distance[goal] == 0
    for state,succ in edges.items():
        if state != goal:
            assert distance[state] > 0 and distance[state] == 1 + min(distance[v] for v in succ)


def verify_branch(sample, q, goal, graph, distance, nonunique, paths, targets, data):
    state = int(sample["holdings_hex"],16)
    assert tuple(sample["target"]) == q and sample["distance"] == distance[state]
    d = sample["diagnostic"]
    assert d["affected_start_plans"] == nonunique
    traces = []
    for edits in d["paths"]:
        trace = [state]
        for edit in edits:
            code = 7*data["names"].index(edit["site"]) + data["palette"].index(edit["label"])
            assert code == edit["code"]
            v = trace[-1] ^ (1<<code)
            assert v in graph[trace[-1]] and distance[v]+1 == distance[trace[-1]]
            assert edit["gain"] == bool(v & (1<<code))
            trace.append(v)
        assert trace[-1] == goal
        traces.append(trace)
    a,b = traces
    possible = {v for v in graph[state] if distance[v] == distance[state]-1}
    assert {a[1],b[1]} == possible and a[1] != b[1]
    assert sorted(sample["next_codes"]) == sorted((v^state).bit_length()-1 for v in possible)
    meeting = next(i for i in range(1,len(a)) if a[i] == b[i])
    assert meeting == d["first_meeting_depth"] and a[meeting:] == b[meeting:]
    assert d["common_suffix_edits"] == len(a)-meeting-1
    assert d["square"] == (meeting == 2 and a[2] == a[1]^b[1]^state)
    expected = {(p[i],p[i+1]) for p in traces for i in range(meeting)}
    checked = set()
    for ref in d["edge_sources"]:
        i,t = ref["plan"],ref["position"]
        assert targets[i] == q
        edge = tuple(paths[i][t:t+2])
        assert edge == (int(ref["from_hex"],16),int(ref["to_hex"],16))
        assert edge not in checked
        checked.add(edge)
    assert expected == checked


def verify_graph(result, paths, targets, data):
    groups = defaultdict(list)
    for i,q in enumerate(targets):
        groups[q].append(i)
    published = {tuple(r["target"]):r for r in result["targets"]}
    assert len(published) == len(result["targets"]) and groups.keys() == published.keys()
    goals_by_state = defaultdict(set)
    digest = hashlib.sha256()
    totals = Counter()
    branch_states = []
    for q, indices in sorted(groups.items()):
        edges = defaultdict(set)
        goal, = {paths[i][-1] for i in indices}
        for i in indices:
            path = paths[i]
            edges[path[-1]]
            for state,v in zip(path,path[1:]):
                edges[state].add(v)
        # Relax each complete archived path backwards until no distance changes.
        infinity = sum(len(paths[i]) for i in indices)+1
        distance = dict.fromkeys(edges,infinity)
        distance[goal] = 0
        changed = True
        while changed:
            changed = False
            for i in indices:
                path = paths[i]
                for t in range(len(path)-2,-1,-1):
                    u,v = path[t],path[t+1]
                    if distance[u] > 1+distance[v]:
                        distance[u] = 1+distance[v]
                        changed = True
        require_bellman(distance,edges,goal)
        route_counts = {goal:1}
        forced = branches = 0
        for state in sorted(edges,key=distance.get):
            if state == goal:
                continue
            valid = [v for v in edges[state] if distance[v]+1 == distance[state]]
            route_counts[state] = sum(route_counts[v] for v in valid)
            if len(valid)==1:
                forced += 1
            else:
                branches += 1
                branch_states.append((q,state))
        nonunique = [i for i in indices if route_counts[paths[i][0]]>1]
        if branches:
            assert branches == 1 and route_counts[int(result["branching_example"]["holdings_hex"],16)] == 2
            verify_branch(result["branching_example"],q,goal,edges,distance,nonunique,paths,targets,data)
        for state in sorted(edges):
            goals_by_state[state].add(goal)
            row = [list(q),hex(state)[2:],distance[state],[hex(v)[2:] for v in sorted(edges[state])]]
            digest.update(json.dumps(row,separators=(",",":")).encode()+b"\n")
        row = dict(states=len(edges),edges=sum(map(len,edges.values())),goals=1,
                   forced_next=forced,branching_next=branches,starts=len(indices),
                   unique_shortest_starts=len(indices)-len(nonunique),
                   shorter_starts=sum(distance[paths[i][0]] < len(paths[i])-1 for i in indices))
        assert published[q] == dict(target=list(q),goal_hex=hex(goal)[2:],**row)
        totals.update(row)
    assert result["sha256"] == digest.hexdigest() and result["totals"] == totals
    assert result["distinct_holdings"] == len(goals_by_state)
    assert result["holdings_with_multiple_endpoints"] == sum(len(v)>1 for v in goals_by_state.values())
    assert len(branch_states) == int(result["branching_example"] is not None)


def must_reject(check):
    try:
        check()
    except AssertionError:
        return
    raise RuntimeError("Corrupt control was accepted")


def verify_native(folder, data, marked):
    result = json.loads((folder/"native.json").read_text())
    sample = marked["graph"]["branching_example"]
    fixture = read_gz(parent.BASE/"results"/(parent.ARCHIVES["marked"]+".json.gz"))
    checker = parent.Audit(data,fixture)
    start = int(sample["holdings_hex"],16)
    goal = start
    diagnostic = sample["diagnostic"]
    for edit in diagnostic["paths"][0][:diagnostic["first_meeting_depth"]]:
        goal ^= 1 << edit["code"]
    assert result["target"] == sample["target"]
    assert int(result["fork_hex"],16) == start and int(result["reunion_hex"],16) == goal
    difference = {i for i in range(168) if (start^goal) & (1<<i)}
    assert len(difference) == result["hamming"] == diagnostic["first_meeting_depth"]
    assert len(result["first"]) == len(difference) and {x["code"] for x in result["first"]} == difference

    def valid(state):
        cols = tuple(sum(((state>>(7*v+j))&1)<<v for v in range(24)) for j in range(7))
        try:
            _, profile = checker.info(cols)
        except AssertionError:
            return False
        return sum(abs(a-b) for a,b in zip(profile,sample["target"])) <= 1

    def completion(row, prefix):
        edits = row["edits"]
        assert row["status"] == "witness" and edits[:len(prefix)] == prefix
        assert len(edits) == len(difference) and set(edits) == difference
        state = start
        for bit in edits:
            state ^= 1<<bit
            assert valid(state)
        assert state == goal

    for row in result["first"]:
        code = row["code"]
        v,j = divmod(code,7)
        assert [row["site"],row["label"]] == [checker.names[v],checker.palette[j]]
        assert row["gain"] == bool(goal & (1<<code))
        if valid(start ^ (1<<code)):
            completion(row,[code])
        else:
            assert row["status"] == "inadmissible"
    first = [p[0]["code"] for p in diagnostic["paths"]]
    squares = result["original_first_pair"]
    assert len(squares) == 2
    for row,order in zip(squares,[first,list(reversed(first))]):
        assert row["prefix"] == order
        completion(row,order)
    assert valid(start ^ (1<<first[0]) ^ (1<<first[1]))
    must_reject(lambda:completion(squares[0],list(reversed(first))))
    expected = []
    for v, name in enumerate(checker.names):
        for j, label in enumerate(checker.palette):
            code = 7*v+j
            after = start ^ (1<<code)
            if valid(after):
                expected.append(dict(code=code,site=name,label=label,gain=after>start))
    assert result["admissible_first_edits_without_endpoint"] == expected


def verify(key,folder):
    report = json.loads((folder/(key+".json")).read_text())
    data,paths,words,targets = load_inputs(key)
    assert report["input_sha256"] == hashlib.sha256((PARENT/"results"/(key+".json.gz")).read_bytes()).hexdigest()
    assert report["calls"] == len(paths) and report["positions"] == sum(map(len,paths))
    for name,with_target in [("holdings",False),("holdings_and_target",True)]:
        verify_memory(report[name],paths,words,targets,with_target)
    verify_graph(report["graph"],paths,targets,data)
    if key == "marked":
        verify_native(folder,data,report)
        print("Native first-move census, both square paths and false-prefix rejection verified")
    sample = report["holdings_and_target"]
    def false_length():
        assert window(paths,words,targets,True,sample["horizon"]-1)
    must_reject(false_length)
    false_action = [dict(item) for item in sample["witness"]]
    false_action[0]["next_code"] ^= 1
    must_reject(lambda:verify_witness(dict(sample,witness=false_action),paths,words,targets,True))
    # Use a real validated primitive edge as a one-edge test for the distance checker.
    i = next(i for i,p in enumerate(paths) if len(p)>1)
    u,v = paths[i][:2]
    must_reject(lambda:require_bellman({u:2,v:0},{u:{v},v:set()},v))
    print(key, len(paths), "plans verified; all three deliberate corruptions rejected",flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    p = argparse.ArgumentParser()
    p.add_argument("results",type=Path)
    args = p.parse_args()
    for filename, digest in {
        "PLAN.md":"698a09e64b70a428685c5602b3a0c6c04443be5841bf414e8d6919485abfdb9e",
        "FORK_PLAN.md":"a14dfa2d35c9627e8b44070e834e3f9380a04480d68143cc6146f5c19573cc01",
        "NATIVE_PLAN.md":"bfad02abd005cd8fa851e970973381f4c5b6bfbcf50b2856cc1d3c0711750985",
    }.items():
        assert hashlib.sha256((HERE/filename).read_bytes()).hexdigest() == digest
    for key in ("baseline","marked"):
        verify(key,args.results)
