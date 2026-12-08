"""Enumerate the frozen matched-receiver test. No arguments are passed to select an edit."""
import argparse
import ast
from collections import Counter
from functools import cache
from hashlib import sha256
from itertools import combinations_with_replacement, product
import json
from pathlib import Path

ARCHIVE_HASH = "25914db0c9fbdc23021ffa4b14800965988bcacc6b25cc70976becc6a34ca4ac"
SOURCE, RECEIVER = 0, 1  # For scoring only. The transition does not read them.


def bits(value):
    while value:
        bit = value & -value
        yield bit
        value -= bit


def inputs(rows, site):
    own = rows[site]
    supports = tuple((i, r) for i, r in enumerate(rows) if i != site and r & own == r)
    return own, supports


@cache
def losses(rows):
    allowed = set()
    for i, row in enumerate(rows):
        if row.bit_count() < 2:
            continue
        available = row
        for _, witness in inputs(rows, i)[1]:
            available &= ~witness
        allowed.update((i, bit) for bit in bits(available))
    return frozenset(allowed)


def toggle(rows, site, bit):
    return rows[:site] + (rows[site] ^ bit,) + rows[site + 1:]


def forced_prefix(rows):
    trace = []
    while len(menu := losses(rows)) == 1:
        (event,) = menu
        trace.append((rows, event))
        rows = toggle(rows, *event)
    return trace, rows


def archived_menus(path):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != ARCHIVE_HASH:
        raise ValueError("Unexpected archived source")
    tree = ast.parse(raw)
    # Load only the unchanged standalone menus definition, avoiding archive CLI imports.
    definition, = [f for f in tree.body if isinstance(f, ast.FunctionDef) and f.name == "menus"]
    scope = {}
    exec(compile(ast.Module(body=[definition], type_ignores=[]), str(path), "exec"), scope)
    return scope["menus"]


def archive_view(rows, palette, original):
    mapped = {i: frozenset(bits(r)) for i, r in enumerate(rows)}
    mapped[-1] = frozenset(bits(palette))
    _, universal = original(mapped)
    return universal


@cache
def rooted_trees(n):
    trees = []
    for parents in product(range(-1, n), repeat=n):
        for start in range(n):
            seen = set()
            current = start
            while current != -1 and current not in seen:
                seen.add(current)
                current = parents[current]
            if current != -1:
                break
        else:
            trees.append(parents)
    return trees


def tree_losses(rows, palette):
    def fits(state, parents):
        with_root = state + (palette,)
        return all(r & with_root[p] == r for r, p in zip(state, parents))

    compatible = [p for p in rooted_trees(len(rows)) if fits(rows, p)]
    assert compatible
    return {(i, bit) for i, row in enumerate(rows) if row.bit_count() > 1 for bit in bits(row)
            if all(fits(toggle(rows, i, bit), p) for p in compatible)}


def verify_states(k, n, original):
    palette = (1 << k) - 1
    counts = Counter()
    # A cycle and an adjacent swap generate each full permutation group.
    site_maps = [[(i + 1) % n for i in range(n)], [1, 0, *range(2, n)]]
    label_maps = [[1 << ((i + 1) % k) for i in range(k)], [2, 1, *(1 << i for i in range(2, k))]]
    renamings = [[sum(m[b.bit_length()-1] for b in bits(x)) for x in range(palette + 1)]
                 for m in label_maps]
    for rows in product(range(1, palette), repeat=n):
        allowed = losses(rows)
        reference = archive_view(rows, palette, original)
        assert allowed == {(i, b) for i, b, gain in reference if not gain}
        counts["archived_state_checks"] += 1
        if k == 3:
            assert allowed == tree_losses(rows, palette)
            counts["explicit_tree_state_checks"] += 1
        for m in site_maps:
            new_rows = tuple(rows[m.index(i)] for i in range(n))
            assert losses(new_rows) == {(m[i], b) for i, b in allowed}
        for m in renamings:
            assert losses(tuple(m[row] for row in rows)) == {(i, m[b]) for i, b in allowed}
        counts["covariance_generator_checks"] += 4
    return counts


def causal_reads(trace, palette):
    reads = []
    for index, (_, (receiver, bit)) in enumerate(trace):
        if receiver != RECEIVER:
            continue
        for later in range(index + 1, len(trace)):
            before, event = trace[later]
            assert not (before[receiver] & bit)
            masked = toggle(before, receiver, bit)
            assert all(0 < row < palette for row in masked)
            if event not in losses(masked):
                reads.append({"write": index, "read": later, "reader": event[0],
                              "masked_state": masked, "masked_menu": sorted(losses(masked))})
    return reads


def classify(idle, active, palette):
    trace, end = forced_prefix(active)
    reads = causal_reads(trace, palette)
    flags = ["idle_vs_singleton"]
    if any(event[0] == RECEIVER for _, event in trace):
        flags.append("receiver_acts")
    for same, key in ((True, "receiver_uses_record"), (False, "another_site_uses_record")):
        if any((r["reader"] == RECEIVER) == same for r in reads):
            flags.append(key)
    return flags, {"idle": idle, "active": active, "trace": trace, "end": end,
                   "end_menu": sorted(losses(end)), "record_controls": reads}


def search(k, n, original):
    palette = (1 << k) - 1
    canonical_rows = range(1, palette)
    totals = {s: Counter() for s in ("row_only", "guard_inputs")}
    witnesses = {}
    for src, recv in product(canonical_rows, repeat=2):
        for others in combinations_with_replacement(canonical_rows, n-2):
            left = (src, recv, *others)
            for bit in bits(palette ^ src):
                right = toggle(left, SOURCE, bit)
                if right[SOURCE] == palette:
                    continue
                scopes = ["row_only"]
                if inputs(left, RECEIVER) == inputs(right, RECEIVER):
                    scopes.append("guard_inputs")
                for scope in scopes:
                    totals[scope]["pairs"] += 1
                lm, rm = losses(left), losses(right)
                if sorted((len(lm), len(rm))) != [0, 1]:
                    continue
                idle, active = (right, left) if lm else (left, right)
                flags, witness = classify(idle, active, palette)
                for scope in scopes:
                    totals[scope].update(flags)
                    for flag in flags:
                        name = scope + "/" + flag
                        if name not in witnesses:
                            witnesses[name] = witness
    # Score the bidirectional native menu on each exhibited pair including gains.
    for w in witnesses.values():
        w["signed_menu_sizes"] = {key:len(archive_view(w[key], palette, original))
                                  for key in ("idle", "active")}
    keys = ("pairs", "idle_vs_singleton", "receiver_acts", "receiver_uses_record", "another_site_uses_record")
    return {"labels": k, "nonroot_sites": n, "verification": verify_states(k,n,original),
            "counts": {s:{key:c[key] for key in keys} for s,c in totals.items()}, "witnesses":witnesses}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("archived_unbounded", type=Path)
    original = archived_menus(parser.parse_args().archived_unbounded)
    print(json.dumps([search(k,n,original) for k,n in product((3,4),repeat=2)],
                     sort_keys=True, indent=2))
