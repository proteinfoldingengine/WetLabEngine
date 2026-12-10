"""Compare saved Part B outputs without importing or running scientific constructors."""
import argparse
from fractions import Fraction
import hashlib
import itertools
import json
import math
from pathlib import Path
import re
import sys

if sys.flags.optimize:
    raise SystemExit("Run the saved-data review without -O")

ROOT = Path(__file__).resolve().parent
TOL = 2e-12
INPUTS = ('mixed', 'absorbed', 'absorbed_diag', 'loss', 'pass', 'pooled')
FILTERS = ('joint', 'R_dephased', 'C_dephased', 'product')
IDS = [f'{a}/{b}' for a, b in itertools.product(INPUTS, FILTERS)]
IDS += ['loss/binary_shadow', 'loss/phase_fixed', 'loss/phase_carried']
UNITS = ['unit/' + a + b for a, b in itertools.product('012', repeat=2)]
PERMS = [''.join(x) for x in itertools.permutations('012')]
CONTRACT = '2e2bfd2d1498325b8b0ec17c43a41fe25d26f2ef'
SOURCE = '33710b92f7d89e6bdc73c31d49f0fe50c6010c38'
MODULES = set('record_dilation relative_commutant atomic_actualization subspace_holonomy primitive_systemhood predictive_consumer writer_gauge record_tradeoff'.split())

def check(ok, message):
    if not ok:
        raise ValueError(message)

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def parse(value):
    if isinstance(value, str):
        m = re.fullmatch(r'(-?\d+(?:/\d+)?) ([+-]) sqrt\(3\)\*I/(\d+)', value)
        if m:
            sign = 1 if m[2] == '+' else -1
            return complex(float(Fraction(m[1])), sign * math.sqrt(3) / int(m[3]))
        return float(Fraction(value))
    return complex(value)

def compare(output, name, actual, exact):
    if isinstance(actual, dict):
        check(set(actual) == {'re', 'im'}, name + ' matrix encoding')
        actual = [[complex(a, b) for a, b in zip(y, z, strict=True)]
                  for y, z in zip(actual['re'], actual['im'], strict=True)]
    if isinstance(actual, list):
        check(isinstance(exact, list) and len(actual) == len(exact), name + ' shape')
        for i, (a, b) in enumerate(zip(actual, exact)):
            compare(output, f'{name}/{i}', a, b)
    else:
        err = abs(parse(actual) - parse(exact))
        check(math.isfinite(err) and err <= TOL, name + ' discrepancy')
        check(name not in output, name + ' duplicate metric')
        output[name] = err

def byid(rows):
    check(sorted(row['id'] for row in rows) == sorted(IDS), 'wrong case identities')
    return {row['id']:row for row in rows}

