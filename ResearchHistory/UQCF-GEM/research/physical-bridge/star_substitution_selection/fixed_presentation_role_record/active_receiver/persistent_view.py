"""Check the mixed pruning/inclusion map at every prefix of the original archive."""
from collections import Counter
from hashlib import sha1
import gzip
import json

from recursive_p1_packet import SOURCE, verifier


def project(births, retained, parents):
    """Send each initial basis vector to its nearest retained ancestor."""
    result = [0] * len(parents)
    for site in range(len(parents)):
        bit = 1 << site
        if births & bit:
            owner = site
            while not retained & (1 << owner):
                owner = parents[owner]
            result[owner] |= bit
    return result


def campaign():
    data = (SOURCE / "evidence/science/scientific/CERTIFICATE.json.gz").read_bytes()
    assert sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest() == "bafc28846f2e1704bafb9e6f8ead15caa6ac89f3"
    totals = Counter()
    witness = None
    for case in json.loads(gzip.decompress(data))["cases"]:
        spec, path = case["spec"], case["path"]
        tree = verifier.SHAPES[spec["tree"]]
        _, parents, _ = verifier.topology(tree)
        parent = (-1,) + tuple(parents[i] for i in range(1, len(parents) + 1))
        _, start, endpoint = verifier.model(tree, spec["q"], spec["k"], spec["permutation"], spec["mode"])
        verifier.path_check(tree, spec["k"], spec["q"], path, start, endpoint)
        persistent = start.copy()
        owners = [[1 << v if row >> v & 1 else 0 for v in range(len(parent))] for row in start]
        # Values re-used only within this one tree and preparation.
        forecasts = {}
        totals["calls"] += 1
        for frame, table in enumerate(path):
            if frame:
                before = path[frame - 1]
                z, = [i for i, row in enumerate(table) if row != before[i]]
                bit = table[z] ^ before[z]
                site = bit.bit_length() - 1
                if table[z] & bit:
                    assert owners[z][site] == 0
                else:
                    owners[z][parent[site]] |= owners[z][site]
                    owners[z][site] = 0
                persistent[z] &= table[z]
            failures = 0
            for z, current in enumerate(table):
                birth = start[z]
                kept = persistent[z]
                shortcut = birth & current
                for mask in (kept, shortcut):
                    if (birth, mask) not in forecasts:
                        forecasts[birth, mask] = project(birth, mask, parent)
                assert forecasts[birth, kept] == owners[z]
                assert sum(1 << i for i, units in enumerate(owners[z]) if units) == kept
                differs = forecasts[birth, shortcut] != owners[z]
                assert differs == (kept != shortcut)
                failures += differs
                if differs and witness is None:
                    witness = dict(spec=spec, frame=frame, role=z, initial=birth, current=current,
                                   persistent=kept, actual=owners[z].copy(), endpoint_shortcut=forecasts[birth, shortcut])
            totals["frames"] += 1
            totals["role_prefixes"] += len(table)
            totals["endpoint_shortcut_wrong_role_prefixes"] += failures
            totals["endpoint_shortcut_wrong_frames"] += bool(failures)
            if frame == len(path) - 1:
                totals["endpoint_shortcut_wrong_terminal_calls"] += bool(failures)
                union = 0
                for mask in persistent:
                    union |= mask
                totals["terminal_intersection_not_covering"] += union != (1 << len(parent)) - 1
                totals["terminal_intersection_not_emitted"] += persistent not in path
    return dict(counts=dict(sorted(totals.items())), first_shortcut_failure=witness)


if __name__ == "__main__":
    print(json.dumps(campaign(), sort_keys=True, indent=2))
