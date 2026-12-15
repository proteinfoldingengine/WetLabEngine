"""Full signed-menu comparison. Transitions do not receive the scoring designations."""
import argparse
import ast
from collections import Counter
from functools import cache
from hashlib import sha256
from itertools import combinations_with_replacement, product
import json
from pathlib import Path

PIN = "25914db0c9fbdc23021ffa4b14800965988bcacc6b25cc70976becc6a34ca4ac"
SOURCE, RECEIVER = 0, 1


def bits(value):
    while value:
        b = value & -value
        yield b
        value -= b


def subset(a, b):
    return a & b == a


def guard(rows, i):
    row = rows[i]
    lower = tuple((j,r) for j,r in enumerate(rows) if j != i and subset(r,row))
    upper = tuple((j,r) for j,r in enumerate(rows) if j != i and subset(row,r))
    return row, lower, upper


@cache
def menu(rows, full):
    edits = set()
    for i in range(len(rows)):
        row, lower, upper = guard(rows, i)
        droppable = row if row.bit_count() > 1 else 0
        for _, r in lower:
            droppable &= ~r
        gainable = full ^ row
        for _, r in upper:
            gainable &= r
        edits.update((i, b) for b in bits(gainable))
        edits.update((i, -b) for b in bits(droppable))
    return frozenset(edits)


def update(rows, event):
    i, delta = event
    assert bool(rows[i] & abs(delta)) == (delta < 0)
    return rows[:i] + (rows[i] ^ abs(delta),) + rows[i+1:]


def original_menus(path):
    raw = path.read_bytes()
    assert sha256(raw).hexdigest() == PIN
    definition, = [f for f in ast.parse(raw).body if isinstance(f, ast.FunctionDef) and f.name == "menus"]
    scope = {}
    exec(compile(ast.Module(body=[definition], type_ignores=[]), str(path), "exec"), scope)
    return scope["menus"]


@cache
def trees(n):
    output = []
    for parents in product(range(-1,n), repeat=n):
        for i in range(n):
            seen = set()
            while i != -1 and i not in seen:
                seen.add(i)
                i = parents[i]
            if i != -1:
                break
        else:
            output.append(parents)
    return output


def direct(rows, full):
    def fits(rows, parents):
        rooted = rows + (full,)
        return all(subset(r,rooted[p]) for r,p in zip(rows,parents))
    compatible = [p for p in trees(len(rows)) if fits(rows,p)]
    assert compatible
    allowed = set()
    for i,r in enumerate(rows):
        for b in bits(full):
            e = (i, -b if b & r else b)
            after = update(rows,e)
            if after[i] and all(fits(after,p) for p in compatible):
                allowed.add(e)
    return allowed


def verify(k,n,original):
    full = (1 << k)-1
    site_maps = [[(i+1)%n for i in range(n)], [1,0,*range(2,n)]]
    label_maps = [[1 << ((i+1)%k) for i in range(k)], [2,1,*(1 << i for i in range(2,k))]]
    masks = [[sum(p[b.bit_length()-1] for b in bits(r)) for r in range(full+1)] for p in label_maps]
    states = tree_checks = 0
    for rows in product(range(1,full), repeat=n):
        allowed = menu(rows,full)
        mapped = {i:frozenset(bits(r)) for i,r in enumerate(rows)}
        mapped[-1] = frozenset(bits(full))
        _, ref = original(mapped)
        assert allowed == {(i, b if gain else -b) for i,b,gain in ref}
        if k == 3:
            assert allowed == direct(rows,full)
            tree_checks += 1
        for p in site_maps:
            assert menu(tuple(rows[p.index(i)] for i in range(n)),full) == {(p[i],d) for i,d in allowed}
        for p in masks:
            assert menu(tuple(p[r] for r in rows),full) == {(i,p[d] if d>0 else -p[-d]) for i,d in allowed}
        states += 1
    return {"archive_checks":states, "explicit_tree_checks":tree_checks, "permutation_checks":4*states}


@cache
def releases(rows,full):
    moves = menu(rows,full)
    options = {}
    for p,y in sorted(moves):
        if p == RECEIVER or y < 0 or not subset(rows[p],rows[RECEIVER]):
            continue
        first = (p,y)
        gained = update(rows,first)
        if full in gained:
            continue
        second_menu = menu(gained,full)
        for x in bits(rows[p]):
            second, third = (p,-x), (RECEIVER,-x)
            if second not in second_menu or third in second_menu or third in moves:
                continue
            shed = update(gained,second)
            third_menu = menu(shed,full)
            if third in third_menu:
                options[(p,x,y)] = (len(moves),len(second_menu),len(third_menu))
    return options