def run(index, source, output):
    prod = json.loads((ROOT/'joint.json').read_text())
    exact = json.loads((ROOT/'joint_exact.json').read_text())
    check(prod['contract'] == exact['contract_sha'] == CONTRACT, 'contract')
    check(prod['source'] == exact['scientific_source'] == SOURCE, 'source')
    check(prod['initiation'] == exact['initiation'] == 'NOT_DERIVED', 'scope')
    check(prod['status'] == 'PASS_SCOPED_JOINT' and exact['status'] == 'EXACT_PASS_PART_B', 'status')
    check(sha(index) == '5ce98496f81d7f6406a15dcf0d53b5cfd7da4f91cea72eb5f69ba95e6eb43c9d', 'source index')
    cache = json.loads(index.read_text())
    check(cache['source_sha'] == SOURCE and set(prod['blobs']) == MODULES, 'source inventory')
    expected = {f['name']: f['git_blob'] for f in cache['files']}
    for name in MODULES:
        data = (source/(name + '.py')).read_bytes()
        git = hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
        check(git == prod['blobs'][name] == expected[name + '.py'], name + ' blob')
    check(set(prod['inputs']) == set(exact['inputs']) == set(INPUTS), 'inputs')
    check(prod['linear_basis'] == exact['matrix_unit_ids'] == UNITS, 'units')
    check(prod['permutations'] == ['perm/'+s for s in PERMS], 'numeric permutations')
    check(exact['permutations'] == ['permutation/'+s for s in PERMS], 'exact permutations')
    check(sorted(exact['canonical_ids']) == sorted(IDS), 'exact universe')
    checks = prod['checks']
    for unit in UNITS:
        for tag in ('A', 'other', 'ignored', 'channel'):
            check(unit + '/' + tag in checks, 'missing linear gate')
    for p in PERMS:
        for tag in ('V', 'A'):
            check('perm/' + p + '/' + tag in checks, 'missing covariance gate')
    check(all(math.isfinite(x) and 0 <= x <= TOL for x in checks.values()), 'numeric residual')
    check(max(checks.values()) == prod['maximum'], 'numeric maximum')
    check(len(prod['rejects']) == 9 and all(prod['rejects'].values()), 'numeric rejecting controls')
    check(len(exact['rejections']) == 7 and all(exact['rejections'].values()), 'exact rejecting controls')
    p = byid(prod['rows'])
    q = byid(exact['rows'])
    metrics = {}
    compare(metrics, 'preparation/weights', prod['preparation_weights'], exact['input_branch_weights'])
    for label in INPUTS:
        compare(metrics, 'preparation/'+label, prod['inputs'][label], exact['inputs'][label])
    per_case = {}
    for ident in IDS:
        a, b = p[ident], q[ident]
        local = {}
        for tag in ('e', 'table', 'next', 'unconditional', 'R', 'C'):
            compare(local, tag, a[tag], b[tag])
        compare(local, 'ignored', a['ignored'], b['weighted'])
        compare(local, 'state', a['state'], b['joint'])
        for i in range(2):
            compare(local, f'branch/{i}', a['branch_matrices'][i], b['branches'][i])
        pr = Fraction(b['pR'])
        compare(local, 'branch_probabilities', a['branch_probabilities'], [str(pr), str(1-pr)])
        compare(local, 'pC', a['table'][0]+a['table'][2], b['pC'])
        masses = [w*x for w,x in zip(a['next'], a['branch_probabilities'], strict=True)]
        compare(local, 'success_masses', masses, b['success_masses'])
        coord = [a['state']['re'][i][i] for i in range(9)]
        compare(local, 'coordinate', coord, b['coordinates'])
        compare(local, 'classical/coordinates', coord, b['classical']['coordinates'])
        compare(local, 'classical/binary', a['table'], b['classical']['binary'])
        rs = [value for m, w in zip(masses, a['branch_probabilities']) for value in (m, w-m)]
        compare(local, 'classical/next', rs, b['classical']['R_and_success'])
        if ident.endswith('/joint'):
            check(set(a['minors']) == set(b['minors']) == {'01','02','12'}, 'minors')
            for pair in a['minors']:
                compare(local, 'minors/'+pair, a['minors'][pair], b['minors'][pair])
            compare(local, 'witness', 2*a['branch_probabilities'][0]-3*a['table'][0], b['witness'])
        lifted = ident in {t+'/joint' for t in ('mixed', 'absorbed', 'absorbed_diag', 'pooled')}
        check(('from_archive_readings' in a) == ('lifted' in b) == lifted, ident+' lift scope')
        if lifted:
            compare(local, 'archive', a['from_archive_readings'], [z['weight'] for z in b['lifted']])
        per_case[ident] = {'components': len(local), 'maximum': max(local.values())}
        metrics.update({f'{ident}/{k}': v for k,v in local.items()})
    files = ('CONTRACT.md','joint.py','joint.json','joint.log','joint_exact.py','joint_exact.json',
             'joint_exact.log','joint_exact_O.log')
    report = {'status':'PASS_SAVED_PART_B_COMPARISON','contract':CONTRACT,'source':SOURCE,
              'inputs_sha256':{n:sha(ROOT/n) for n in files},
              'archived_modules_checked': sorted(MODULES),'canonical_ids':IDS,'units':UNITS,
              'common_permutations':PERMS,'tolerance':TOL,'components':len(metrics),
              'component_maximum':max(metrics.values()),'largest_component':max(metrics,key=metrics.get),
              'numeric_internal_residual_maximum':prod['maximum'],'per_case':per_case,
              'scope':'Saved output comparison only. No scientific executables or archived modules imported.'}
    output.write_text(json.dumps(report, indent=2, sort_keys=True)+'\n')
    print(report['status'])
    print(len(per_case), 'cases,',len(UNITS),'units,',len(PERMS),'permutations,',len(MODULES),'source modules')
    print(len(metrics),'components, largest absolute discrepancy',report['component_maximum'],report['largest_component'])
    print('Source replay internal maximum', prod['maximum'])

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--index',type=Path,default=ROOT.parent/'native_capacity_access_audit'/'source_cache_index.json')
    parser.add_argument('--source-dir',type=Path,default=ROOT.parent/'genesis_covariant_actualization')
    parser.add_argument('--output',type=Path,default=ROOT/'crosscheck_B.json')
    args = parser.parse_args()
    run(args.index,args.source_dir,args.output)
