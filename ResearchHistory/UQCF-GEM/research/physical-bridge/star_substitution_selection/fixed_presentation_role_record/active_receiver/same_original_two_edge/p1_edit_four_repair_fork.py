"""Exact audit of grade repair, support rollback and the source deadline on the 95/47 relay."""
from collections import Counter, deque
from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement
import json

from p1_refusal_conditioned_relay import from_current, joint
from v1653_disagreement_trigger_test import atomic_verifier, observed, reader, structural
from v1653_return_joint_grade import members, p1
from v1653_stock_arrival_pair import producer, verifier, edit_stream

TREE = (producer.T, (), ())
TARGET = [2, 1]
START = [95, 47]
CHILDREN, parent_map, _ = verifier.topology(TREE)
SITES = tuple(CHILDREN)
PARENTS = tuple(parent_map.get(v, -1) for v in SITES)
END = tuple(verifier.model(TREE, TARGET, 2)[2])


@lru_cache(None)
def views(masks):
    return tuple(members(mask, len(SITES)) for mask in masks)


def projected(source, masks):
    return tuple(p1.push_between(PARENTS, SITES, view, source) for view in views(masks))


def blind(before, after, rows):
    site, role, gain = edit_stream([before, after])[0]
    old, new = views(before)[role], views(after)[role]
    result = list(rows)
    if gain:
        by_site = dict(zip(old, rows[role]))
        result[role] = tuple(by_site.get(v, 0) for v in new)
    else:
        result[role] = p1.push_between(PARENTS, old, new, rows[role])
    return tuple(result)


def accepted(masks, rows):
    return joint(PARENTS, views(masks), rows)


def with_bit(masks, role, site):
    out = list(masks)
    out[role] ^= 1 << site
    return tuple(out)


@lru_cache(None)
def moves(masks):
    """All one-bit moves. A gain must reverse an admitted atomic withdrawal."""
    options = []
    for role in range(2):
        for site in SITES[1:]:
            new = with_bit(masks, role, site)
            gain = bool(new[role] & (1 << site))
            fine, coarse = (new, masks) if gain else (masks, new)
            try:
                rank = verifier.profile_check(TREE, 2, list(new))
                cert = structural.atomic(PARENTS, views(fine), role, site)
            except ValueError:
                continue
            atomic_verifier.verify_atomic(cert)
            assert tuple(map(tuple, cert["after"])) == views(coarse)
            excursion = sum(abs(x-y) for x, y in zip(rank, TARGET))
            options.append((new, role, site, gain, excursion, cert["trigger"]))
    return options


def direct_completion(start):
    # Complete the donor's canonical holdings, then clear excess receiver leaves first.
    current = start
    path = [current]
    for role, sequence in ((0, (2, 3, 4)), (1, (4, 3, 2, 1))):
        for site in sequence:
            if (current[role] ^ END[role]) & (1 << site):
                nxt = with_bit(current, role, site)
                assert any(m[0] == nxt and m[4] == 0 for m in moves(current))
                path.append(nxt)
                current = nxt
    assert current == END
    assert len(path)-1 == sum((a^b).bit_count() for a, b in zip(start, END))
    return path


def search(start, budget):
    # A point source is a single occupied coordinate in each chart; push or empty
    # insertion preserves that representation. Track all reachable point positions.
    initial = (start, (4, 1))
    queue = deque([initial])
    distance = {initial: 0}
    count = {initial: 1}
    first_parent = {}
    earliest = None
    winners = []
    endpoints = set()
    while queue:
        state = queue.popleft()
        masks, points = state
        assert points[1] != 4
        rows = tuple(tuple(int(v == u) for v in view)
                     for view, u in zip(views(masks), points))
        output = accepted(masks, rows)
        faithful = output == tuple(int(v == 4) for v in SITES)
        if faithful and (earliest is None or distance[state] == earliest):
            earliest = distance[state]
            winners.append(state)
        if masks == END:
            endpoints.add(points)
        for new, role, site, gain, excursion, _ in moves(masks):
            if excursion > budget:
                continue
            locations = list(points)
            if not gain and locations[role] == site:
                locations[role] = PARENTS[site]
            after = (new, tuple(locations))
            if after not in distance:
                distance[after] = distance[state]+1
                count[after] = 0
                first_parent[after] = (state, (role, site, "+" if gain else "-"))
                queue.append(after)
            if distance[after] == distance[state]+1:
                count[after] += count[state]
    cursor = winners[0]
    witness = []
    while cursor != initial:
        cursor, step = first_parent[cursor]
        witness.append(step)
    return {"allowed_rank_excursion": budget, "reachable_states": len(distance),
            "shortest_faithful_agreement": earliest,
            "number_of_shortest_paths": sum(count[s] for s in winners),
            "one_shortest_path_role_site_operation": witness[::-1],
            "canonical_endpoint_point_locations": sorted(endpoints),
            "positive_grade_at_receiver_leaf_reachable": False}


