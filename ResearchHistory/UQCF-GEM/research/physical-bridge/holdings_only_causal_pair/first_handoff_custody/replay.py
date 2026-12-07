"""Replay the PR 191 handoff using its original structural workers and verifier."""
from collections import deque
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
STUDY = HERE.parent
sys.path.insert(0, str(STUDY))
import cover
import study

SITES = ("C1", "C2")
SOURCE_LOSS = ("C2", "x", False)
SOURCE_GAIN = ("C2", "x", True)
NEXT_LOSS = ("C1", "x", False)
NEXT_GAIN = ("C1", "x", True)


def table_key(rows):
    return tuple(sorted((site, tuple(sorted(row))) for site, row in rows.items()))


def state_key(rows, owners):
    return table_key(rows), tuple(sorted(owners.items()))


def move(rows, owners, event):
    tree, = study.completions(rows)
    assert event in study.events(rows, tree)
    site, label, gain = event
    assert site in SITES and label == "x"
    after = study.advance(rows, event)
    # Conditional P1 on each original unit. A gain extends by zero.
    new_owners = owners.copy()
    if not gain:
        for original, holder in owners.items():
            if holder == site:
                new_owners[original] = tree[site]
    assert all("x" in after[holder] for holder in new_owners.values())
    return after, new_owners


def atomic_probe(rows, tree, site):
    # Same coordinate convention as study.receipt. No grade enters either call.
    names = sorted(rows, key=lambda name: (name in tree, name))
    palette = sorted(set().union(*rows.values()))
    parents = [names.index(tree[name]) if name in tree else -1 for name in names]
    columns = [[i for i, name in enumerate(names) if label in rows[name]]
               for label in palette]
    try:
        raw = study.engine.atomic(parents, columns, palette.index("x"), names.index(site))
    except ValueError as exc:
        return {"accepted": False, "reason": str(exc)}
    _, trigger = study.atomic_verifier.verify_atomic(raw)
    # Check all output memberships against the separate signed-edit implementation.
    after = study.advance(rows, (site, "x", False))
    expected = [[i for i, name in enumerate(names) if label in after[name]]
                for label in palette]
    assert raw["after"] == expected
    encoded = json.dumps(raw, sort_keys=True, separators=(",", ":")).encode()
    return {"accepted": True, "trigger": trigger,
            "local_cover": [raw["tau_before"], raw["tau_after"]],
            "global_cover": [raw["h_before"], raw["h_after"]],
            "certificate_sha256": hashlib.sha256(encoded).hexdigest()}


def explore(initial, owners):
    queue = deque([(initial, owners, [])])
    seen = set()
    states = []
    while queue:
        rows, custody, history = queue.popleft()
        key = state_key(rows, custody)
        if key in seen:
            continue
        seen.add(key)
        tree, = study.completions(rows)
        menu = study.events(rows, tree)
        c1_probe = atomic_probe(rows, tree, "C1")
        assert c1_probe["accepted"] == (NEXT_LOSS in menu)
        outgoing = sorted(e for e in menu if e[0] in SITES and e[1] == "x")
        for e in outgoing:
            if not e[2]:
                assert atomic_probe(rows, tree, e[0])["accepted"]
            new_rows, new_custody = move(rows, custody, e)
            queue.append((new_rows, new_custody, history + [e]))
        states.append({"shortest_history": history, "original_unit_owners": custody,
                       "x_memberships": sorted(s for s, labels in rows.items() if "x" in labels),
                       "full_menu_size": len(menu), "restricted_next": outgoing,
                       "second_site_probe": c1_probe})
    return states


