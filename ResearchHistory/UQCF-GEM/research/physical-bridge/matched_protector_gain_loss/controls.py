"""Follow-up test of legal paired paths with and without the receiver's release."""
from collections import Counter
from itertools import combinations_with_replacement, product
import json

from check import RECEIVER, SOURCE, bits, guard, menu, release_events, releases, update


def compare_paths(start, full, signature):
    first, second, release = release_events(signature)
    common = update(update(start,first),second)
    released = update(common,release)
    frontier = {(released,common): ()}
    records = []
    for depth in range(3):
        following = {}
        for (active,held),path in frontier.items():
            assert update(active,(RECEIVER,signature[1])) == held
            active_menu, held_menu = menu(active,full), menu(held,full)
            for e in sorted(active_menu):
                if full in update(active,e):
                    continue
                if e[0] == RECEIVER and abs(e[1]) != signature[1] and e not in held_menu:
                    records.append({"start":start,"signature":signature,"common":common,"outside":path,
                                    "released":active,"held":held,"read":e,"already_legal":e in menu(start,full),
                                    "released_menu":sorted(active_menu),"held_menu":sorted(held_menu)})
                if depth < 2 and e[0] != RECEIVER and e in held_menu:
                    next_pair = (update(active,e),update(held,e))
                    assert full not in next_pair[1]
                    following.setdefault(next_pair,path+(e,))
        frontier = following
    return records


def controls(k,n):
    full = (1 << k)-1
    proper = range(1,full)
    counts = Counter({"reachable_mask_pairs":0, "read_already_available_pairs":0, "read_initially_unavailable_pairs":0})
    examples = {}
    for s,r in product(proper, repeat=2):
        for other in combinations_with_replacement(proper,n-2):
            left = (s,r,*other)
            for b in bits(full ^ s):
                right = update(left,(SOURCE,b))
                if right[SOURCE] == full or guard(left,RECEIVER) != guard(right,RECEIVER):
                    continue
                left_releases, right_releases = releases(left,full), releases(right,full)
                flags = set()
                for sig in sorted(set(left_releases) ^ set(right_releases)):
                    start = left if sig in left_releases else right
                    for rec in compare_paths(start,full,sig):
                        flags.add("reachable_mask_pairs")
                        key = "read_already_available_pairs" if rec["already_legal"] else "read_initially_unavailable_pairs"
                        flags.add(key)
                        examples.setdefault(key,rec)
                counts.update(flags)
    return {"labels":k,"nonroot_sites":n,"counts":counts,"examples":examples}


if __name__ == "__main__":
    print(json.dumps([controls(k,n) for k,n in product((3,4),repeat=2)],indent=2,sort_keys=True))
