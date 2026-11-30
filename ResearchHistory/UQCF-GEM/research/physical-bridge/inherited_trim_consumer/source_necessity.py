"""Test whether case 813's receiver history requires the earlier source cut."""
import gzip
import hashlib
import json
from pathlib import Path
import sys


HERE = Path(__file__).resolve().parent
STOCK = HERE.parents[2] / "demos/v16.52-recursive-ternary-composition"
sys.path.insert(0, str(STOCK))
import producer as p
import verifier as v


def local_words(path, site):
    out = []
    for state in path:
        word = tuple(j for j, mask in enumerate(state) if mask >> site & 1)
        if not out or out[-1] != word:
            out.append(word)
    return out


def main():
    blob = (STOCK / "evidence/science/scientific/CERTIFICATE.json.gz").read_bytes()
    archive_sha = hashlib.sha256(blob).hexdigest()
    assert archive_sha == "374769815047dbfeebf14cc73b628ca4510dc385075cfb67e440b5a20533f0b9"
    row = json.loads(gzip.decompress(blob))["cases"][813]
    spec = row["spec"]
    assert spec == dict(tree="G", q=[2, 1, 2, 2], k=4,
                        permutation="reversal", mode="inflated")
    tree, q, k = p.TREES["G"], spec["q"], spec["k"]
    _, start, end = v.model(tree, q, k, spec["permutation"], spec["mode"])
    stock = p.normalize(start, tree, k, q)
    assert row["failure"] is None and row["start"] == start and row["path"] == stock

    # Stock F16 removes label 2 at source site 5; stock F22 restores it.  Cancel
    # those two inverse edits while preserving every intervening primitive edit.
    def restore_source(state):
        z = state[:]
        z[2] |= 1 << 5
        return z

    assert restore_source(stock[16]) == stock[15]
    assert restore_source(stock[21]) == stock[22]
    assert all(not state[2] & (1 << 5) for state in stock[16:22])
    splice = stock[:16] + [restore_source(state) for state in stock[17:22]] + stock[23:]
    assert splice[20] == stock[22] and splice[21:] == stock[23:]
    assert len(stock) == 42 and len(splice) == 40
    assert all(state[2] & (1 << 5) for state in splice)

    stock_bad = [i for i, state in enumerate(stock) if v.profile_check(tree, k, state) != q]
    splice_bad = [i for i, state in enumerate(splice) if v.profile_check(tree, k, state) != q]
    assert stock_bad == splice_bad == [13]
    stock_peaks = v.path_check(tree, k, q, stock, start, end)
    splice_peaks = v.path_check(tree, k, q, splice, start, end)
    assert stock_peaks == splice_peaks == [1, 1, 1]

    receiver = 7
    stock_word = local_words(stock, receiver)
    splice_word = local_words(splice, receiver)
    expected_word = [(0, 1), (0,), (0, 1), (1,), (1, 2), (2,)]
    assert stock_word == splice_word == expected_word
    stock_first = next(i for i, state in enumerate(stock) if state[2] >> receiver & 1)
    splice_first = next(i for i, state in enumerate(splice) if state[2] >> receiver & 1)
    assert (stock_first, splice_first) == (23, 21)
    assert all(state[2] >> receiver & 1 for state in stock[stock_first:])
    assert all(state[2] >> receiver & 1 for state in splice[splice_first:])

    # The paths differ only at source site 5 until the exact rejoin.  No other
    # site's complete holding word changes.
    nodes = p.layout(tree)
    differing_sites = []
    for site in range(len(nodes)):
        if local_words(stock, site) != local_words(splice, site):
            differing_sites.append(site)
    assert differing_sites == [5]

    # A direct receiver insertion while parent support is absent is not an
    # admissible substitute for the inherited write.
    rejecting = stock[16][:]
    rejecting[2] |= 1 << receiver
    try:
        v.profile_check(tree, k, rejecting)
    except v.InterfaceNotPreserved as exc:
        rejecting_error = str(exc)
    else:
        raise AssertionError("direct receiver insertion unexpectedly admitted")
    assert rejecting_error == "state admission"

    return dict(
        archive_sha256=archive_sha,
        spec=spec,
        stock=dict(frames=len(stock), source_cut=16, source_restore=22,
                   receiver_first_acquisition=stock_first, peaks=stock_peaks,
                   endpoint=stock[-1]),
        splice=dict(frames=len(splice), exact_rejoin_index=20,
                    corresponding_stock_index=22,
                    receiver_first_acquisition=splice_first, peaks=splice_peaks,
                    endpoint=splice[-1]),
        receiver=receiver,
        receiver_local_word=[list(word) for word in stock_word],
        sites_with_changed_local_word=differing_sites,
        rejecting_direct_receiver_insertion=dict(error=rejecting_error,
                                                   required_profile=q),
        scope="admissible splice; not a second output of the stock normalizer",
    )


if __name__ == "__main__":
    print(json.dumps(main(), indent=2, sort_keys=True))