def matched_pair(initial, owners):
    # The arms have equal length, start together, and end in the same C2 loss.
    histories = {
        "carry_two": [SOURCE_LOSS, SOURCE_GAIN, SOURCE_LOSS, SOURCE_GAIN, SOURCE_LOSS],
        "carry_zero": [SOURCE_LOSS, NEXT_LOSS, NEXT_GAIN, SOURCE_GAIN, SOURCE_LOSS],
    }
    arms = {}
    structures = []
    for name, history in histories.items():
        rows, custody = initial, owners
        for event in history:
            rows, custody = move(rows, custody, event)
        tree, = study.completions(rows)
        menu = study.events(rows, tree)
        before = atomic_probe(rows, tree, "C1")
        after, final_owners = move(rows, custody, NEXT_LOSS)
        structures.append((table_key(rows), tree, menu, before, table_key(after)))
        arms[name] = {"history": history, "owners_before": custody,
                      "originals_forwarded": sorted(k for k, v in custody.items() if v == "C1"),
                      "owners_after": final_owners, "verified_receipt": before}
    assert structures[0] == structures[1]
    assert len([e for e in structures[0][2] if not e[2]]) == 1
    assert arms["carry_two"]["originals_forwarded"] == ["C1", "C2"]
    assert arms["carry_zero"]["originals_forwarded"] == []
    assert arms["carry_two"]["owners_after"] == arms["carry_zero"]["owners_after"]
    return arms


def incoming_amount(initial, owners):
    # Change the amount carried by the immediately preceding C2 loss, from
    # the identical whole table. The cycle pre-delivers the C2 unit to C1.
    arms = {}
    structural = []
    for name, preparation in (("fresh", []), ("pre_delivered", [SOURCE_LOSS, SOURCE_GAIN])):
        rows, custody = initial, owners
        for event in preparation:
            rows, custody = move(rows, custody, event)
        assert rows == initial
        tree, = study.completions(rows)
        first = atomic_probe(rows, tree, "C2")
        arrived = sorted(origin for origin, holder in custody.items() if holder == "C2")
        after, received = move(rows, custody, SOURCE_LOSS)
        following_tree, = study.completions(after)
        second = atomic_probe(after, following_tree, "C1")
        structural.append((table_key(after), study.events(after, following_tree), first, second))
        arms[name] = {"preparation": preparation, "units_delivered_by_last_loss": arrived,
                      "owners_before_last_loss": custody, "owners_after_last_loss": received,
                      "first_receipt": first, "second_receipt": second}
    assert structural[0] == structural[1]
    assert arms["fresh"]["units_delivered_by_last_loss"] == ["C2"]
    assert arms["pre_delivered"]["units_delivered_by_last_loss"] == []
    assert arms["fresh"]["owners_after_last_loss"] == arms["pre_delivered"]["owners_after_last_loss"]
    return arms


def main():
    rows = cover.preparation()
    archive = json.loads((STUDY / "results" / "cover.json").read_text())
    assert {s: sorted(row) for s, row in rows.items()} == archive["rows"]
    owners = {s: s for s, row in rows.items() if "x" in row}
    assert len(rows) == 17 and len(owners) == 5
    states = explore(rows, owners)
    matched = matched_pair(rows, owners)

    # At constant *complete* custody, putting x back at C2 blocks the second
    # loss. Removing that blank copy re-enables it without moving any unit.
    held, shifted = move(rows, owners, SOURCE_LOSS)
    blocked, same = move(held, shifted, SOURCE_GAIN)
    freed, unchanged = move(blocked, same, SOURCE_LOSS)
    assert shifted == same == unchanged and held == freed and blocked == rows
    positive = []
    for current in (blocked, freed):
        tree, = study.completions(current)
        positive.append(atomic_probe(current, tree, "C1"))
    assert positive[0] == {"accepted": False, "reason": "non-leaf"}
    assert positive[1] == matched["carry_two"]["verified_receipt"]
    assert positive[1]["local_cover"] == archive["trace"][1]["receipt"]["local"]
    assert len(states) == 6
    print(json.dumps({"reachable_states": states, "matched": matched,
                      "incoming_amount": incoming_amount(rows, owners),
                      "constant_custody_control": {"owners": same, "probes": positive}},
                     sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
