"""Exact access tests on the protected, matched-total Path-A preparation.

Usage: python check.py PATH_TO_V16_52 [PATH_TO_STAR_SUBSTITUTION_SELECTION]
"""
from collections import Counter
from fractions import Fraction
from hashlib import sha1
from itertools import permutations, product
import importlib.util
import json
from pathlib import Path
import sys

D = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else Path(__file__).resolve().parent.parent
sys.path.insert(0, str(D / 'deletion_normal_form'))
from model import direct_grade, initial_owners, leaf_minimum, producer, rank
from receipts import X, geometry, grades, preparation, set_bit
from receiver import first_read, take_loss


def frozen_response():
    src = Path(sys.argv[1]).resolve().parent / 'v15.56-response-selector-obstruction/pruning_consistency_audit.py'
    data = src.read_bytes()
    assert sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest() == '94d946dfc5fb5aa150834a807eb35c29b3133604'
    spec = importlib.util.spec_from_file_location('original_response', src)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def replay(i, tree, ch, par, parents, sources, common):
    q = rank(tree, common)
    bottom = leaf_minimum(tree, common)
    u = sources[i]
    marked_start, marked = preparation('faithful', i, common, sources, ch, par, tree, q)
    never_start = set_bit(common, X, u, False)
    others = [v for v in sources if v != u]
    for v in others:
        never_start = set_bit(never_start, X, ch[v][2], True)
    assert [n.bit_count() for n in marked_start] == [n.bit_count() for n in never_start]
    never = initial_owners(never_start)
    result = []
    for holdings, owners, prep_sites, final_sites in [(common, marked, [], sources), (never_start, never, [ch[v][2] for v in others], others)]:
        for site in prep_sites:
            holdings = take_loss(holdings, owners, site, par, tree, q)
        joint = direct_grade(tree, holdings[X], bottom[X], grades(owners, holdings, ch))
        for site in final_sites:
            holdings = take_loss(holdings, owners, site, par, tree, q)
        assert holdings == bottom and joint == grades(owners, holdings, ch)
        result.append(joint)
    return result, (marked_start, never_start)


def words_measure(grade, length):
    if length == 1:
        return {(v,): cnt for v, cnt in grade.items()}
    if length != 2:
        raise ValueError('expected one or two draws')
    return {(u, v): grade[u] * grade[v] for u, v in product(grade, repeat=2)}


def orbit_masses(measure, group, *, separately=False):
    # Enumeration indices choose a printed representative only; masses use entire orbits.
    masses = Counter()
    for word, amount in measure.items():
        if separately:
            key = tuple(min(g[v] for g in group) for v in word)
        else:
            key = min(tuple(g[v] for v in word) for g in group)
        masses[key] += amount
    return masses


def optimal(a, b):
    assert set(a) == set(b) and sum(a.values()) == sum(b.values())
    return Fraction(sum(abs(a[key]-b[key]) for key in a), 2 * sum(a.values()))


def compare(a, b, group, diagonal=True):
    return optimal(orbit_masses(a, group, separately=not diagonal), orbit_masses(b, group, separately=not diagonal))


def diagnostic(pc, grade, keys, address, parents):
    values = [grade[v] for v in keys]
    values[keys.index(0)] -= sum(values)
    column = [[n] for n in values]
    laplacian = pc.laplacian([address[v] for v in keys])
    potential = pc.mul(pc.green(laplacian), column)
    assert pc.mul(laplacian, potential) == column
    drops = [potential[keys.index(v)][0] - potential[keys.index(0)][0] for v in parents]
    energy = sum(n * phi[0] for n, phi in zip(values, potential))
    return {'parent_minus_root': [str(x) for x in drops], 'source_potential_pairing': str(energy)}


def archived_caller(pc, start, bottom, keys, address, parents):
    # These are the only two arguments accepted by the archived analysis.
    fine = [address[v] for v in address if start[X] >> v & 1]
    kept = [address[v] for v in keys]
    record = pc.analyze(fine, kept)
    sizes = record['fiber_sizes']
    phi = list(map(Fraction, record['raw_constant_source_coarse_response']))
    assert sum(phi) == 0 and sum(sizes) == len(fine)
    edges = [phi[keys.index(v)] - phi[keys.index(0)] for v in parents]
    return {'fiber_sizes': sizes, 'raw_response': [str(x) for x in phi],
            'parent_minus_root': [str(x) for x in edges]}


