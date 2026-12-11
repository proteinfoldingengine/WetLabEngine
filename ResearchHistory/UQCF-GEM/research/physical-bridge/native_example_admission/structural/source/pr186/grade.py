"""Post hoc corollary: evaluate the historical P1 map for a specified deletion of X."""
import json

from importlib.util import module_from_spec, spec_from_file_location
from write import completions, initial, write
from replay import DEMOS, serialize

spec = spec_from_file_location('holdings_v1623_push', DEMOS / 'v16.23-overlap-descent/engine.py')
p1 = module_from_spec(spec)
spec.loader.exec_module(p1)


def grade_map(rows, edges):
    _, sites, parents = serialize(edges, rows, 'ABCD', False)
    full = list(range(len(sites)))
    focal = sites.index('X')
    keep = [i for i in full if i != focal]
    assert all(parents[i] != focal for i in full)
    # Compare the entire linear operator on the coordinate basis plus an identity control.
    for source in full:
        values = [int(i == source) for i in full]
        result = p1.push(parents, full, keep, values)
        expected_row = parents[focal] if source == focal else source
        assert result == tuple(int(i == expected_row) for i in keep)
        assert p1.push(parents, full, full, values) == tuple(values)
    result = dict(zip((sites[i] for i in keep), p1.push(parents, full, keep, [1]*len(full))))
    changed, = [s for s in result if result[s] != 1]
    assert result[changed] == 2 and sum(result.values()) == len(full)
    return changed


def main():
    cases = {}
    for marker in (None, 2, 5):
        rows = initial(marker, True)
        after, _ = write(rows, False, False)
        cases[str(marker)] = {}
        for phase, data in [('before',rows), ('after',after)]:
            trees = completions(data)
            destinations = sorted({grade_map(data, tree) for tree in trees})
            cases[str(marker)][phase] = dict(trees=len(trees), possible_destinations=destinations)
    assert cases['2']['after']['possible_destinations'] == ['B']
    assert cases['5']['after']['possible_destinations'] == ['A']
    assert cases['None']['before'] == cases['None']['after']
    return cases


if __name__ == '__main__':
    print(json.dumps(main(), indent=2, sort_keys=True))
