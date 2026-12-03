"""Check the pre-anchor witness and both crossed presentation controls."""
import json

from check import initial_owners, original, producer, transfer, verifier

TREE = (((), (), ()), ((), (), ()))
SITES = "RSABCPUVW"
ROWS = {"R": (0, 1, 2, 3), "S": (0, 1, 2, 3), "A": (0, 3),
        "B": (1,), "C": (2,), "P": (0, 1, 2, 3),
        "U": (0, 1), "V": (0, 1), "W": (3,)}
PALETTES = ([0, 3, 2, 1], [3, 0, 1, 2])


def record(raw, units, names, palette):
    rows = {name: sorted(role for j, role in enumerate(palette)
                         if raw[j] & (1 << names.index(name))) for name in SITES}
    owners = {}
    for role_index, role in enumerate(palette):
        for site, origins in enumerate(units[role_index]):
            for b, birth in enumerate(names):
                if origins & (1 << b):
                    key = str(role) + "@" + birth
                    assert key not in owners
                    owners[key] = names[site]
    assert len(owners) == sum(map(len, ROWS.values()))
    return dict(holdings=rows, original_owners=owners)


def stock_run(order, palette):
    names = "RS" + order + "PUVW"
    start = [sum(1 << v for v, name in enumerate(names) if role in ROWS[name])
             for role in palette]
    ranks = verifier.profile_check(TREE, 4, start)
    assert ranks == [1, 3, 2]
    path = producer.normalize(start, TREE, 4, ranks)
    _, _, end = verifier.model(TREE, ranks, 4)
    verifier.path_check(TREE, 4, ranks, path, start, end)
    case = dict(spec=dict(k=4, q=ranks), start=start, path=path)
    events, anchors = original(case, TREE)
    first_anchor, parent, label = anchors[0]
    assert names[parent] == "P" and palette[label] == 0
    _, parents, _ = verifier.topology(TREE)
    units = initial_owners(start, len(names))
    prefix, edits = [], []
    for index, event in enumerate(events):
        if index == first_anchor:
            # The only intersecting pair at the actual read is U,V.
            rows = record(path[index], units, names, palette)["holdings"]
            assert set(rows["U"]) & set(rows["V"]) == {0, 1}
            assert not (set(rows["U"]) | set(rows["V"])) & set(rows["W"])
        if index < first_anchor:
            z, v = event["label"], event["site"]
            cargo = sorted(names[b] for b in range(len(names)) if units[z][v] & (1 << b))
            prefix.append(record(path[index], units, names, palette))
            edits.append(dict(site=names[v], role=palette[z], sign=event["sign"],
                              originals=cargo))
        transfer(units, event, parents)
    return (dict(order=order, palette=palette, pre_anchor_edits=edits,
                 first_anchor=dict(frame=first_anchor, site="P", pair=["U", "V"], role=0),
                 complete_path_edits=len(events)), prefix, events, names)


def main():
    arms, prefixes = [], []
    for order in ("BCA", "CBA"):
        for palette in PALETTES:
            arm, prefix, events, names = stock_run(order, palette)
            removed, birth = (1, "B") if palette == PALETTES[0] else (2, "C")
            parent_loss = dict(site="S", role=removed, sign="-", originals=[birth, "S"])
            assert arm["pre_anchor_edits"][-1] == parent_loss
            if (order, palette) in [("BCA", PALETTES[0]), ("CBA", PALETTES[1])]:
                gained = 3 - removed
                edits = arm["pre_anchor_edits"]
                assert edits[7] == dict(site="A", role=gained, sign="+", originals=[])
                assert edits[8:] == [dict(site="A", role=removed, sign="-", originals=[]),
                                     parent_loss]
                assert events[8]["primitive"] == "replace_role"
                assert events[7]["invocation"] == events[8]["invocation"]
                assert names[events[8]["operand_root"]] == "A"
            arms.append(arm)
            prefixes.append(prefix)
    midpoint = prefixes[0][8]
    assert prefixes[-1][8] == midpoint
    assert arms[0]["first_anchor"] == arms[-1]["first_anchor"]
    assert all(prefix[0] == prefixes[0][0] for prefix in prefixes)
    for arm, prefix in zip(arms, prefixes):
        arm["common_state_frames_before_anchor"] = [
            i for i, state in enumerate(prefix) if state == midpoint]
    return dict(common_midpoint=midpoint, arms=arms)


if __name__ == "__main__":
    print(json.dumps(main(), sort_keys=True, indent=2))
