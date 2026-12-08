"""Check all paths in the inherited signed graph, assuming a move at every nonempty menu."""
from collections import Counter, defaultdict, deque
from hashlib import sha256
from itertools import combinations_with_replacement, product
import json
from pathlib import Path
import sys

prior = Path(sys.argv[1])
module = prior / "check.py"
expected = sys.argv[2]
assert sha256(module.read_bytes()).hexdigest() == expected
sys.path.insert(0,str(prior))
from check import RECEIVER, SOURCE, bits, guard, menu, releases, update


def predecessors(seeds, reverse):
    seen = set(seeds)
    queue = deque(seen)
    while queue:
        for parent in reverse[queue.popleft()]:
            if parent not in seen:
                seen.add(parent)
                queue.append(parent)
    return seen


def all_paths(states, full, x):
    direct, outside, quiet = set(), set(), set()
    children, reverse = {}, defaultdict(list)
    for state in states:
        if not state[RECEIVER] & x:
            continue
        ordinary = []
        options = menu(state,full)
        if not options:
            quiet.add(state)
        for e in options:
            nxt = update(state,e)
            if e == (RECEIVER,-x):
                direct.add(state)
            elif full in nxt:
                outside.add(state)
            else:
                ordinary.append(nxt)
                reverse[nxt].append(state)
        children[state] = ordinary

    # Repeatedly remove sinks to identify starts of infinite avoiding paths.
    degree = {s:len(c) for s,c in children.items()}
    queue = deque(s for s,count in degree.items() if not count)
    while queue:
        for s in reverse[queue.popleft()]:
            degree[s] -= 1
            if not degree[s]:
                queue.append(s)
    cycle = {s for s,v in degree.items() if v}
    can, exits, stops = (predecessors(seed,reverse) for seed in (direct,outside,quiet))
    guaranteed = set(children) - cycle - exits - stops
    # Independent induction: each iteration certifies all paths within one more move.
    ranked = set()
    while True:
        following = {s for s,ch in children.items() if s not in outside and s not in quiet
                     and all(t in ranked for t in ch)}
        if following == ranked:
            break
        ranked = following
    assert ranked == guaranteed and guaranteed <= can
    return {s:(s in can,s in cycle,s in stops,s in exits,s in guaranteed) for s in children}


def trace_contrast(enabled,blocked,full,x):
    target = (RECEIVER,-x)
    def walk(start):
        parents = {start:None}
        queue = deque([start])
        exits = 0
        while queue:
            s = queue.popleft()
            for e in sorted(menu(s,full)):
                if e == target:
                    path = [e]
                    while parents[s] is not None:
                        s,e = parents[s]
                        path.append(e)
                    return {"path":list(reversed(path))}
                t = update(s,e)
                if full in t:
                    exits += 1
                elif t not in parents:
                    parents[t] = (s,e)
                    queue.append(t)
        return {"states":len(parents),"exit_edges":exits}
    yes,no = walk(enabled),walk(blocked)
    assert "path" in yes and "states" in no
    return {"enabled":enabled,"blocked":blocked,"label":x,"enabled_trace":yes,"blocked_closure":no}


def search(k,n):
    full = (1<<k)-1
    proper = range(1,full)
    states = list(product(proper,repeat=n))
    outcomes = {x:all_paths(states,full,x) for x in bits(full)}
    totals = Counter()
    profiles = {key:Counter() for key in ("all_comparison_sides","one_sided_release_starts")}
    examples = {}
    asymmetry = Counter()
    for src,recv in product(proper,repeat=2):
        for other in combinations_with_replacement(proper,n-2):
            left = (src,recv,*other)
            for bit in bits(full ^ src):
                right = update(left,(SOURCE,bit))
                if right[SOURCE] == full or guard(left,RECEIVER) != guard(right,RECEIVER):
                    continue
                totals["matched_pairs"] += 1
                releases_l, releases_r = releases(left,full), releases(right,full)
                distinct = set(releases_l) ^ set(releases_r)
                any_guarantee = False
                for x in bits(recv):
                    if not any(row & x for _,row in guard(left,RECEIVER)[1]):
                        continue
                    l,r = outcomes[x][left],outcomes[x][right]
                    totals["pair_label_comparisons"] += 1
                    totals["only_one_can_release_in_domain"] += l[0] != r[0]
                    totals["only_one_guaranteed"] += l[-1] != r[-1]
                    if l[0] != r[0]:
                        enabled,blocked = (left,right) if l[0] else (right,left)
                        bscore = outcomes[x][blocked]
                        asymmetry["".join(str(int(v)) for v in bscore)] += 1
                        key = "reachability_contrast_boundary_" + str(bscore[3])
                        if key not in examples:
                            examples[key] = trace_contrast(enabled,blocked,full,x)
                    any_guarantee |= l[-1] != r[-1]
                    for start,score,rs in ((left,l,releases_l),(right,r,releases_r)):
                        profile = "".join(str(int(v)) for v in score)
                        profiles["all_comparison_sides"][profile] += 1
                        if any(key[1]==x and key in rs for key in distinct):
                            profiles["one_sided_release_starts"][profile] += 1
                        if score[-1]:
                            examples.setdefault("guarantee",{"start":start,"x":x,"menu":sorted(menu(start,full))})
                totals["pairs_with_one_sided_guarantee"] += any_guarantee
    return {"labels":k,"nonroot_sites":n,"counts":totals,"profiles":profiles,"blocked_side_profiles":asymmetry,"examples":examples}


def witness():
    full = 15
    start = (7,13,1)
    excursion = (SOURCE,-4)
    back = (SOURCE,4)
    assert excursion in menu(start,full)
    other = update(start,excursion)
    assert back in menu(other,full) and update(other,back) == start
    assert start[RECEIVER] == other[RECEIVER] and guard(start,RECEIVER) == guard(other,RECEIVER)
    return {"cycle":[start,other,start],"edits":[excursion,back],"target":[RECEIVER,-1]}


print(json.dumps({"profile_bits":["reachable","avoiding_infinite","avoiding_quiet","avoiding_exit","inevitable"],
                  "four_site_cycle":witness(),"sizes":[search(k,n) for k,n in product((3,4),repeat=2)]},
                 indent=2,sort_keys=True))
