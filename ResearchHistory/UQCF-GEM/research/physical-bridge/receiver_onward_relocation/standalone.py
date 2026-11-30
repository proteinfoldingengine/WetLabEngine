"""Execute the local continuation using only a registered standalone relocation as input."""
from collections import Counter
import json
from random import Random

from receiver import core_size
from experiment import (core, fingerprint, make_case, m5, parts, predicate_core,
                        produce, shifted, support, verify_record)
from test_destination import alternative_leg, relabel
from test_registers import assemble, run_registers


def paired_case():
    groups = [(0, 1), (2, 3, 4, 5), (6, 7, 8)]
    rows = core(parts((2, 4, 3)), 3, True)
    original = list(range(len(rows)))
    shuffled = original.copy()
    Random(181).shuffle(shuffled)
    runs, totals = [], Counter()
    for rotation in range(3):
        ordered = shifted(groups, rotation)
        names = sum(ordered, ())
        ids = {v: i for i, v in enumerate(names)}
        donor = ordered.index(groups[1])
        target = (donor + 1) % 3
        for order_name, order in (("original", original), ("reversed", original[::-1]), ("shuffle181", shuffled)):
            initial = relabel([rows[i] for i in order], ids)
            sizes = list(map(len, ordered))
            def command(kind, choice):
                return make_case("M5", kind, 9, [3] * len(rows), 6, initial, choice,
                                 form="cyclic", h=3, sizes=sizes, extras="P", d=0)
            solo, balancing = command("relocate", [donor, target]), command("balance", {})
            if rotation == 0 and order_name == "original":
                required = [solo, balancing]
                for case in m5({}):
                    if case in required:
                        required.remove(case)
                    if not required:
                        break
                assert not required
            stopped = produce(solo)
            assert not verify_record(solo, stopped)
            path = [relabel(frame, names) for frame in stopped["path"]]
            holdings, times = run_registers(path, range(9))
            totals["stock_standalone_runs"] += 1
            before_return = path[:-1] + [path[-2]] * 5
            short_holds, short_times = run_registers(before_return, range(9))
            assert not short_holds and not short_times
            totals["prefix_and_stuttering_no_write"] += 1
            # Compute the continuing caller only after the registers have committed.
            continued = produce(balancing)
            assert not verify_record(balancing, continued)
            m, n = continued["facts"]["balancing"]
            assert stopped["path"] == continued["path"][:m["end"] + 1]
            assert len(times) == 9 and set(times.values()) == {len(path) - 1}
            relation = assemble(holdings)
            y, actual = names[m["label"]], names[n["label"]]
            A, B, C = map(frozenset, groups)
            expected = predicate_core((C, A | {y}, B - {y}))
            assert relation == expected
            assert support(path[-1]) != relation
            stock = support(relabel(continued["path"][n["end"]], names))
            assert (relation == stock) == (actual == y)
            if actual != y:
                after = (C | {y}, A, B - {y})
                encoded = [{ids[v] for v in grp} for grp in after]
                lifted = alternative_leg(balancing, continued, n, encoded, ids[y])
                assert support(relabel(lifted[-1], names)) == relation
            totals["all_nine_commit_at_return"] += 1
            totals["exact_stock_successor" if actual == y else "exact_alternate_lift"] += 1
            entry = {"rotation": rotation, "row_order": order_name, "return_frame": len(path) - 1,
                     "incoming": y, "stock_onward": actual, "local_successor_sha256": fingerprint(relation)}
            if rotation == 0 and order_name == "original":
                # The final primitive addition completes the only full row, which all sites can see.
                changed = [(i, sorted(set(old) ^ set(new))) for i, (old, new) in
                           enumerate(zip(path[-2], path[-1])) if old != new]
                assert len(changed) == 1 and len(path[-1][changed[0][0]]) == 9
                entry.update({"initial_triples": len(support(path[0])), "at_return_triples": len(support(path[-1])),
                              "generated_triples": len(relation), "last_primitive_change": changed,
                              "target_witness_added": sorted(A | {y}),
                              "common_global_prefix_frames": len(path)})
                assert A | {y} not in support(path[-1]) and A | {y} in relation
            runs.append(entry)
    shapes = []
    for a in range(1, 8):
        for b in range(1, 9 - a):
            c = 9 - a - b
            groups_of_shape = tuple(frozenset(g) for g in parts((a, b, c)))
            if core_size(groups_of_shape) == len(rows):
                shapes.append([a, b, c])
    return {"totals": totals, "triple_count_33_shapes": shapes, "runs": runs}


if __name__ == "__main__":
    print(json.dumps(paired_case(), indent=2, sort_keys=True))
