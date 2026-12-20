"""Study 104, fixed PR169 vector. Run from the staged 04_labeled_lift
directory at 66a31a3384fd28ba18847aa2260341d010dacd8d, as for verify_variants.py.
The unchanged model exposes a counterexample to the draft's diagonality argument.
"""
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import runpy
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
for path, expected in {
    'src/pr169_verify.py': '49091e4fcfe67406e21c90d5ca934e50b77ed208',
    'minimal_vectors.json': '5cdff09d36c4def377e66e976bd4c6b68ffb1b94',
    'labeled_lift.py': 'e027b59473ad10453a6051418417f90232c176fc',
    'labeled_pr169.jsonl': '6f71f15d369ed19cdd5853f56289a024f8bbc8dc',
}.items():
    b = Path(path).read_bytes()
    assert hashlib.sha1(b'blob %d\0' % len(b) + b).hexdigest() == expected, path
sys.argv = ['labeled_lift.py', '0', '1', '-1', os.devnull]
api = runpy.run_path('labeled_lift.py')
sources, erased = (0,1,2), (0,3)
st = api['states'](sources, [api['PR169']]*3)
assert api['G'][0] == (0,0) and api['G'][11] == (1,0)
def keep(d):
    return frozenset((c,v) for c,v in d.items() if c not in erased)
def local(d):
    return tuple(d.get(c, frozenset()) for c in erased)
# With uniform real amplitudes the count below is exactly the matrix
# element times 121. Trace out every chart except 0 and 3.
left,right = local(st[0]),local(st[11])
assert left != right and keep(st[0]) == keep(st[11])
compatible = [(i,j) for i,x in enumerate(st[:121]) for j,y in enumerate(st[:121])
              if i!=j and keep(x)==keep(y)]
assert compatible == [(0,11),(11,0)]
assert sum((local(st[i]),local(st[j])) == (left,right) for i,j in compatible)==1
# For a fixed vector, A and B mark any affected chart by distinct local
# sets. Their reduced states have disjoint supports on the nonempty edits.
# The unchanged local row cannot be coherent with any edited row: distinct
# translates have the same total number of edited charts, so agreeing on
# the complement forces equal numbers of edited charts inside. The unchanged
# mass is identical. The trace distance is thus the probability of seeing
# any edit. For one chart that probability is 3/121; for two it is 1/121
# times (6 minus their source-overlap count). No diagonality is needed.
assert set(api['PR169'][0]).isdisjoint(api['PR169'][1])
records = {}
for line in Path('labeled_pr169.jsonl').read_bytes().splitlines():
    row = json.loads(line)
    assert records.setdefault(row['index'],row)==row
assert set(records)==set(range(2380))
hist = Counter()
classes = Counter()
for i,source in enumerate(api['reps3']):
    assert records[i]['sources']==list(source)
    # Every unordered chart displacement has 121 placements, with signs
    # d and -d representing the same pairs. Two translates of one history
    # differ at <=2 charts iff the source overlap is 2. Opposite histories
    # differ on the union of translated triples, hence at >=3 charts.
    counts = Counter()
    for g in api['G'][1:]:
        shifted = {api['tchart'](s,g) for s in source}
        counts[len(shifted.intersection(source))]+=1
    assert set(counts)<={0,1,2} and all(n%2==0 for n in counts.values())
    dist = {str(6-k):121*(v//2) for k,v in counts.items()}
    dist['3'] = 121
    near = 2*121*counts[2]
    classes[near]+=1
    hist.update(dist)
    for res in records[i]['result'].values():
        assert res['offdiag_compatible_pairs']==near
        assert res['trace_distance_x121_histogram']==dist
        assert res['max_cross_norm']==0 and res['counts']=={'fail_diagonal':7381}
assert classes=={484:60, 0:2320}
print(json.dumps(dict(sources=sources, retained_charts=erased,
                      shifts=[api['G'][0],api['G'][11]],
                      row=[sorted(x) for x in left],column=[sorted(x) for x in right],
                      off_diagonal_A_k0='1/121',classes_by_compatible_pairs=dict(classes),
                      trace_distance_x121_k0=dict(hist)), indent=2,sort_keys=True))
