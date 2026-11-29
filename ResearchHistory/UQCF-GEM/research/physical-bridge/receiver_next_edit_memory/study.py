"""Measure exact finite suffix memory and construct shortest routes on recorded edges."""
import argparse
import base64
import gzip
import hashlib
import json
from collections import defaultdict, deque
from pathlib import Path

HERE = Path(__file__).resolve().parent
PARENT = HERE.parent / "interrupted_receiver_normalization"
INPUT_SHA = {
    "baseline": "4e8736baad1f1d50923a6e00608aaddfeec22664f48c2075b326db7e6a92d69f",
    "marked": "0f088ec03c03bbdfa4d1a7ef955d636afe7d495946b515f828b9a0e6d69b85a9",
}
STOP = 255


def packed(columns):
    return sum(1 << (7 * site + j) for j, column in enumerate(columns)
               for site in range(24) if column & (1 << site))


def describe(frame):
    past, action, plan, index = frame
    return dict(plan=plan, position=index, next_code=action)


def common_length(a, b):
    for i, (x, y) in enumerate(zip(a, b)):
        if x != y:
            return i
    return min(len(a), len(b))


def memory(groups):
    conflicts = affected = max_outputs = 0
    horizon = 0
    witness = None
    unlimited = None
    for key, frames in groups.items():
        nout = len({f[1] for f in frames})
        max_outputs = max(max_outputs, nout)
        if nout == 1:
            continue
        conflicts += 1
        affected += len(frames)
        ordered = sorted(frames)
        # All strings with a fixed prefix occupy one interval in lexical order.
        for left, right in zip(ordered, ordered[1:]):
            if left[1] == right[1]:
                continue
            prefix = common_length(left[0], right[0])
            pair = [describe(left), describe(right)]
            if left[0] == right[0]:
                unlimited = pair
            elif prefix + 1 > horizon:
                horizon, witness = prefix + 1, pair
    return dict(keys=len(groups), conflicting_keys=conflicts, affected_positions=affected,
                max_outputs=max_outputs, horizon=None if unlimited else horizon,
                witness=unlimited or witness)


def edge_row(target, state, distance, successors):
    row = [target, format(state, "x"), distance, [format(v, "x") for v in sorted(successors)]]
    return (json.dumps(row, separators=(",", ":")) + "\n").encode()


def follow_fork(data, target, fork, graph, distances, nonunique_starts):
    def choices(state):
        return sorted(v for v in graph[state] if distances[v] == distances[state]-1)

    paths = []
    for first in choices(fork):
        path = [fork, first]
        while distances[path[-1]]:
            successor, = choices(path[-1])
            path.append(successor)
        paths.append(path)
    a, b = paths
    meeting = next(k for k in range(1,len(a)) if a[k] == b[k])
    assert a[meeting:] == b[meeting:]
    square = meeting == 2 and (a[1] ^ fork) == (b[1] ^ b[2]) and (b[1] ^ fork) == (a[1] ^ a[2])
    wanted = {(s,v) for path in paths for s,v in zip(path[:meeting],path[1:meeting+1])}
    refs = {}
    for i,p in enumerate(data["plans"]):
        if tuple(p["target"]) != target:
            continue
        s = packed(p["start"])
        for t,code in enumerate(base64.b64decode(p["word"])):
            v = s ^ (1 << code)
            if (s,v) in wanted:
                refs.setdefault((s,v),[i,t])
            s = v
    assert refs.keys() == wanted
    def edits(path):
        output = []
        for s,v in zip(path,path[1:]):
            code = (s ^ v).bit_length()-1
            site, slot = divmod(code,7)
            output.append(dict(code=code,site=data["names"][site],label=data["palette"][slot],
                               gain=v>s))
        return output
    return dict(first_meeting_depth=meeting, square=square, common_suffix_edits=len(a)-1-meeting,
                paths=[edits(p) for p in paths], affected_start_plans=nonunique_starts,
                edge_sources=[dict(from_hex=format(s,"x"),to_hex=format(v,"x"),plan=i,position=t)
                              for (s,v),(i,t) in sorted(refs.items())])


