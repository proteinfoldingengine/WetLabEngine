#!/usr/bin/env python3
"""Independent finite mathematics; no primary/original scientific imports.

States are enumerated through nonempty vertex supports, not producer view
products. Edges use pairwise set differences, components use union-find, and
barriers use Floyd--Warshall over the min/max semiring. Star paths use a closed
substitution schedule: align the extra palette label, then correct the
remaining positions in increasing order. This avoids the original loop's
missing-label dispatcher. For two-label singleton assignments its deficit
branch selects exactly the least remaining mismatch.
"""

import argparse
import hashlib
import itertools
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SOURCE_COMMIT = "0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8"
SCOPE_COMMIT = "498137240ec2ee525bacf4093a9ff6c5e370e4f3"
MANIFEST_SHA256 = "b18467c2f89e999fe3ef708c18252fe2faef06a9e3e679224a8663fa58c1219e"
SCOPE_SHA256 = "f3025dc3e2188bda97ef5b0b70a76421838b89ac24f6d114f3d041c019624832"
STAR = (-1, 0, 0, 0)
SIX = (-1, 0, 0, 0, 1, 1)
PERMUTATIONS = tuple(itertools.permutations(range(3)))


class VerificationError(ValueError):
    pass


def need(condition, message):
    if not condition:
        raise VerificationError(message)