def main():
    plain = producer.normalize(START, TREE, 2, TARGET)
    monitored, calls, _ = observed(producer.normalize, START, TREE, 2, TARGET)
    assert monitored == plain and verifier.path_check(TREE, 2, TARGET, plain, START, list(END)) == 0
    assert {module for module, _ in calls} == {"worker"}
    path = list(map(tuple, plain))
    assert path[:5] == [(95,47), (95,63), (91,63), (83,63), (67,63)] and END == (95,33)
    tables = []
    for i in (1, 2, 3):
        cuts = []
        for new, role, site, gain, excursion, flag in moves(path[i]):
            if not gain:
                cuts.append({"role": role, "site": site, "rank_excursion": excursion,
                             "cover_trigger": flag, "next_masks": new, "outcomes": Counter()})
        tables.append({"frame": i, "cuts": cuts, "stock_next": edit_stream(path[i:i+2])[0],
                       "external_grade_check": Counter(),
                       "structural_search": [search(path[i], b) for b in (0, 1)]})

    closed = Counter()
    prefix_fidelity = [Counter() for _ in range(5)]
    for placements in combinations_with_replacement(SITES, 4):
        g = tuple(Fraction(placements.count(v), 4) for v in SITES)
        a = g[4]
        shadow = list(g)
        shadow[4] = 0
        shadow[1] += a
        shadow = tuple(shadow)
        histories = [projected(g, path[0])]
        for before, after in zip(path[:4], path[1:5]):
            histories.append(blind(before, after, histories[-1]))
        assert accepted(path[4], histories[4]) == shadow
        assert histories[4] == projected(shadow, path[4])
        closed["unchanged_grade" if not a else "source_mass_erased"] += 1

        for table in tables:
            i = table["frame"]
            masks, rows = path[i], histories[i]
            assert accepted(masks, rows) == (None if a else g)
            corrected, address = from_current(PARENTS, views(masks), rows)
            assert address == ((1, 4, a) if a else None)
            assert corrected == projected(g, masks)
            for before, after in zip(path[i:4], path[i+1:5]):
                corrected = blind(before, after, corrected)
            assert accepted(path[4], corrected) == g
            table["external_grade_check"]["positive_repairs" if a else "clean"] += 1
            for cut in table["cuts"]:
                nxt = cut["next_masks"]
                outcome = accepted(nxt, blind(masks, nxt, rows))
                if not a:
                    expected, label = g, "clean_preserved"
                elif cut["site"] != 4:
                    expected, label = None, "still_incompatible"
                elif cut["role"] == 1:
                    expected, label = g, "accepted_original"
                else:
                    expected, label = shadow, "accepted_erased"
                assert outcome == expected
                cut["outcomes"][label] += 1

        for i in range(5):
            route = direct_completion(path[i])
            rows = histories[i]
            for b, n in zip(route, route[1:]):
                rows = blind(b, n, rows)
            missing = {v for v in (2, 3, 4) if not (path[i][0] & (1 << v))}
            possible = all(g[v] == 0 for v in missing)
            assert (accepted(END, rows) == g) == possible
            prefix_fidelity[i]["possible" if possible else "impossible"] += 1
    for t in tables:
        i = t["frame"]
        exact, relaxed = t["structural_search"]
        assert (exact["shortest_faithful_agreement"], exact["number_of_shortest_paths"]) == (i, 2 if i==3 else 1)
        assert (relaxed["shortest_faithful_agreement"], relaxed["number_of_shortest_paths"]) == (1, 1)
    return {"stock_edits": len(plain)-1, "grade_reader_calls_from_worker": calls["reader","glue_many"],
            "structural_certificate_calls_from_worker": calls["structural","atomic"],
            "frames": tables, "without_grade_write_at_frame_four": closed,
            "faithful_canonical_endpoint_by_prefix": prefix_fidelity}


if __name__ == "__main__":
    print(json.dumps(main(), indent=2, sort_keys=True))
