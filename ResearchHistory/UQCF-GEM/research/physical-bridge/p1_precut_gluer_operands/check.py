"""Enumerate genuine subchart inputs for the original P1 overlap reader."""
from collections import Counter
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path
import json
import sys


HERE = Path(__file__).resolve().parent
DEMOS = next(p / "demos" for p in HERE.parents if (p / "demos").is_dir())
sys.path.insert(0, str(DEMOS / "v16.53-four-child-boundary"))
import producer
import verifier


def archived_engine(name, directory):
    spec = spec_from_file_location(name, DEMOS / directory / "engine.py")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


gluer = archived_engine("overlap_reader", "v16.23-overlap-descent")
p1 = archived_engine("grade_transport", "v16.25-pruning-refinement-closure")
TREE = (producer.T, (), ())
RANKS = [2, 1]
START = [95, 47]
SITES = tuple(range(7))
PARENTS = (-1, 0, 1, 1, 1, 0, 0)
AMOUNTS = tuple(Fraction(i, 4) for i in range(5))


def stock_path():
    counts = Counter()
    modules = {Path(gluer.__file__).resolve().as_posix(): "overlap",
               Path(p1.__file__).resolve().as_posix(): "grade",
               Path(producer.__file__).resolve().as_posix(): "worker"}

    def observe(frame, event, arg):
        if event == "call":
            key = modules.get(frame.f_code.co_filename)
            if key == "worker":
                if frame.f_code is producer.normalize.__code__:
                    counts["normalize"] += 1
            elif key:
                counts[key] += 1

    previous = sys.getprofile()
    sys.setprofile(observe)
    try:
        path = producer.normalize(START, TREE, 2, RANKS)
    finally:
        sys.setprofile(previous)
    assert path == producer.normalize(START, TREE, 2, RANKS)
    parent_map = verifier.topology(TREE)[1]
    assert tuple(parent_map.get(v, -1) for v in SITES) == PARENTS
    end = verifier.model(TREE, RANKS, 2)[2]
    verifier.path_check(TREE, 2, RANKS, path, START, end)
    assert path[:5] == [[95, 47], [95, 63], [91, 63], [83, 63], [67, 63]]
    assert len(path) == 14 and counts["normalize"] > 0
    assert counts["grade"] == counts["overlap"] == 0
    return path, {name: counts[name] for name in ("normalize", "grade", "overlap")}


def view(mask):
    return tuple(v for v in SITES if mask & (1 << v))


def subcharts(full):
    candidates = []
    for mask in range(1, 1 << len(SITES), 2):
        sites = view(mask)
        if set(sites).issubset(full) and all(PARENTS[v] in sites for v in sites if v):
            candidates.append(sites)
    assert set(candidates) == set(p1.legal_subviews(PARENTS, full))
    return candidates


def expected_projection(chart, amount):
    # The only source atoms in this family are at 1 and 4.
    # Each is retained, falls back to 1, or falls back to the root.
    parent = 1 if 1 in chart else 0
    leaf = 4 if 4 in chart else parent
    return tuple((1 - amount) * (s == parent) + amount * (s == leaf) for s in chart)


def overlay(path, amount):
    prior = tuple(map(view, path[0]))
    rows = tuple(p1.push(PARENTS, v, expected_projection(SITES, amount)) for v in prior)
    frames = {}
    for index, masks in enumerate(path[1:5], 1):
        current = tuple(map(view, masks))
        changed, = [j for j in range(2) if prior[j] != current[j]]
        old, new = prior[changed], current[changed]
        updated = list(rows)
        if set(new) < set(old):
            updated[changed] = p1.push_between(PARENTS, old, new, rows[changed])
        else:
            assert set(old) < set(new)
            held = dict(zip(old, rows[changed]))
            updated[changed] = tuple(held.get(s, 0) for s in new)
        rows, prior = tuple(updated), current
        assert rows[1] == expected_projection(current[1], 0)
        assert rows[0] == expected_projection(current[0], amount)
        frames[index] = rows
    return frames


def probe(charts, grades):
    try:
        return gluer.glue_many(PARENTS, charts, grades, positive=True)
    except ValueError as error:
        if error.args != ("incompatible overlap sources",):
            raise
        return None


def main():
    path, calls = stock_path()
    traces = {a: overlay(path, a) for a in AMOUNTS}
    counts_by_frame = []
    for frame in range(1, 5):
        full = tuple(map(view, path[frame]))
        chart_sets = tuple(map(subcharts, full))
        counts = Counter()
        for left, right in product(*chart_sets):
            union = tuple(sorted(set(left) | set(right)))
            has_donor = 4 in left
            has_receiver = 4 in right
            if has_donor and has_receiver:
                category = "refuses_all_positive"
            elif has_donor:
                category = "returns_exact_leaf_amount"
            else:
                category = "accepts_without_amount"
            counts[category] += 1
            for a in AMOUNTS:
                inputs = (left, right)
                grades = tuple(gluer.push(PARENTS, full[i], v, traces[a][frame][i])
                               for i, v in enumerate(inputs))
                observed = probe(inputs, grades)
                assert probe(inputs[::-1], grades[::-1]) == observed
                if a and has_donor and has_receiver:
                    assert observed is None
                else:
                    expected = expected_projection(union, a if has_donor else 0)
                    assert observed == expected
                    if category == "returns_exact_leaf_amount":
                        assert observed[union.index(4)] == a
        counts_by_frame.append({"after_edit": frame, "masks": path[frame],
                                "subcharts_per_role": list(map(len, chart_sets)),
                                "pairs": sum(counts.values()),
                                **{k: counts[k] for k in ("refuses_all_positive",
                                   "returns_exact_leaf_amount", "accepts_without_amount")}})
    result = {"amounts": list(map(str, AMOUNTS)), "stock_edits": len(path)-1,
              "calls_during_stock_run": calls, "frames": counts_by_frame,
              "external_glue_many_calls": sum(x["pairs"] for x in counts_by_frame)*2*len(AMOUNTS)}
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