def graph_summary(graphs, goals, starts, data):
    graph_hash = hashlib.sha256()
    endpoints = defaultdict(set)
    summaries = []
    totals = defaultdict(int)
    branch = None
    for target, graph in sorted(graphs.items()):
        goal = goals[target]
        incoming = defaultdict(set)
        for state, successors in graph.items():
            endpoints[state].add(goal)
            for dest in successors:
                incoming[dest].add(state)
        distances = {goal: 0}
        queue = deque([goal])
        while queue:
            dest = queue.popleft()
            for state in incoming[dest]:
                if state not in distances:
                    distances[state] = distances[dest] + 1
                    queue.append(state)
        assert distances.keys() == graph.keys()
        unique = {goal: True}
        forks = 0
        fork = None
        for state in sorted(graph, key=distances.get):
            if state == goal:
                continue
            choices = sorted(v for v in graph[state] if distances[v] == distances[state]-1)
            assert choices
            if len(choices) > 1:
                forks += 1
                fork = state
                if branch is None:
                    branch = dict(target=target, holdings_hex=format(state,"x"),
                                  distance=distances[state], next_codes=[(v ^ state).bit_length()-1 for v in choices])
            unique[state] = len(choices) == 1 and unique[choices[0]]
        for state in sorted(graph):
            graph_hash.update(edge_row(target, state, distances[state], graph[state]))
        lengths = starts[target]
        assert all(distances[s] <= length for s, length, i in lengths)
        row = dict(states=len(graph), edges=sum(map(len,graph.values())), goals=1,
                   forced_next=len(graph)-1-forks, branching_next=forks, starts=len(lengths),
                   unique_shortest_starts=sum(unique[s] for s,_,i in lengths),
                   shorter_starts=sum(distances[s] < length for s,length,i in lengths))
        if fork is not None:
            assert forks == 1 and target == branch["target"]
            branch["diagnostic"] = follow_fork(data, target, fork, graph, distances,
                                               [i for s,_,i in lengths if not unique[s]])
        for k,v in row.items():
            totals[k] += v
        summaries.append(dict(target=target, goal_hex=format(goal,"x"), **row))
    return dict(targets=summaries, totals=dict(totals), sha256=graph_hash.hexdigest(),
                distinct_holdings=len(endpoints),
                holdings_with_multiple_endpoints=sum(len(v)>1 for v in endpoints.values()),
                branching_example=branch)


def analyze(key):
    raw = (PARENT/"results"/(key+".json.gz")).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == INPUT_SHA[key]
    data = json.loads(gzip.decompress(raw))
    assert data["presentation"] == key and len(data["names"]) == 24 and len(data["palette"]) == 7
    holdings = defaultdict(list)
    with_target = defaultdict(list)
    graphs = defaultdict(lambda: defaultdict(set))
    starts = defaultdict(list)
    goals = {}
    positions = 0
    for i, plan in enumerate(data["plans"]):
        target = tuple(plan["target"])
        goal = packed(plan["end"])
        assert goals.setdefault(target,goal) == goal
        state = packed(plan["start"])
        word = base64.b64decode(plan["word"], validate=True)
        starts[target].append((state,len(word),i))
        for t, action in enumerate(word + bytes([STOP])):
            record = (word[:t][::-1], action, i, t)
            holdings[state].append(record)
            with_target[state,target].append(record)
            successors = graphs[target][state]
            if action != STOP:
                assert action < 168
                dest = state ^ (1 << action)
                successors.add(dest)
                state = dest
            positions += 1
        assert state == goal
    return dict(input_sha256=INPUT_SHA[key], calls=len(data["plans"]), positions=positions,
                holdings=memory(holdings), holdings_and_target=memory(with_target),
                graph=graph_summary(graphs,goals,starts,data))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True,exist_ok=True)
    for name in INPUT_SHA:
        report = analyze(name)
        (args.output/(name+".json")).write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
        print(name, report["positions"], report["holdings"]["horizon"],
              report["holdings_and_target"]["horizon"], report["graph"]["totals"],flush=True)