def stock_probe(tree, ch, parents, common, bottom):
    from model import verifier
    q = rank(tree, common)
    ranks = dict(zip(verifier.cached_topology(tree)[2], q))
    checks = 0
    choices = set()
    for outer in permutations(parents):
        for inner in permutations(ch[outer[0]]):
            order = {0: outer, outer[0]: inner}
            ids, profile = [], []
            def walk(v):
                ids.append(v)
                if not ch[v]:
                    return ()
                profile.append(ranks[v])
                return tuple(walk(c) for c in order.get(v, ch[v]))
            rep = (walk(0), profile, ids)
            for palette in permutations(range(len(common))):
                chosen, _, edits = first_read(common, rep, palette)
                assert chosen[0] == outer[0] and edits == []
                choices.add(chosen)
                checks += 1
    paths = [producer.normalize(list(bottom), tree, len(bottom), list(q)) for _ in range(2)]
    assert paths[0] == paths[1]
    verifier.path_check(tree, len(bottom), list(q), paths[0], list(bottom), paths[0][-1])
    return {'presentations_checked': checks, 'distinct_physical_first_anchors': len(choices),
            'prefix_edits_in_each': 0, 'matched_stock_continuation_edits': len(paths[0])-1}


def main():
    tree, ch, par, parents, sources, common = geometry()
    bottom = leaf_minimum(tree, common)
    address = {0: ()}
    for v in ch:
        for j, child in enumerate(ch[v]):
            address[child] = address[v]+(j,)
    keys = [v for v in ch if bottom[X] >> v & 1]
    spectators = [ch[p][1] for p in parents]
    assert set(keys) == {0, *parents, *spectators}
    group = [{0: 0, **{p: parents[k] for p,k in zip(parents, perm)},
                   **{s: spectators[k] for s,k in zip(spectators, perm)}} for perm in permutations(range(3))]
    pc = frozen_response()
    registered = pc.run()['cases']
    registered_sizes = [[r['fine_count'],r['coarse_count']] for r in registered]
    assert [11,7] not in registered_sizes
    results = []
    factuals = []
    for i, p in enumerate(parents):
        (factual, never), starts = replay(i, tree, ch, par, parents, sources, common)
        factuals.append(factual)
        assert sum(factual.values()) == sum(never.values()) == 11
        assert all(factual[v] == never[v] == 1 for v in [0]+spectators)
        parent_grades = [[g[v] for v in parents] for g in [factual, never]]
        assert [row[i] for row in parent_grades] == [3,1]
        outliers = [[v for v, n in zip(parents, row) if row.count(n) == 1]
                    for row in parent_grades]
        assert outliers == [[p],[p]]
        singles = [words_measure(g, 1) for g in (factual, never)]
        doubles = [words_measure(g, 2) for g in (factual, never)]
        one = compare(*singles, group)
        two = compare(*doubles, group)
        independent = compare(*doubles, group, diagonal=False)
        duplicate = compare(*[{(v,v): g[v] for v in keys} for g in (factual,never)], group)
        assert (one,two,independent,duplicate) == (0,Fraction(2,121),0,0)
        # A second comparison uses two genuinely distinct originals from the same finite preparation.
        distinct = [{(v,w): g[v] * (g[w] - (v==w)) for v in keys for w in keys} for g in (factual,never)]
        no_replacement = compare(*distinct, group)
        assert no_replacement == Fraction(1,55)
        collision = [sum(m[v,v] for v in parents) for m in doubles]
        assert collision == [17,19]
        kernel = [diagnostic(pc, g, keys, address, parents) for g in (factual, never)]
        assert [d['source_potential_pairing'] for d in kernel] == ['37','39']
        assert [d['parent_minus_root'][i] for d in kernel] == ['4','2']
        original = [archived_caller(pc, start, bottom, keys, address, parents) for start in starts]
        for record, grade in zip(original, [factual, never]):
            assert record['fiber_sizes'] == [grade[v] for v in keys]
        assert [row['parent_minus_root'][i] for row in original] == ['6/7', '-8/7']
        assert [sum(Fraction(x) > 0 for x in row['parent_minus_root']) for row in original] == [1, 2]
        aligned = set_bit(common, X, sources[i], False)
        forgotten = archived_caller(pc, aligned, bottom, keys, address, parents)
        assert forgotten['fiber_sizes'] != original[0]['fiber_sizes']
        assert forgotten['fiber_sizes'] != original[1]['fiber_sizes']
        results.append({'branch':i,'parent_grades':parent_grades,'unique_grade_parent':outliers,
            'collision_numerators_over_121':collision, 'one_draw_optimal_contrast':str(one),
            'two_aligned_draws_optimal_contrast':str(two),'separately_renamed_optimal_contrast':str(independent),
            'duplicating_one_draw_contrast':str(duplicate),'two_distinct_originals_optimal_contrast':str(no_replacement),
            'root_compensated_comparison':kernel, 'unmodified_archived_call':original,
            'common_later_carrier_to_endpoint':forgotten})
    for a,b in permutations(factuals, 2):
        assert compare(words_measure(a,2), words_measure(b,2), group) == 0
    print(json.dumps({'arms':results,'archived_default_fine_coarse_sizes':registered_sizes,'address_orbits':[ [0], parents, spectators],
           'original_worker':stock_probe(tree,ch,parents,common,bottom)}, sort_keys=True,indent=2))


if __name__ == '__main__':
    main()
