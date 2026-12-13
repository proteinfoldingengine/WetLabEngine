"""Independent physical-site set reconstruction. No imports from the producer or stock checker."""
from collections import Counter
from itertools import combinations, groupby, permutations, product
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
LETTERS = {"S": 4, "M": 7, "O": 8}
PALETTE = (0, 1, 2)
ROOTS = (1, 2, 3, 9)
START_ROWS = ((0,1,2),(0,),(1,),(0,1),(0,1),(0,),(0,),(1,),(0,),(0,1,2),(0,),(1,),(2,))


def hitting(rows):
    for size in (1,2,3):
        if any(all(set(choice) & row for row in rows) for choice in combinations(PALETTE,size)):
            return size
    raise ValueError("uncovered child")


def encode(rows):
    return [sum(1 << site for site, row in enumerate(rows) if z in row) for z in PALETTE]


class History:
    def __init__(self, state):
        self.rows = [set(row) for row in state]
        self.path = [encode(self.rows)]

    def edit(self, site, label, add):
        if add == (label in self.rows[site]):
            raise ValueError("nonprimitive or repeated assignment")
        if add:
            self.rows[site].add(label)
        else:
            self.rows[site].remove(label)
        self.path.append(encode(self.rows))

    def recolor(self, region, old, new):
        if any(new in self.rows[u] for u in region):
            raise ValueError("occupied destination")
        footprint = [u for u in region if old in self.rows[u]]
        for u in footprint:
            self.edit(u,new,True)
        for u in reversed(footprint):
            self.edit(u,old,False)


def ternary(history, branches):
    rows = history.rows
    palette = sorted(rows[3])
    assert len(palette) == 2
    pair, anchor = next(((a,b),z) for a,b in combinations(branches,2)
                        for z in palette if z in rows[a] & rows[b])
    for u in branches:
        roles = [z for z in palette if z in rows[u]]
        if u in pair:
            roles.sort(key=lambda z: z != anchor)
        if u == 4:
            # Rank-one binary children inherit the first role. Expansion of every leaf
            # precedes the return and trim of each individual leaf.
            for leaf in (5,6):
                for z in roles:
                    if z not in rows[leaf]:
                        history.edit(leaf,z,True)
            for leaf in (5,6):
                for z in roles[1:]:
                    history.edit(leaf,z,False)
        for z in roles[1:]:
            history.edit(u,z,False)
    targets = (palette[0],palette[1],palette[0])
    for u, want in zip(branches,targets):
        old, = rows[u]
        if old != want:
            history.recolor((4,5,6) if u==4 else (u,),old,want)
    return [anchor,list(pair)]


def outer_route(history, branches):
    rows = history.rows
    widths = (1,1,2,3)
    possible = [tuple(map(set,combinations(PALETTE,w))) for w in widths]
    target = next(option for option in product(*possible) if hitting(option)==2)
    for u in ROOTS:
        for z in PALETTE:
            if z not in rows[u]:
                history.edit(u,z,True)
    for u, keep in zip(ROOTS,target):
        interior = []
        if u==3:
            for b in branches:
                interior.extend((4,5,6) if b==4 else (b,))
        if u==9:
            interior = [10,11,12]
        for z in PALETTE:
            if z in keep:
                continue
            used = set().union(*(rows[v] for v in interior))
            if z in used:
                free = min(rows[u]-used)
                history.recolor(interior,z,free)
            history.edit(u,z,False)


def state_at(masks):
    return [{z for z, mask in enumerate(masks) if mask & (1 << site)} for site in range(13)]


def fixed_siblings(history):
    # Both singletons have no recursive updates. The other ternary star is already
    # in disjoint rank-three canonical order in each call.
    assert history.rows[9:13] == [set(PALETTE),{0},{1},{2}]


def generate(order):
    branches = tuple(LETTERS[c] for c in order)
    h = History(START_ROWS)
    fixed_siblings(h)
    first = ternary(h,branches)
    end = len(h.path)-1
    before, after = h.path[-2:]
    eligible = before[1] & 16 and [a^b for a,b in zip(before,after)] == [0,16,0]
    if eligible:
        assert not before[1] & 96 and state_at(before)[4] >= {0,1}
        alternate = History(state_at(before))
        prefix = h.path[:end]
        fixed_siblings(alternate)
        outer_route(alternate,branches)
    fixed_siblings(h)
    outer_route(h,branches)
    entry = len(h.path)-1
    if eligible:
        assert len(alternate.path) == len(h.path[end:])
        assert all([x^y for x,y in zip(a,b)] == [0,16,0]
                   for a,b in zip(alternate.path,h.path[end:]))
        assert hitting([h.rows[b] for b in branches]) == hitting([alternate.rows[b] for b in branches]) == 2
        assert h.rows[5:7] == alternate.rows[5:7]
    second = ternary(h,branches)
    fixed_siblings(h)
    result = dict(order=order, factual=h.path, first_end=end, second_entry=entry,
                  first_anchor=first, actual_anchor=second, eligible=bool(eligible), control=None)
    if eligible:
        alt_entry = end-1 + len(alternate.path)-1
        alt_choice = ternary(alternate,branches)
        fixed_siblings(alternate)
        result.update(control=prefix[:-1]+alternate.path, control_entry=alt_entry,
                      control_anchor=alt_choice, cut_frame=end, lift_edits=entry-end)
    return result