def release_events(signature):
    p,x,y = signature
    return [(p,y),(p,-x),(RECEIVER,-x)]


@cache
def retained(rows,full,signature):
    events = release_events(signature)
    for e in events:
        rows = update(rows,e)
    x = signature[1]
    # Keep one path per state/depth/forced status. All future moves depend only on the state.
    frontier = {(rows,True): ()}
    passed = {}
    for depth in range(3):
        next_frontier = {}
        for (state,forced), path in frontier.items():
            masked = update(state,(RECEIVER,x))
            assert full not in masked
            allowed = menu(state,full)
            masked_menu = menu(masked,full)
            for e in sorted(allowed):
                target = update(state,e)
                if full in target:
                    continue
                step_forced = forced and len(allowed) == 1
                if e[0] == RECEIVER:
                    if abs(e[1]) != x and e not in masked_menu:
                        passed.setdefault((depth,step_forced), {"intervening":path,"read":e,
                           "state":state,"masked_state":masked,"menu":sorted(allowed),"masked_menu":sorted(masked_menu)})
                elif depth < 2:
                    next_frontier.setdefault((target,step_forced),path+(e,))
        frontier = next_frontier
    return passed


def example(rows, other, full, sig):
    stages = []
    current = rows
    for e in release_events(sig):
        stages.append({"state":current,"menu":sorted(menu(current,full)),"taken":e})
        current = update(current,e)
    return {"active":rows, "other":other,"signature":sig, "stages":stages,"end":current,
            "other_releases":sorted(releases(other,full)),
            "other_initial_menu":sorted(menu(other,full))}


METRICS = ("matched_pairs","both_quiet","quiet_vs_nonempty","quiet_vs_singleton","quiet_vs_release",
           "quiet_vs_forced_release","pairs_with_any_release","pairs_only_one_side_any_release",
           "pairs_with_one_sided_signature","one_sided_signatures","one_sided_forced_releases",
           "pairs_with_record_read","pairs_with_forced_record_path","read_depth_0","read_depth_1","read_depth_2")


def search(k,n,original):
    full = (1 << k)-1
    proper = range(1,full)
    counts = Counter(dict.fromkeys(METRICS,0))
    witnesses = {}
    for source,receiver in product(proper,repeat=2):
        for others in combinations_with_replacement(proper,n-2):
            left = (source,receiver,*others)
            for bit in bits(full ^ source):
                right = update(left,(SOURCE,bit))
                if right[SOURCE] == full or guard(left,RECEIVER) != guard(right,RECEIVER):
                    continue
                counts["matched_pairs"] += 1
                ml,mr = menu(left,full),menu(right,full)
                rl,rr = releases(left,full),releases(right,full)
                quiet_split = bool(ml) != bool(mr)
                counts["both_quiet"] += not ml and not mr
                counts["quiet_vs_nonempty"] += quiet_split
                counts["quiet_vs_singleton"] += quiet_split and len(ml)+len(mr)==1
                counts["quiet_vs_release"] += quiet_split and bool(rl or rr)
                counts["pairs_with_any_release"] += bool(rl or rr)
                counts["pairs_only_one_side_any_release"] += bool(rl) != bool(rr)
                one_sided = set(rl) ^ set(rr)
                counts["pairs_with_one_sided_signature"] += bool(one_sided)
                counts["one_sided_signatures"] += len(one_sided)
                flags = set()
                for sig in sorted(one_sided):
                    a,b = (left,right) if sig in rl else (right,left)
                    forced = releases(a,full)[sig] == (1,1,1)
                    if forced:
                        flags.add("one_sided_forced_releases")
                        if quiet_split:
                            flags.add("quiet_vs_forced_release")
                    if "release" not in witnesses:
                        witnesses["release"] = example(a,b,full,sig)
                    for (depth,tail_forced), record in retained(a,full,sig).items():
                        flags.update(("pairs_with_record_read",f"read_depth_{depth}"))
                        if forced and tail_forced:
                            flags.add("pairs_with_forced_record_path")
                        key = f"record_depth_{depth}"
                        if key not in witnesses:
                            witnesses[key] = {**example(a,b,full,sig),**record}
                counts.update(flags)
    return {"labels":k,"nonroot_sites":n,"counts":counts,"examples":witnesses,"verification":verify(k,n,original)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("archive",type=Path)
    original = original_menus(parser.parse_args().archive)
    results = [search(k,n,original) for k,n in product((3,4),repeat=2)]
    print(json.dumps(results,sort_keys=True,indent=2))
