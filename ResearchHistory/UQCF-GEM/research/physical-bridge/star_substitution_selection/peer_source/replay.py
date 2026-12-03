"""One extra peer-tip membership in two ordinary v16.53 calls."""
from collections import Counter
from functools import lru_cache
from itertools import permutations
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "occupied_sibling"))
from test import BINARY, columns, edited_site, stock, table, verifier

K = 6
R = (BINARY,) * 3
TREE = (BINARY, BINARY, BINARY, R)
NODES = stock.layout(TREE)
V = NODES[0][-1]
G, H, L = NODES[V]
U, W = NODES[G]
PROTECTED = (G, U, W)


def source(extra):
    rows = [list(range(K))]
    for pair in ((0, 1), (0, 2), (1, 2)):
        rows.extend([pair, [pair[0]], [pair[1]]])
    rows.extend([[3,4,5], [3,4], [3], [4],
                 [3,5], [3], [3,5] if extra else [5],
                 [4,5], [4], [5]])
    return columns(rows, K)


@lru_cache(None)
def profile(state):
    return tuple(verifier.profile_check(TREE, K, list(state)))


@lru_cache(None)
def endpoint(q):
    return verifier.model(TREE, list(q), K)[2]


def edges(path):
    out = []
    for a, b in zip(path, path[1:]):
        v = edited_site(a, b)
        z, = [i for i in range(K) if a[i] != b[i]]
        out.append((v, z, '+' if b[z] >> v & 1 else '-'))
    return out


def audit(path, start, q, order):
    assert path[0] == start and profile(tuple(path[-1])) == q
    assert path[-1] == [endpoint(q)[order.index(j)] for j in range(K)]
    assert all(sum(abs(r - t) for r, t in zip(profile(tuple(s)), q)) <= 1 for s in path)
    return edges(path)


def traced(start, order):
    q = profile(tuple(start))
    visits, reads, root_words = [], [], []

    def watch(frame, event, arg):
        if event != "call":
            return
        if frame.f_code is stock.lift_root_path.__code__:
            a = frame.f_locals
            root_words.append([[sorted(row) for row in step] for step in a["root_path"]])
        if frame.f_code is not stock.normalize.__code__:
            return
        parent = frame.f_back
        a = parent.f_locals
        if parent.f_code.co_name == "child_call" and a["c"] == V:
            outer_path = parent.f_back.f_locals["path"]
            visits.append(len(outer_path)-1)
        if parent.f_code is stock._normalize.__code__ and a["t"] == R and a["c"] == a["children"][0]:
            outer_labels = parent.f_back.f_back.f_locals["labels"]
            reads.append((tuple(a["chosen"]), outer_labels[a["anchor"]],
                          tuple(outer_labels[j] for j in a["labels"])))

    previous = sys.getprofile()
    try:
        sys.setprofile(watch)
        path = stock.normalize(start, TREE, K, list(q), order)
    finally:
        sys.setprofile(previous)
    assert len(visits) == len(reads) == 2 and len(root_words) == 1
    return path, visits, reads, root_words[0]


def owners(path):
    parent = {c:v for v, cs in enumerate(NODES) for c in cs}
    initial = table(path[0], len(NODES))
    original = [(v,z) for v in PROTECTED for z in initial[v]]
    location = [v for v,z in original]
    history = [tuple(location)]
    for v,z,op in edges(path):
        if op == '-':
            for i,(_,role) in enumerate(original):
                if location[i] == v and role == z:
                    location[i] = parent[v]
        history.append(tuple(location))
    return original, history


def run_panel():
    starts = [source(extra) for extra in (False, True)]
    qs = [profile(tuple(s)) for s in starts]
    assert sum((a^b).bit_count() for a,b in zip(*starts)) == 1
    assert sum(a != b for a,b in zip(*qs)) == 1
    count, example = Counter(), None
    for order in permutations(range(K)):
        runs = [traced(s, order) for s in starts]
        (p, vp, rp, word), (t, vt, rt, other_word) = runs
        assert word == other_word and rp[0] == rt[0]
        es = [audit(data[0], s, q, order) for data,s,q in zip(runs, starts, qs)]
        root_edits = [[e for e in seq if e[0] in NODES[0]] for seq in es]
        assert root_edits[0] == root_edits[1]
        i, j = vp[1], vt[1]
        prior = [[e for e in seq[:b] if e[0] in PROTECTED] for seq,b in zip(es,(i,j))]
        assert prior[0] == prior[1]
        states = [table(path[b], len(NODES)) for path,b in ((p,i),(t,j))]
        assert all(states[0][s] == states[1][s] for s in (*PROTECTED, V))
        a, = states[0][U]
        b, = states[0][W]
        assert set(states[0][G]) == {a,b}
        assert set(states[0][G]) & set(states[0][H]) == {a}
        assert not set(states[1][G]) & set(states[1][H])
        assert states[1][G] == states[1][L]
        first = min((a,b), key=order.index)
        assert rp[1] == ((0,1), a, (a,b))
        assert rt[1] == ((0,2), first, (first,(b if first == a else a)))
        ends = [table(path[-1], len(NODES)) for path in (p,t)]
        assert all(ends[0][s] == ends[1][s] for s in PROTECTED)
        assert ends[0] != ends[1]
        different = a != first
        later = [[e for e in seq[k:] if e[0] in PROTECTED] for seq,k in zip(es,(i,j))]
        assert different == (later[0] != later[1])
        keys, hp = owners(p)
        kt, ht = owners(t)
        assert keys == kt and hp[i] == ht[j]
        assert hp[-1] == ht[-1] or different
        count['paired_orders'] += 1
        count['different_selected_pair'] += rp[1][0] != rt[1][0]
        count['different_read_role_and_receiver_edits'] += different
        count['different_terminal_protected_owners'] += hp[-1] != ht[-1]
        count['new_role_2_at_G_H_read'] += a == 2
        count['new_role_2_replaced_at_read'] += a == 2 and different
        count['role_2_replaced_and_terminal_mark'] += a == 2 and different and hp[-1] != ht[-1]
        if a == 2 and different and hp[-1] != ht[-1] and example is None:
            branches = []
            for run, ed, q, terminal_owners in zip(runs, es, qs, (hp[-1],ht[-1])):
                path, visits, reads, _ = run
                assert path == stock.normalize(path[0], TREE, K, list(q), order)
                verifier.path_check(TREE, K, list(q), path, path[0], [endpoint(q)[order.index(z)] for z in range(K)])
                entry = visits[-1]
                rows = table(path[entry], len(NODES))
                branches.append(dict(profile=q, read_frames=visits, reads=reads,
                    boundary={v:rows[v] for v in (V,G,U,W,H,L)},
                    peer_root_edits_before_read=[(s+1,e) for s,e in enumerate(ed[:entry]) if e[0]==H],
                    role_2_gains_losses_before_read=[(s+1,e) for s,e in enumerate(ed[:entry]) if e[1]==2 and e[0] in (V,G,H,L)],
                    protected_edits_after_read=[e for e in ed[entry:] if e[0] in PROTECTED],
                    protected_terminal_rows=[table(path[-1],len(NODES))[v] for v in PROTECTED],
                    owners_at_return=terminal_owners, steps=len(ed)))
            example=dict(order=order, source_difference=[NODES[H][1],3,'+'], originals=keys,
                         common_pre_read_owners=hp[i], branches=branches, root_word=word)
    return dict(nodes=NODES, counts=count, example=example)


if __name__ == "__main__":
    print(json.dumps(run_panel(), indent=2, sort_keys=True))