def compact(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


def same(actual, expected, label):
    # JSON comparison also distinguishes booleans/floats from exact integers.
    need(compact(actual) == compact(expected), label + ": exact value mismatch")


def keys(value, expected, label):
    need(type(value) is dict and set(value) == set(expected), label + ": exact schema")


def load_json(path):
    def pairs(items):
        out = {}
        for key, value in items:
            need(key not in out, "duplicate JSON key: " + key)
            out[key] = value
        return out

    def constant(value):
        raise VerificationError("nonfinite JSON scalar: " + value)

    try:
        return json.loads(path.read_text(), object_pairs_hook=pairs, parse_constant=constant)
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise VerificationError("invalid JSON: " + path.name) from exc


def provenance():
    manifest_path = ROOT / "SOURCE_MANIFEST.json"
    need(hashlib.sha256(manifest_path.read_bytes()).hexdigest() == MANIFEST_SHA256,
         "source manifest immutable identity")
    need(hashlib.sha256((ROOT / "SCOPE.md").read_bytes()).hexdigest() == SCOPE_SHA256,
         "prospective scope immutable identity")
    manifest = load_json(manifest_path)
    same(manifest.get("source_commit"), SOURCE_COMMIT, "manifest source commit")
    entries = manifest.get("files")
    need(type(entries) is list and len(entries) == 59, "source manifest coverage")
    names = set()
    for item in entries:
        original = item["original_path"]
        prefix = "ResearchHistory/UQCF-GEM/demos/"
        need(type(original) is str and original.startswith(prefix), "original source namespace")
        local = "source/" + original[len(prefix):]
        same(item["file"], local, "canonical source path")
        need(original not in names, "duplicate original source identity")
        names.add(original)
        same(item["source_commit"], SOURCE_COMMIT, "per-file source commit")
        raw = (ROOT / local).read_bytes()
        git_blob = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
        same(git_blob, item["git_blob"], "original Git blob: " + local)
        same(hashlib.sha256(raw).hexdigest(), item["sha256"], "original SHA-256: " + local)
        same(len(raw), item["bytes"], "original byte count: " + local)
    return len(entries)


def vertices(mask, n):
    return {i for i in range(n) if mask & (1 << i)}


def profile(p, k, state):
    need(type(state) is list and len(state) == k, "native state shape")
    n = len(p)
    need(all(type(x) is int and 0 < x < (1 << n) for x in state), "native state integer domain")
    sets = [vertices(x, n) for x in state]
    need(all(0 in x for x in sets), "native retained root")
    need(all(p[v] in x for x in sets for v in x if v), "native ancestor closure")
    need(set.union(*sets) == set(range(n)), "native state cover")
    result = []
    for parent in range(n):
        children = {v for v in range(1, n) if p[v] == parent}
        if not children:
            result.append(0)
            continue
        valid_sizes = []
        for mask in range(1, 1 << k):
            selected = set.union(*(sets[j] for j in range(k) if mask & (1 << j)))
            if children <= selected:
                valid_sizes.append(mask.bit_count())
        result.append(min(valid_sizes))
    return result


def state_from_supports(supports, k):
    # Root has every label. The supplied supports are the ordered star leaves.
    return [1 + sum(1 << (i + 1) for i, support in enumerate(supports)
                    if support & (1 << label)) for label in range(k)]


def supports_from_state(state, n):
    return [sum(1 << j for j, view in enumerate(state) if view & (1 << v))
            for v in range(n)]


def incidence(before, after):
    need(type(before) is list and type(after) is list and len(before) == len(after),
         "incidence endpoint shape")
    differences = []
    for j, (left, right) in enumerate(zip(before, after)):
        need(type(left) is int and type(right) is int, "incidence endpoint types")
        changed = left ^ right
        for node in range(changed.bit_length()):
            if changed & (1 << node):
                differences.append({"view": j, "node": node,
                                    "direction": "gain" if right & (1 << node) else "loss"})
    need(len(differences) == 1 and differences[0]["node"] != 0, "single native incidence move")
    return differences[0]


def independent_receipt(p, before, after):
    k = len(before)
    qb = profile(p, k, before)
    qa = profile(p, k, after)
    edit = incidence(before, after)
    need(edit["direction"] == "loss", "atomic receipt must be a loss")
    source, leaf = edit["view"], edit["node"]
    before_sets = [vertices(x, len(p)) for x in before]
    after_sets = [vertices(x, len(p)) for x in after]
    need(not any(p[v] == leaf for v in before_sets[source] if v), "atomic removed node must be a local leaf")
    parent = p[leaf]
    children = {v for v in range(1, len(p)) if p[v] == parent}
    old_minima = []
    for mask in range(1, 1 << k):
        if mask.bit_count() != qb[parent]:
            continue
        chosen = [j for j in range(k) if mask & (1 << j)]
        if children <= set.union(*(before_sets[j] for j in chosen)):
            old_minima.append(chosen)
    triggered = bool(old_minima) and all(
        not children <= set.union(*(after_sets[j] for j in chosen)) for chosen in old_minima)
    hb, ha = max([1] + qb), max([1] + qa)
    return {"version": "16.26", "genesis": "v16.26-common-genesis",
            "parents": list(p), "before": [sorted(x) for x in before_sets],
            "after": [sorted(x) for x in after_sets], "index": source, "leaf": leaf,
            "parent": parent, "tau_before": qb[parent], "tau_after": qa[parent],
            "h_before": hb, "h_after": ha, "delta_h": ha - hb, "trigger": triggered}


def all_losses(p, states):
    result = []
    for edit, (before, after) in enumerate(zip(states, states[1:]), 1):
        if incidence(before, after)["direction"] == "loss":
            result.append({"edit": edit, "receipt": independent_receipt(p, before, after)})
    return result


def closed_star_path(initial, target, k, r):
    """Independent schedule on the two explicitly frozen support domains."""
    current = list(initial)
    route = [state_from_supports(current, k)]

    def substitute(position, desired):
        old = current[position]
        need(old != desired, "closed schedule nonidentity substitution")
        current[position] = old | desired
        route.append(state_from_supports(current, k))
        current[position] = desired
        route.append(state_from_supports(current, k))

    if r == 1:
        need(len(set(target)) == 1 and target[0].bit_count() == 1, "stop target domain")
        keep = target[0]
        need(all(s & keep for s in current), "stop common target label")
        for i in range(len(current)):
            for label in range(k):
                bit = 1 << label
                if current[i] & bit and bit != keep:
                    current[i] -= bit
                    route.append(state_from_supports(current, k))
        same(current, list(target), "stop normalization target")
        return {"states": route, "zero_prefix": 0, "zero_suffix": 0}

    need(r == 2 and len(set(initial)) == len(set(target)) == 2,
         "two-label singleton endpoint domain")
    need(all(s.bit_count() == 1 for s in initial + target), "singleton endpoint supports")
    extra_old = set(initial) - set(target)
    extra_new = set(target) - set(initial)
    need(len(extra_old) == len(extra_new) and len(extra_old) <= 1, "frozen three-label palette domain")
    if extra_old:
        old, new = next(iter(extra_old)), next(iter(extra_new))
        positions = [i for i, value in enumerate(initial) if value == old]
        for i in positions:
            substitute(i, new)
    # With exactly two target labels, a one-label deficit makes precisely the
    # positions requiring the absent target label the remaining mismatches.
    positions = [i for i, value in enumerate(current) if value != target[i]]
    for i in positions:
        substitute(i, target[i])
    same(current, list(target), "closed schedule endpoint")
    return {"states": route, "zero_prefix": 0, "zero_suffix": 0}


def path_semantics(p, k, q, a, b, proof):
    keys(proof, {"states", "zero_prefix", "zero_suffix"}, "path proof")
    states = proof["states"]
    need(type(states) is list and bool(states), "nonempty native path")
    same(states[0], a, "native path initial endpoint")
    same(states[-1], b, "native path target endpoint")
    pre, suf = proof["zero_prefix"], proof["zero_suffix"]
    need(type(pre) is int and type(suf) is int and pre >= 0 and suf >= 0
         and pre + suf < len(states), "native normalization lengths")
    for i, state in enumerate(states):
        observed = profile(p, k, state)
        need(sum(abs(x - y) for x, y in zip(observed, q)) <= 1, "native unit profile deviation")
        if i <= pre or i >= len(states) - 1 - suf:
            same(observed, q, "native zero-cost normalization profile")
        if i:
            incidence(states[i - 1], state)


def classify(p, k, q, a, b):
    descendants = []
    for root in range(len(p)):
        subset = {root}
        while True:
            enlarged = subset | {v for v in range(1, len(p)) if p[v] in subset}
            if enlarged == subset:
                break
            subset = enlarged
        descendants.append(subset)
    active = {v for v, value in enumerate(q) if value >= 2}
    saturated = {v for v in active if q[v] == k}
    rows = []
    for child in range(1, len(p)):
        parent = p[child]
        if parent not in active or not descendants[child] & active:
            continue
        rows.append({"parent": parent, "child": child,
                     "saturated": sorted(descendants[child] & saturated),
                     "restricted": [not all(x & (1 << child) for x in state) for state in (a, b)]})
    return {"sc": all(row["saturated"] for row in rows),
            "endpoint_full": all(not any(row["restricted"]) for row in rows), "edges": rows}


class DisjointSets:
    def __init__(self, values):
        self.parent = {x: x for x in values}

    def root(self, x):
        while self.parent[x] != x:
            x = self.parent[x]
        return x

    def join(self, x, y):
        x, y = self.root(x), self.root(y)
        if x != y:
            self.parent[max(x, y)] = min(x, y)

    def groups(self):
        groups = {}
        for x in self.parent:
            groups.setdefault(self.root(x), []).append(x)
        return sorted((sorted(xs) for xs in groups.values()), key=lambda xs: xs[0])


def connected_components(allowed, edges):
    allowed = set(allowed)
    structure = DisjointSets(allowed)
    for a, b in edges:
        if a in allowed and b in allowed:
            structure.join(a, b)
    return structure.groups()


def component_at(allowed, edges, start):
    return next((xs for xs in connected_components(allowed, edges) if start in xs), [])


def minimax(n, edges, costs, allowed, a, b):
    """Independent all-pairs bottleneck closure, not original threshold BFS."""
    infinity = 10 ** 9
    allowed = sorted(allowed)
    good = set(allowed)
    distances = [[infinity] * n for _ in range(n)]
    for i in allowed:
        distances[i][i] = costs[i]
    for i, j in edges:
        if i in good and j in good:
            distances[i][j] = distances[j][i] = max(costs[i], costs[j])
    for middle in allowed:
        for left in allowed:
            first = distances[left][middle]
            if first == infinity:
                continue
            for right in allowed:
                candidate = max(first, distances[middle][right])
                if candidate < distances[left][right]:
                    distances[left][right] = candidate
    need(distances[a][b] != infinity, "independent minimax connectivity")
    return distances[a][b]


def canonical_graph(p, k):
    full_labels = (1 << k) - 1
    all_states = []
    for nonroot in itertools.product(range(1, 1 << k), repeat=len(p) - 1):
        support = (full_labels,) + nonroot
        if any(support[v] & ~support[p[v]] for v in range(1, len(p))):
            continue
        state = tuple(sum(1 << v for v, mask in enumerate(support) if mask & (1 << j))
                      for j in range(k))
        all_states.append(state)
    states = [list(s) for s in sorted(set(all_states))]
    qrows = [profile(p, k, state) for state in states]
    sets = [[vertices(x, len(p)) for x in s] for s in states]
    edges = [[i, j] for i in range(len(states)) for j in range(i + 1, len(states))
             if sum(len(a ^ b) for a, b in zip(sets[i], sets[j])) == 1]
    groups = []
    pair_data = []
    for q in sorted(set(map(tuple, qrows))):
        allowed = [i for i, row in enumerate(qrows) if tuple(row) == q]
        components = connected_components(allowed, edges)
        groups.append({"q": list(q), "components": components})
        cost = []
        for row in qrows:
            d = [abs(x - y) for x, y in zip(row, q)]
            cost.append([sum(d), max(d), sum(x > 0 for x in d)])
        for left, right in itertools.combinations(range(len(components)), 2):
            a, b = components[left][0], components[right][0]
            primary = [minimax(len(states), edges, [c[i] for c in cost], range(len(states)), a, b)
                       for i in range(3)]
            remaining = set(range(len(states)))
            lex = []
            for i in range(3):
                threshold = minimax(len(states), edges, [c[i] for c in cost], remaining, a, b)
                lex.append(threshold)
                remaining = {j for j in remaining if cost[j][i] <= threshold}
            cuts = [component_at([j for j, c in enumerate(cost) if c[i] < primary[i]], edges, a)
                    for i in range(3)]
            pair_data.append({"q": list(q), "components": [left, right],
                              "representatives": [a, b], "primary": primary, "lex": lex,
                              "lower_reachable": cuts,
                              "endpoint_pairs": len(components[left]) * len(components[right]),
                              "cost": cost})
    return {"parents": list(p), "views": k, "states": states, "q": qrows,
            "edges": edges, "groups": groups, "pairs": pair_data}


def graph_path(g, pair, path, label):
    need(type(path) is list and bool(path)
         and all(type(i) is int and 0 <= i < len(g["states"]) for i in path), label + ": path indices")
    same([path[0], path[-1]], pair["representatives"], label + ": endpoints")
    edge_set = {tuple(x) for x in g["edges"]}
    need(all(tuple(sorted((a, b))) in edge_set for a, b in zip(path, path[1:])),
         label + ": graph incidence edge")
    return [max(pair["cost"][state][i] for state in path) for i in range(3)]


def verify_canonical(base, campaign):
    shapes = [(-1,), (-1, 0), (-1, 0, 0), (-1, 0, 1)]
    graphs = [canonical_graph(p, k) for p in shapes for k in range(1, 4)]
    keys(base, {"version", "bound", "view_counts", "graphs", "outcome", "nonunit", "summary",
                "universal_unit_law"}, "original base")
    same(base["version"], "16.37", "original base version")
    same(base["bound"], 3, "original reduced bound")
    same(base["view_counts"], [1, 2, 3], "original view-count coverage")
    need(type(base["graphs"]) is list and len(base["graphs"]) == len(graphs), "canonical graph coverage")
    pairs = []
    for observed, expected in zip(base["graphs"], graphs):
        keys(observed, {"parents", "views", "states", "q", "edges", "groups", "pairs"}, "canonical graph")
        for name in ("parents", "views", "states", "q", "edges", "groups"):
            same(observed[name], expected[name], "canonical graph " + name)
        need(type(observed["pairs"]) is list and len(observed["pairs"]) == len(expected["pairs"]),
             "canonical representative-pair coverage")
        for actual, pair in zip(observed["pairs"], expected["pairs"]):
            keys(actual, {"q", "components", "representatives", "primary", "lex", "paths", "lex_path",
                          "lower_reachable", "endpoint_pairs"}, "canonical pair")
            for name in ("q", "components", "representatives", "primary", "lex", "lower_reachable", "endpoint_pairs"):
                same(actual[name], pair[name], "canonical pair " + name)
            need(type(actual["paths"]) is list and len(actual["paths"]) == 3, "primary witness path coverage")
            for objective, path in enumerate(actual["paths"]):
                costs = graph_path(expected, pair, path, "primary witness")
                same(costs[objective], pair["primary"][objective], "primary witness optimal cost")
            same(graph_path(expected, pair, actual["lex_path"], "lexicographic witness"), pair["lex"],
                 "lexicographic witness optimal costs")
            pairs.append((expected, pair))
    base_summary = {"graphs": len(graphs), "states": sum(len(g["states"]) for g in graphs),
                    "component_pairs": len(pairs), "endpoint_pairs": sum(p["endpoint_pairs"] for _, p in pairs),
                    "nonunit_pairs": sum(p["primary"] != [1, 1, 1] for _, p in pairs),
                    "objective_distinctions": sum(p["primary"] != p["lex"] for _, p in pairs)}
    same(base["summary"], base_summary, "original base summary")
    same(base["outcome"], "BOUNDED_UNIT_ONLY", "original bounded outcome")
    same(base["nonunit"], [], "original nonunit records")
    same(base["universal_unit_law"], "UNRESOLVED", "original universal scope")

    keys(campaign, {"campaign", "records", "summary", "outcome", "obstruction_outcome", "universal_unit_law"},
         "original campaign")
    same(campaign["campaign"], "16.39", "campaign identity")
    same(campaign["universal_unit_law"], "UNRESOLVED", "campaign universal scope")
    expected_ids = {compact([g["parents"], g["views"], pair["q"], pair["components"], pair["representatives"]]): (g, pair)
                    for g, pair in pairs}
    need(type(campaign["records"]) is list, "campaign record array")
    identifiers = [r.get("identity") if type(r) is dict else None for r in campaign["records"]]
    need(all(type(x) is str for x in identifiers) and len(identifiers) == len(set(identifiers))
         and set(identifiers) == set(expected_ids), "campaign exact identity coverage")
    sc_count = endpoint_count = 0
    native_loss_count = 0
    for record in campaign["records"]:
        keys(record, {"identity", "classification", "constructed", "static", "full_unit_path"}, "campaign record")
        g, pair = expected_ids[record["identity"]]
        p, k, q = tuple(g["parents"]), g["views"], pair["q"]
        a, b = [g["states"][j] for j in pair["representatives"]]
        classification = classify(p, k, q, a, b)
        same(record["classification"], classification, "campaign independent classification")
        need(classification["sc"] or classification["endpoint_full"], "frozen canonical constructive admission")
        sc_count += bool(classification["sc"])
        endpoint_count += bool(not classification["sc"] and classification["endpoint_full"])
        expected_proof = closed_star_path(supports_from_state(a, len(p))[1:],
                                         supports_from_state(b, len(p))[1:], k, q[0])
        path_semantics(p, k, q, a, b, expected_proof)
        ids = {tuple(state): i for i, state in enumerate(g["states"])}
        expected_constructed = {"path": [ids[tuple(s)] for s in expected_proof["states"]],
                                "zero_prefix": 0, "zero_suffix": 0}
        same(record["constructed"], expected_constructed, "native caller constructed path")
        same(record["static"], [], "native caller obstruction experiment scope")
        costs = graph_path(g, pair, record["full_unit_path"], "campaign full unit path")
        need(costs[0] <= 1, "campaign full unit path width")
        native_loss_count += len(all_losses(p, expected_proof["states"]))
    summary = {"graphs": len(graphs), "component_pairs": len(pairs),
               "endpoint_pairs": sum(p["endpoint_pairs"] for _, p in pairs),
               "sc_pairs": sc_count, "endpoint_only_pairs": endpoint_count,
               "obstruction_pairs": 0, "static_sufficient_pairs": 0, "moving_required_pairs": 0}
    same(campaign["summary"], summary, "campaign reconstructed summary")
    same(campaign["outcome"], "THEOREM_CONSTRUCTION_VALIDATED_WITHIN_DOMAIN", "campaign bounded outcome")
    same(campaign["obstruction_outcome"], "OBSTRUCTION_CLASS_EMPTY", "campaign obstruction scope")
    same([len(graphs), sum(len(g["states"]) for g in graphs), len(pairs)], [12, 98, 1],
         "analytic canonical universe prediction")
    return {**base_summary, "edges": sum(len(g["edges"]) for g in graphs),
            "original_constructed_loss_steps": native_loss_count,
            "all_state_edge_profile_component_pair_identities_verified": True,
            "independent_barriers_and_lower_cuts_verified": True}


def case_id(r, initial, target):
    return compact([r, list(initial), list(target)])


def permute_supports(supports, permutation):
    return [sum(1 << permutation[j] for j in range(3) if support & (1 << j)) for support in supports]


def permute_views(state, permutation):
    result = [None] * 3
    for old, new in enumerate(permutation):
        result[new] = state[old]
    return result


def verify_case(case, r, initial, target, stop=False):
    expected_keys = {"id", "initial_supports", "target_supports", "r", "proof", "losses"}
    if stop:
        expected_keys.add("permutation")
    keys(case, expected_keys, "diagnostic case")
    same(case["id"], case_id(r, initial, target), "diagnostic case identity")
    same(case["initial_supports"], list(initial), "diagnostic initial support")
    same(case["target_supports"], list(target), "diagnostic target support")
    same(case["r"], r, "retained parent coordinate")
    expected = closed_star_path(list(initial), list(target), 3, r)
    path_semantics(STAR, 3, [r, 0, 0, 0], state_from_supports(initial, 3), state_from_supports(target, 3), case["proof"])
    same(case["proof"], expected, "independent closed-form native path")
    losses = all_losses(STAR, expected["states"])
    same(case["losses"], losses, "complete authentic loss receipts")
    if initial == target:
        need(len(expected["states"]) == 1 and not losses, "singleton identity pathwise quiet")
    return expected, losses


def verify_diagnostics(doc):
    keys(doc, {"schema", "source_commit", "scope_commit", "singleton_cases", "stop_cases", "comparisons",
               "alignment_case_id"}, "diagnostic document")
    same(doc["schema"], "parent-context-diagnostics-v1", "diagnostic schema")
    same(doc["source_commit"], SOURCE_COMMIT, "diagnostic source provenance")
    same(doc["scope_commit"], SCOPE_COMMIT, "diagnostic scope provenance")
    endpoints = [list(x) for x in itertools.product((1, 2, 4), repeat=3) if len(set(x)) == 2]
    expected_inputs = {case_id(2, a, b): (a, b) for a in endpoints for b in endpoints}
    records = doc["singleton_cases"]
    need(type(records) is list and all(type(c) is dict and type(c.get("id")) is str for c in records),
         "singleton case records")
    ids = [c["id"] for c in records]
    need(len(ids) == len(set(ids)) and set(ids) == set(expected_inputs), "singleton exact universe coverage")
    by_id = {}
    receipt_hist = {}
    loss_count = state_count = quiet_count = 0
    for case in records:
        initial, target = expected_inputs[case["id"]]
        proof, losses = verify_case(case, 2, initial, target)
        by_id[case["id"]] = case
        quiet_count += initial == target
        state_count += len(proof["states"])
        loss_count += len(losses)
        for loss in losses:
            receipt = loss["receipt"]
            key = compact([receipt["tau_before"], receipt["tau_after"], receipt["trigger"]])
            receipt_hist[key] = receipt_hist.get(key, 0) + 1
    need(len(records) == 324 and len(endpoints) == 18 and quiet_count == 18,
         "declared singleton and quiet coverage")
    stop_records = doc["stop_cases"]
    need(type(stop_records) is list and len(stop_records) == 6, "stop context coverage")
    stop_keys = []
    for case in stop_records:
        permutation = case.get("permutation") if type(case) is dict else None
        need(type(permutation) is list and tuple(permutation) in PERMUTATIONS
             and all(type(x) is int for x in permutation), "stop permutation identity")
        stop_keys.append(tuple(permutation))
        initial = permute_supports([3, 2, 2], permutation)
        target = permute_supports([2, 2, 2], permutation)
        _, losses = verify_case(case, 1, initial, target, stop=True)
        need(len(losses) == 1 and losses[0]["receipt"]["trigger"] is False, "stop preserves actual nontrigger loss")
        need(case["id"] not in by_id, "stop/singleton identity collision")
        by_id[case["id"]] = case
    need(len(set(stop_keys)) == 6, "stop exact permutation coverage")

    comparisons = doc["comparisons"]
    need(type(comparisons) is list and len(comparisons) == 6, "context comparison coverage")
    comparison_keys = []
    for comparison in comparisons:
        keys(comparison, {"permutation", "receipt", "post_state", "arms"}, "context comparison")
        permutation = comparison["permutation"]
        need(type(permutation) is list and tuple(permutation) in PERMUTATIONS
             and all(type(x) is int for x in permutation), "comparison permutation identity")
        comparison_keys.append(tuple(permutation))
        initial = permute_supports([1, 2, 2], permutation)
        target3 = permute_supports([2, 2, 1], permutation)
        target2 = permute_supports([2, 1, 2], permutation)
        stop_initial = permute_supports([3, 2, 2], permutation)
        stop_target = permute_supports([2, 2, 2], permutation)
        before = state_from_supports(stop_initial, 3)
        post = state_from_supports(stop_target, 3)
        receipt = independent_receipt(STAR, before, post)
        same(comparison["receipt"], receipt, "identical contextual receipt")
        same(comparison["post_state"], post, "identical contextual current state")
        expected_arms = [
            {"role": "node3", "case_id": case_id(2, initial, target3), "loss_edit": 2,
             "next": {"view": permutation[0], "node": 3, "direction": "gain"}},
            {"role": "node2", "case_id": case_id(2, initial, target2), "loss_edit": 2,
             "next": {"view": permutation[0], "node": 2, "direction": "gain"}},
            {"role": "stop", "case_id": case_id(1, stop_initial, stop_target), "loss_edit": 1, "next": None},
        ]
        same(comparison["arms"], expected_arms, "context-specific next receiver or stop")
        for arm in expected_arms:
            case = by_id[arm["case_id"]]
            states = case["proof"]["states"]
            edit = arm["loss_edit"]
            matching = [loss for loss in case["losses"] if loss["edit"] == edit]
            need(len(matching) == 1, "context loss binding")
            same(matching[0]["receipt"], receipt, "complete cross-context receipt equality")
            same(states[edit], post, "context adopted post-state")
            successor = incidence(states[edit], states[edit + 1]) if edit + 1 < len(states) else None
            same(successor, arm["next"], "next incidence consumed from actual path")
    need(len(set(comparison_keys)) == 6, "comparison exact permutation coverage")
    alignment_id = case_id(2, [1, 1, 2], [4, 4, 2])
    same(doc["alignment_case_id"], alignment_id, "alignment witness identity")
    alignment = by_id[alignment_id]
    same([profile(STAR, 3, s)[0] for s in alignment["proof"]["states"]], [2, 2, 3, 2, 2],
         "alignment phase cover profile")
    middle_loss = alignment["losses"][0]["receipt"]
    same([middle_loss["tau_before"], middle_loss["tau_after"], middle_loss["trigger"]], [2, 3, True],
         "alignment typed trigger loss")
    same(incidence(alignment["proof"]["states"][2], alignment["proof"]["states"][3]),
         {"view": 2, "node": 2, "direction": "gain"}, "alignment next adopted gain")
    return {"endpoint_assignments": len(endpoints), "singleton_cases": len(records),
            "singleton_identity_quiet_cases": quiet_count, "singleton_path_states": state_count,
            "singleton_loss_receipts": loss_count, "singleton_loss_types": dict(sorted(receipt_hist.items())),
            "stop_cases": 6, "same_receipt_context_comparisons": 6,
            "active_twin_contexts_already_in_singleton_universe": 12,
            "context_receipt_tau": [1, 1], "context_receipt_trigger": False,
            "same_current_receipt_and_r_can_have_different_next_receivers": True}


def verify_fixed(doc):
    keys(doc, {"schema", "source_commit", "scope_commit", "rows"}, "fixed controls document")
    same(doc["schema"], "parent-context-fixed-controls-v1", "fixed controls schema")
    same(doc["source_commit"], SOURCE_COMMIT, "fixed source provenance")
    same(doc["scope_commit"], SCOPE_COMMIT, "fixed scope provenance")
    rows = doc["rows"]
    need(type(rows) is list and len(rows) == 6, "fixed control coverage")
    identities = []
    for row in rows:
        keys(row, {"permutation", "active", "quiet", "post_state", "profile", "classification",
                   "build_rejection", "old_profile_rejection"}, "fixed control row")
        permutation = row["permutation"]
        need(type(permutation) is list and tuple(permutation) in PERMUTATIONS
             and all(type(x) is int for x in permutation), "fixed permutation identity")
        identities.append(tuple(permutation))
        a = permute_views([1, 23, 47], permutation)
        quiet = permute_views([5, 23, 43], permutation)
        post = permute_views([1, 23, 43], permutation)
        active_receipt = independent_receipt(SIX, a, post)
        quiet_receipt = independent_receipt(SIX, quiet, post)
        same(row["active"], active_receipt, "fixed authentic active receipt")
        same(row["quiet"], quiet_receipt, "fixed authentic quiet receipt")
        same([active_receipt["tau_before"], active_receipt["tau_after"], active_receipt["trigger"]], [1, 2, True],
             "fixed active event type")
        same([quiet_receipt["tau_before"], quiet_receipt["tau_after"], quiet_receipt["trigger"]], [2, 2, False],
             "fixed quiet event type")
        same(row["post_state"], post, "fixed post-state")
        actual_profile = profile(SIX, 3, post)
        same(row["profile"], actual_profile, "fixed current profile")
        classification = classify(SIX, 3, actual_profile, post, post)
        same(row["classification"], classification, "fixed structural exclusion")
        need(not classification["sc"] and not classification["endpoint_full"], "fixed route must remain excluded")
        same(row["build_rejection"], {"type": "ValueError", "message": "outside sufficient condition"},
             "fixed constructive admission rejection")
        old = profile(SIX, 3, a)
        need(old != actual_profile, "old and current profile distinction")
        same(row["old_profile_rejection"], {"type": "ValueError", "message": "nonzero normalization"},
             "old-profile normalization rejection")
    need(len(set(identities)) == 6, "fixed exact permutation coverage")
    return {"permutations": 6, "authentic_active_receipts": 6, "authentic_quiet_receipts": 6,
            "constructive_admission_rejections": 6, "old_profile_normalization_rejections": 6,
            "fixed_post_profile": [2, 2, 0, 0, 0, 0]}


def verify_trace(doc, base, campaign, diagnostics):
    keys(doc, {"schema", "source_commit", "scope_commit", "original_verification", "observations"},
         "trace document")
    same(doc["schema"], "parent-context-trace-v1", "trace schema")
    same(doc["source_commit"], SOURCE_COMMIT, "trace source provenance")
    same(doc["scope_commit"], SCOPE_COMMIT, "trace scope provenance")
    native_pairs = [[g["parents"], g["views"], pair["q"],
                     g["states"][pair["representatives"][0]], g["states"][pair["representatives"][1]]]
                    for g in base["graphs"] for pair in g["pairs"]]
    expected_verification = {
        "base": {"status": "VERIFIED", "outcome": base["outcome"], "summary": base["summary"],
                 "canonical_inherited_endpoint_pairs": native_pairs},
        "campaign": {"status": "VERIFIED", "summary": campaign["summary"],
                     "obstruction_outcome": campaign["obstruction_outcome"],
                     "complete_pair_identity_equality": True, "independent_classification": True,
                     "all_constructive_moves_checked": True, "independent_static_connectivity": True},
    }
    same(doc["original_verification"], expected_verification, "original verifier result semantics")
    need(len(native_pairs) == 1, "trace original caller pair coverage")
    p, k, q, a, b = native_pairs[0]
    original_proof = closed_star_path(supports_from_state(a, len(p))[1:],
                                     supports_from_state(b, len(p))[1:], k, q[0])
    expected = {"original_bound3_campaign": {"p": p, "k": k, "q": q,
                                           "proof": original_proof, "role": "original"}}
    by_id = {case["id"]: case for case in diagnostics["singleton_cases"] + diagnostics["stop_cases"]}
    for permutation in PERMUTATIONS:
        initial = permute_supports([1, 2, 2], permutation)
        definitions = [("node3", 2, initial, permute_supports([2, 2, 1], permutation)),
                       ("node2", 2, initial, permute_supports([2, 1, 2], permutation)),
                       ("stop", 1, permute_supports([3, 2, 2], permutation),
                        permute_supports([2, 2, 2], permutation))]
        for role, r, start, target in definitions:
            identifier = case_id(r, start, target)
            name = role + ":" + compact(list(permutation))
            expected[name] = {"p": list(STAR), "k": 3, "q": [r, 0, 0, 0],
                              "proof": by_id[identifier]["proof"], "case_id": identifier, "role": role}
    alignment_id = diagnostics["alignment_case_id"]
    expected["alignment"] = {"p": list(STAR), "k": 3, "q": [2, 0, 0, 0],
                             "proof": by_id[alignment_id]["proof"], "case_id": alignment_id,
                             "role": "alignment"}
    observations = doc["observations"]
    need(type(observations) is list and all(type(o) is dict and type(o.get("name")) is str for o in observations),
         "trace observation records")
    identifiers = [o["name"] for o in observations]
    need(len(identifiers) == len(set(identifiers)) and set(identifiers) == set(expected),
         "trace exact observation coverage")
    totals = {"observations": 0, "full_state_snapshots": 0, "recolor_pairs": 0, "goal_selections": 0,
              "missing_goal_selections": 0}
    for observation in observations:
        record = expected[observation["name"]]
        field_names = {"name", "events"} | ({"case_id"} if "case_id" in record else set())
        keys(observation, field_names, "trace observation")
        if "case_id" in record:
            same(observation["case_id"], record["case_id"], "trace supplied diagnostic identity")
        p, k, q, role = record["p"], record["k"], record["q"], record["role"]
        states = record["proof"]["states"]
        supports = [supports_from_state(state, len(p)) for state in states]
        child_route = [row[1:] for row in supports]
        initial, target = child_route[0], child_route[-1]
        caller, caller_file = ("produce", "campaign.py") if role == "original" else ("run", "primary.py")
        build_call = {"kind": "build_call", "p": p, "k": k, "q": q,
                      "a": states[0], "b": states[-1], "caller": caller, "caller_file": caller_file}
        local_call = {"kind": "local_call", "initial": initial, "target": target, "k": k, "r": q[0]}
        wanted = [build_call, {"kind": "full_state_snapshot", "support": supports[0]}, local_call]
        desired_selections = []
        desired_recolors = []
        if role != "stop":
            need((len(child_route) - 1) % 2 == 0, "trace recolor route shape")
            for offset in range(0, len(child_route) - 1, 2):
                before, after = child_route[offset], child_route[offset + 2]
                changed = [i for i, (x, y) in enumerate(zip(before, after)) if x != y]
                need(len(changed) == 1, "trace recolor endpoint position")
                position = changed[0]
                new = after[position]
                used = sorted(set(before))
                missing = sorted(set(target) - set(before)) if len(used) == q[0] - 1 else None
                if role != "alignment":
                    if missing is not None:
                        need(len(missing) == 1 and target[position] == missing[0], "independent missing-goal guard")
                    selection = {"kind": "goal_selection", "current": before, "goal": target,
                                 "r": q[0], "used": used, "missing": missing,
                                 "position": position, "new": new, "path_length": offset + 1}
                    wanted.append(selection)
                    desired_selections.append(selection)
                caller_line = 39 if role == "alignment" else 47
                before_event = {"kind": "recolor_call", "current": before, "new": new,
                                "position": position, "path_length": offset + 1, "caller_line": caller_line}
                after_event = {"kind": "recolor_return", "current": after, "new": new,
                               "position": position, "path_length": offset + 3, "caller_line": caller_line}
                wanted.extend([before_event, after_event])
                desired_recolors.extend([before_event, after_event])
        wanted.append({"kind": "local_return", "path": child_route})
        wanted.extend({"kind": "full_state_snapshot", "support": row} for row in supports[1:])
        wanted.append({"kind": "build_return", "state_count": len(states)})
        events = observation["events"]
        need(type(events) is list and bool(events) and all(type(e) is dict and type(e.get("kind")) is str for e in events),
             "trace event records")
        same(events[0], build_call, "trace original-versus-supplied caller provenance")
        calls = [e for e in events if e["kind"] == "local_call"]
        same(calls, [local_call], "trace retained local call context")
        returns = [(i, e) for i, e in enumerate(events) if e["kind"] == "local_return"]
        need(len(returns) == 1, "trace local return coverage")
        same(returns[0][1], {"kind": "local_return", "path": child_route}, "trace complete local returned path")
        snapshots = [(i, e) for i, e in enumerate(events) if e["kind"] == "full_state_snapshot"]
        same([e for _, e in snapshots], [{"kind": "full_state_snapshot", "support": row} for row in supports],
             "trace full-state adoption sequence")
        need(all(i > returns[0][0] for i, _ in snapshots[1:]),
             "trace changed full state must follow completed local return")
        actual_selections = [e for e in events if e["kind"] == "goal_selection"]
        same(actual_selections, desired_selections, "trace goal selection state and missing guard")
        actual_recolors = [e for e in events if e["kind"] in ("recolor_call", "recolor_return")]
        same(actual_recolors, desired_recolors, "trace paired recolor adoption and path lengths")
        same(events, wanted, "trace complete event order and fields")
        totals["observations"] += 1
        totals["full_state_snapshots"] += len(snapshots)
        totals["recolor_pairs"] += len(desired_recolors) // 2
        totals["goal_selections"] += len(desired_selections)
        totals["missing_goal_selections"] += sum(e["missing"] is not None for e in desired_selections)
    return {**totals, "original_campaign_calls": 1, "supplied_active_twin_calls": 12,
            "supplied_stop_calls": 6, "supplied_alignment_calls": 1,
            "all_changed_full_state_snapshots_follow_local_return": True,
            "local_current_adoption_and_next_consumer_verified": True,
            "observer_read_only_property": "source-audit obligation; not established by JSON alone"}


def verify_directory(path):
    directory = Path(path)
    source_count = provenance()
    filenames = ["ORIGINAL_BASE.json", "ORIGINAL_CAMPAIGN.json", "DIAGNOSTICS.json", "FIXED_CONTROLS.json", "TRACE.json"]
    documents = {name: load_json(directory / name) for name in filenames}
    canonical = verify_canonical(documents["ORIGINAL_BASE.json"], documents["ORIGINAL_CAMPAIGN.json"])
    diagnostics = verify_diagnostics(documents["DIAGNOSTICS.json"])
    fixed = verify_fixed(documents["FIXED_CONTROLS.json"])
    trace = verify_trace(documents["TRACE.json"], documents["ORIGINAL_BASE.json"],
                         documents["ORIGINAL_CAMPAIGN.json"], documents["DIAGNOSTICS.json"])
    return {"schema": "parent-context-independent-verification-v1", "status": "PASS",
            "source_commit": SOURCE_COMMIT, "scope_commit": SCOPE_COMMIT,
            "source_manifest_sha256": MANIFEST_SHA256, "scope_sha256": SCOPE_SHA256,
            "original_source_files_verified": source_count,
            "input_sha256": {name: hashlib.sha256((directory / name).read_bytes()).hexdigest() for name in filenames},
            "canonical": canonical, "diagnostics": diagnostics, "fixed_controls": fixed, "trace": trace,
            "method": {"scientific_imports": [], "state_enumeration": "nonempty nested vertex supports",
                       "edge_enumeration": "pairwise set differences", "components": "union-find",
                       "barriers": "Floyd-Warshall min-max closure",
                       "diagnostic_paths": "closed palette substitution and increasing mismatch schedule",
                       "trace_execution_provenance": "semantic trace reconstruction plus separate read-only observer source review"},
            "admission": {"bounded_original_parent_continuation": "VERIFIED",
                          "event_only_receiver_selection": "NOT_DERIVED",
                          "physical_binding": "NOT_DERIVED",
                          "full_state_loss_callback_into_local_path": False,
                          "fixed_six_vertex_constructive_admission": False,
                          "quiet_scope": "pathwise quiet: 18 singleton identity paths only; six separate stopping controls preserve the actual loss; fixed controls remain separate"}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path, required=True)
    args = parser.parse_args()
    report = verify_directory(args.results)
    (args.results / "VERIFICATION.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(compact(report))


if __name__ == "__main__":
    main()