def profile(rows, branches):
    children = {0:ROOTS, 3:branches, 4:(5,6), 9:(10,11,12)}
    if rows[0] != set(PALETTE) or any(not row for row in rows):
        raise ValueError("invalid holding")
    for parent, kids in children.items():
        if any(not rows[kid] <= rows[parent] for kid in kids):
            raise ValueError("invalid nested support")
    return [hitting([rows[u] for u in kids]) for kids in children.values()]


def independent_peak(path,order):
    branches = tuple(LETTERS[c] for c in order)
    ranks = [2,2,1,3]
    total = []
    for i, masks in enumerate(path):
        if i and sum((a^b).bit_count() for a,b in zip(masks,path[i-1])) != 1:
            raise ValueError("nonprimitive adjacent frames")
        total.append(sum(abs(x-y) for x,y in zip(profile(state_at(masks),branches),ranks)))
    if total[0] or total[-1] or max(total)>1:
        raise ValueError("profile excursion")
    return max(total)


def words(path,start,site):
    return [list(row) for row,_ in groupby(tuple(z for z in PALETTE if frame[z] & (1 << site))
                                           for frame in path[start:])]


def compare(rows):
    universe = sorted("".join(s) for s in permutations(LETTERS))
    if Counter(r["order"] for r in rows) != Counter(universe):
        raise ValueError("incorrect or duplicated presentation")
    report = {}
    for record in rows:
        order = record["order"]
        derived = generate(order)
        for field, value in derived.items():
            if record.get(field) != value:
                raise ValueError(f"{order} mismatch at {field}")
        if record["peak"] != independent_peak(derived["factual"], order):
            raise ValueError("incorrect factual peak")
        if derived["eligible"]:
            if record["control_peak"] != independent_peak(derived["control"], order):
                raise ValueError("incorrect control peak")
            actual = {site:words(record["factual"],record["second_entry"],site) for site in (5,6)}
            control = {site:words(record["control"],record["control_entry"],site) for site in (5,6)}
            assert record["factual"][-1] == record["control"][-1]
            report[order] = dict(factual_receiver_words=actual, restored_receiver_words=control,
                                 factual_edits=len(record["factual"])-1,
                                 control_edits=len(record["control"])-1,
                                 cut_frame=record["cut_frame"], reread_frame=record["second_entry"],
                                 lift_edits=record["lift_edits"], anchor=record["actual_anchor"],
                                 restored_anchor=record["control_anchor"])
        else:
            report[order] = {"eligible":False}
    return report


def reject(test, records, name):
    try:
        test(records)
    except ValueError:
        return name
    raise AssertionError(f"corruption accepted: {name}")


def main():
    import copy
    records = json.loads((HERE/"paths.json").read_text())
    report = compare(records)
    predicted = report["OMS"]
    for site in (5,6):
        assert predicted["factual_receiver_words"][site] == [[2],[1,2],[1]]
        assert predicted["restored_receiver_words"][site] == [[2],[1,2],[2],[1,2],[1]]
    controls = []
    controls.append(reject(compare,records[:-1],"missing presentation"))
    controls.append(reject(compare,records[:-1]+[records[0]],"duplicate replaces a presentation"))
    swapped = copy.deepcopy(records)
    swapped[0]["order"],swapped[1]["order"] = swapped[1]["order"],swapped[0]["order"]
    controls.append(reject(compare,swapped,"wrong physical order identification"))
    focal = next(i for i,r in enumerate(records) if r["order"]=="OMS")
    wrong = copy.deepcopy(records)
    wrong[focal]["cut_frame"] += 1
    controls.append(reject(compare,wrong,"wrong contraction boundary"))
    wrong = copy.deepcopy(records)
    rr = wrong[focal]
    idx = next(i for i in range(rr["second_entry"]+1,len(rr["factual"]))
               if rr["factual"][i][1] & 32 and not rr["factual"][i-1][1]&32)
    rr["factual"][idx][1] ^= 32|64
    controls.append(reject(compare,wrong,"substituted receiving leaf edit"))
    print(json.dumps(dict(presentations=report,rejected=controls),indent=2,sort_keys=True))


if __name__ == "__main__":
    main()
