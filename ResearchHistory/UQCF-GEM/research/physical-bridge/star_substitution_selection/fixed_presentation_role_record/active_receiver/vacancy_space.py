"""Exact finite holding graphs and the stock v16.54 M2 degree-two census."""
from collections import defaultdict, deque
from functools import lru_cache
from itertools import permutations
import json

import relay

NROWS, NROLES = 3, 4
NSITES = NROWS * NROLES
NSTATES = 1 << NSITES
BITS = tuple(1 << i for i in range(NSITES))


def encode(rows):
    return sum(1 << (NROLES*i + x) for i, row in enumerate(rows) for x in row)


def decode(state):
    return [[x for x in range(NROLES) if state & (1 << (NROLES*i + x))]
            for i in range(NROWS)]


def floors(state):
    return tuple(map(len, decode(state)))


def stock(start, target):
    c = relay.universe.case('M2', 'degree2', NROLES, floors(start), None,
                            decode(start), {'target': decode(target)})
    record = relay.mechanisms.produce(c)
    assert record['status'] == 'PASS' and not relay.verifier.verify_record(c, record)
    return record


@lru_cache(None)
def presentations():
    result = []
    for roles in permutations(range(NROLES)):
        role_map = [sum(1 << roles[x] for x in range(NROLES) if mask & (1 << x))
                    for mask in range(16)]
        for a,b,c in permutations(range(NROWS)):
            result.append([role_map[n & 15] << (4*a) | role_map[(n >> 4) & 15] << (4*b)
                           | role_map[n >> 8] << (4*c) for n in range(NSTATES)])
    return result


@lru_cache(None)
def legal_states(widths):
    """Bit n denotes the entire table encoded by n, including above-floor tables."""
    return sum(1 << n for n in range(NSTATES)
               if not (n & (n >> 4) & (n >> 8) & 15)
               and all(h >= a for h,a in zip(floors(n), widths)))


HELD = [sum(1 << n for n in range(NSTATES) if n & bit) for bit in BITS]


@lru_cache(None)
def reachable(widths, start, required=0, forbidden=0):
    allowed = legal_states(widths)
    for k,bit in enumerate(BITS):
        if required & bit:
            allowed &= HELD[k]
        if forbidden & bit:
            allowed &= ~HELD[k]
    assert allowed & (1 << start)
    region = 1 << start
    while True:
        expanded = region
        for k,bit in enumerate(BITS):
            # A single holding toggles table n to n XOR bit.
            expanded |= ((region & HELD[k]) >> bit) | ((region & ~HELD[k]) << bit)
        expanded &= allowed
        if expanded == region:
            return region
        region = expanded


def states_in(region):
    while region:
        bit = region & -region
        yield bit.bit_length() - 1
        region ^= bit


def exits(start, target, row, lost, protected):
    """Reachability before the first specified loss; each exit can still reach target."""
    widths = floors(start)
    held = 1 << (4*row + lost)
    assert start & held and not (target & held)
    assert reachable(widths, start, protected) & (1 << target)
    before = reachable(widths, start, protected | held)
    edges = []
    for n in states_in(before):
        after = n ^ held
        if legal_states(widths) & (1 << after):
            edges.append((n, after))
    assert not (protected & held) and edges
    return dict(pre_loss_states=before.bit_count(), exit_edges=len(edges),
                receiver_rows=sorted({tuple(decode(after)[row]) for _,after in edges}))


def shortest(start, target, protected=0):
    widths = floors(start)
    allowed = legal_states(widths)
    for i,bit in enumerate(BITS):
        if protected & bit:
            allowed &= HELD[i]
    frontier = deque([target])
    distance = {target: 0}
    while frontier:
        n = frontier.popleft()
        if n == start:
            break
        for bit in BITS:
            neighbor = n ^ bit
            if neighbor not in distance and allowed & (1 << neighbor):
                distance[neighbor] = distance[n] + 1
                frontier.append(neighbor)

    def paths(n):
        if n == target:
            yield [n]
            return
        for bit in BITS:
            neighbor = n ^ bit
            if distance.get(neighbor) == distance[n] - 1:
                for suffix in paths(neighbor):
                    yield [n] + suffix

    return list(paths(start))


