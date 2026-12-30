"""Study 104. Run with python verify_variants.py from 04_labeled_lift/.
Pinned original at 66a31a3384fd28ba18847aa2260341d010dacd8d with
src/pr169_verify.py staged by fetch_pr169_inputs.sh. No changes to original files.
Optionally supply --runs DIR to reconcile the five full new runs, one MODE.jsonl
each, where MODE is the compact JSON string. Supply --replay DIR to run those
commands first, in a new output directory, and verify them.
"""
import argparse
import collections
import hashlib
import itertools
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Assertions must be enabled")
parser = argparse.ArgumentParser(description=__doc__)
group = parser.add_mutually_exclusive_group()
group.add_argument("--runs", type=Path)
group.add_argument("--replay", type=Path)
args = parser.parse_args()
pins = {
    'src/pr169_verify.py': '49091e4fcfe67406e21c90d5ca934e50b77ed208',
    'minimal_vectors.json': '5cdff09d36c4def377e66e976bd4c6b68ffb1b94',
    'labeled_lift.py': 'e027b59473ad10453a6051418417f90232c176fc',
    'labeled_pr169.jsonl': '6f71f15d369ed19cdd5853f56289a024f8bbc8dc',
    'labeled_variants.jsonl': 'fd852ba6f2f70b5cdce8408f2304688cdcac7a32',
}
for path, expected in pins.items():
    b = Path(path).read_bytes()
    assert hashlib.sha1(b'blob %d\0' % len(b) + b).hexdigest() == expected, path
prefix = {'[0,0,0]':432, '[1,2,3]':417, '[7,6,5]':447,
          '[0,3,7]':471, '[4,4,4]':430}
main, variants = {}, {}
for path, dest in [('labeled_pr169.jsonl', main), ('labeled_variants.jsonl', variants)]:
    for raw in Path(path).read_bytes().splitlines():
        row = json.loads(raw)
        key = row['mode'], row['index']
        assert dest.setdefault(key, raw) == raw, key
        expected = {'(0, 0)'}
        if key[0] == 'pr169' and key[1] < 20:
            expected.update(('(1, 0)', '(2, 7)'))
        assert set(row['result']) == expected
        assert all(r['counts'] == {'fail_diagonal':7381} for r in row['result'].values())
assert set(main) == {('pr169', i) for i in range(2380)}
assert len(Path('labeled_pr169.jsonl').read_bytes().splitlines()) == 2830
assert set(variants) == {(mode, i) for mode,n in prefix.items() for i in range(n)}
assert len(Path('labeled_variants.jsonl').read_bytes().splitlines()) == 2197
assert sum(len(json.loads(r)['result']) for r in main.values()) == 2420

# Use the source's own first-copy convention and state builder. Empty index
# range via CAP=-1 loads definitions without calculating any configurations.
argv = sys.argv
try:
    sys.argv = ['labeled_lift.py', '0', '1', '-1', os.devnull]
    api = runpy.run_path('labeled_lift.py')
finally:
    sys.argv = argv
reps, vecs = api['reps3'], api['VEC']
assert len(reps) == 2380 and len(vecs) == 8
assert all(json.loads(r)['sources'] == list(reps[i])
           for (_,i),r in itertools.chain(main.items(), variants.items()))
assert len(api['SREPS']) == 61 and sum(api['SREPS'].values()) == 7381
# A translated three-source set has no stabilizer: nonidentity shifts have
# order 11. All 121 translates are distinct. Check this across all classes.
assert len({tuple(sorted(api['tchart'](s,g) for s in src))
            for src in reps for g in api['G']}) == 287980
# At chart c, a translated source s+g=c contributes exactly T_c(W).
# Its labeled withdrawals determine the local incidence row. Every other
# translate has the original row. Compute integer frequencies, denominator
# 121. Three sources give three nonempty entries, counting multiplicity.
rows = [tuple(frozenset(side) for side in v) for v in vecs]
assert all(len(side)==4 for v in rows for side in v)
assert len({a for a,b in rows}) == 8
assert all(a != b and (b,a) in rows for a,b in rows)
# For every vector and every source/chart, check legality and composition.
for c in range(121):
    for v in {x for side,_ in rows for x in side}:
        image = api['tleaf'](v, api['gof'](c))
        assert c in api['col'][image] and len(api['col'][image]) == 25
        for s in range(121):
            delta = ((c%11-s%11) % 11, (c//11-s//11) % 11)
            assert api['tchart'](s,delta) == c
            assert api['tleaf'](api['tleaf'](v,api['gof'](s)),delta) == image
def diagonal_tv(combo):
    a,b = (collections.Counter(rows[j][x] for j in combo) for x in (0,1))
    return sum((a-b).values())
# Reversal pairs would need equal multiplicities to give identical diagonal
# histograms. Three is odd. Every pair of charts contains a single-chart test.
hist = collections.Counter(diagonal_tv(comb) for comb in itertools.product(range(8), repeat=3))
assert set(hist) == {1,3}
for mode in prefix:
    combo = json.loads(mode)
    tv = diagonal_tv(combo)
    # Direct incidence-count control on the stock state builder.
    st = api['states'](reps[0], [vecs[j] for j in combo])
    for c in range(121):
        a,b = (collections.Counter(d.get(c) for d in st[121*x:121*(x+1)]) for x in (0,1))
        assert a[None]==b[None]==118 and sum((a-b).values())==tv
report = dict(main=dict(raw=2830, unique=len(main), duplicate=450,
                        momentum_keys=2420, tests_k0=2380*7381, tests_all_keys=2420*7381),
              variants=dict(archived=len(variants), new=5*2380-len(variants),
                            tests_archived=len(variants)*7381,
                            tests_new=(5*2380-len(variants))*7381,
                            tests_all=5*2380*7381),
              tv_numerator_counts_all_ordered_triples=dict(hist), modes={})
work = args.runs or args.replay
if args.replay:
    work.mkdir()
    env = dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1',
               MKL_NUM_THREADS='1', PYTHONHASHSEED='0')
    for mode in prefix:
        subprocess.run([sys.executable,'-B','labeled_lift.py','0','2380','inf',
                        str(work/(mode+'.jsonl')),mode], check=True, env=env)
for mode,n in prefix.items():
    out = report['modes'][mode] = dict(archived=n, new=2380-n, tv_x121=diagonal_tv(json.loads(mode)))
    if work:
        data = (work/(mode+'.jsonl')).read_bytes()
        lines = data.splitlines(keepends=True)
        assert len(lines)==2380
        for i,line in enumerate(lines):
            row = json.loads(line)
            assert row['mode']==mode and row['index']==i and row['sources']==list(reps[i])
            assert set(row['result'])=={'(0, 0)'}
            result = row['result']['(0, 0)']
            assert result['counts']=={'fail_diagonal':7381}
            assert sum(result['trace_distance_x121_histogram'].values())==7381
            if i<n:
                assert row==json.loads(variants[mode,i]), (mode,i)
        out.update(full_sha256=hashlib.sha256(data).hexdigest(),
                   suffix_sha256=hashlib.sha256(b''.join(lines[n:])).hexdigest(),
                   matched_prefix=n, fail_diagonal=2380*7381)
print(json.dumps(report, indent=2, sort_keys=True))