def successor_counts(subset, runs):
    choices = defaultdict(set)
    for key in subset:
        path, boundaries = runs[key]
        for i,(n,nxt) in enumerate(zip(path,path[1:])):
            choices[key[1], n].add((bool(boundaries & (1 << i)), nxt))
    diverge = [v for v in choices.values() if len({n for _,n in v}) > 1]
    return dict(keys=len(choices), multiple_successors=len(diverge),
                multiple_at_event_boundary=sum(len({n for b,n in v if b}) > 1 for v in diverge),
                multiple_inside_event=sum(len({n for b,n in v if not b}) > 1 for v in diverge))


def census():
    runs = {}
    seed_groups = defaultdict(set)
    for c in relay.universe.m2(None):
        if c['identity'][1]['kind'] != 'degree2':
            break
        rec = relay.mechanisms.produce(c)
        assert rec['status'] == 'PASS' and not relay.verifier.verify_record(c,rec)
        path = tuple(map(encode,rec['path']))
        key = path[0], path[-1]
        assert key not in runs and all(n & (key[0] & key[1]) == key[0] & key[1] for n in path)
        runs[key] = (path, 1 | sum(1 << e['end'] for e in rec['events']))
        seed_groups[floors(key[0])].add(key[0])
    all_seen, equivariant = set(), set()
    orbits = strong_orbits = tests = required_count = bare_count = 0
    witnesses = []
    for (start,target),(path,_) in runs.items():
        if (start,target) in all_seen:
            continue
        orbit = {(g[start], g[target]) for g in presentations()}
        all_seen.update(orbit)
        orbits += 1
        if all(tuple(g[n] for n in path) == runs[g[start],g[target]][0] for g in presentations()):
            equivariant.update(orbit)
            strong_orbits += 1
        widths, common = floors(start), start & target
        assert reachable(widths,start,common) & (1 << target)
        for j,bit in enumerate(BITS):
            if (start | target) & bit:
                continue
            tests += len(orbit)
            if not reachable(widths,start,forbidden=bit) & (1 << target):
                bare_count += len(orbit)
            if not reachable(widths,start,required=common,forbidden=bit) & (1 << target):
                assert all(runs[g[start],g[target]][0][1] == (g[start] | g[bit])
                           for g in presentations())
                required_count += len(orbit)
                witnesses.append(dict(start=decode(start),target=decode(target),mark=divmod(j,4),
                                      endpoint_orbit_size=len(orbit)))
    # Fix just the lost incidence. Connected entry tables have the same possible
    # first-loss exits under bare rules, since legal single toggles are reversible.
    pin_tests = pin_entries = 0
    for widths,seeds in seed_groups.items():
        for bit in BITS:
            matching = [n for n in seeds if n & bit]
            if matching:
                region = reachable(widths,matching[0],required=bit)
                assert all(region & (1 << n) for n in matching)
                pin_tests += 1
                pin_entries += len(matching)
    assert (len(runs),len(all_seen),orbits,len(equivariant),strong_orbits) == (113028,113028,869,31662,249)
    assert (tests,bare_count,required_count,len(witnesses)) == (469332,0,432,3)
    return dict(stock_records=len(runs), stock_orbits=orbits, equivariant_records=len(equivariant),
                equivariant_orbits=strong_orbits, successor_check_equivariant=successor_counts(equivariant,runs),
                successor_check_all=successor_counts(runs,runs), endpoint_absent_site_role_tests=tests,
                forced_bare=bare_count, forced_protected=required_count, stock_first_edit_is_forced_gain=required_count,
                protected_orbits=witnesses,
                single_pin_groups=pin_tests, single_pin_incidences=pin_entries,
                initial_width_profiles=len(seed_groups))


if __name__ == '__main__':
    print(json.dumps(census(), sort_keys=True, indent=2))
