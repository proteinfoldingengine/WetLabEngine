"""Run only the two frozen models and their local suites in a fresh directory."""
import argparse
from hashlib import sha1, sha256
import json
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent

def check(ok, what):
    if not ok:
        raise ValueError(what)

def digest(p):
    return sha256(p.read_bytes()).hexdigest()

def run(demos, out):
    listed = HERE / 'history49-inputs.json'
    check(digest(listed)=='39f24e0e14b22e8b920a1a4e12bd9689cbc385f394ce3f42725fa2e072d82499', 'changed file list')
    manifest = json.loads(listed.read_text())
    out.mkdir(exist_ok=False, parents=True)
    src = out / 'sources'
    for f in manifest['files']:
        rel = f['path']
        data = (demos / rel).read_bytes()
        check(sha256(data).hexdigest()==f['sha256'], rel)
        check(sha1(b'blob %d\0'%len(data)+data).hexdigest()==f['git_blob'], rel)
        (src/rel).parent.mkdir(parents=True, exist_ok=True)
        (src/rel).write_bytes(data)
    env = dict(OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1',
               PATH=os.environ.get('PATH',''), TMPDIR=str(out))
    result = {}
    for v, folder, model, nt in [
            (22,'v15.22-event-sufficient-retention','event_sufficiency',32),
            (24,'v15.24-composition-gate','composition_gate',30)]:
        wd = src/folder
        def launch(*cmd):
            return subprocess.run([sys.executable, '-EBs', *cmd], cwd=wd, env=env,
                                    check=True, capture_output=True, text=True, timeout=300)
        tests = launch('-m','unittest','-v',*sorted(p.name for p in wd.glob('test_*.py')))
        check(f'Ran {nt} tests in' in tests.stderr and tests.stderr.strip().endswith('OK'), 'tests')
        render = out/f'render{v}'
        audit = out/f'run{v}'
        launch('replay.py','--out',str(render))
        launch(model+'.py','--out',str(audit))
        data = (audit/'verification.json').read_bytes()
        check(data==(render/'verification.json').read_bytes(),'model and replay disagree')
        r = json.loads(data)
        ui = json.loads((render/'replay_data.json').read_bytes())
        check(r==ui['audit'], 'payload')
        table = {k:value for k,value in r.items() if k not in ('partitions','cases','contexts','root_control','status') and (k.startswith(('max_', 'min_')) or isinstance(value,(int,dict)) and not isinstance(value,bool))}
        if v==22:
            table['contexts'] = r['contexts']
            table['root_control'] = {k:x for k,x in r['root_control'].items() if isinstance(x,float)}
            check(len(ui['comparison'])==41, 'curve')
            for i,z in enumerate(ui['comparison']):
                check(max(abs(z['pair_distance']-(1-i/40)), abs(z['other_event_state_distance']-i/80),
                          z['matching_event_error'],z['other_event_probability_error'],z['two_event_batch_error']) < 1e-10, 'mixture')
        else:
            table['directional_witnesses'] = sum(len(z['witnesses']) for z in r['contexts'])
            check(table['directional_witnesses']==84,'witnesses')
        result[r['version']] = dict(passed=nt, verification_identical_for_both_entry_points=True,
            sha256={p.name:digest(p) for p in sorted(render.iterdir())}, observations=table)
    return result

if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('demos',type=Path)
    parser.add_argument('new_directory',type=Path)
    args=parser.parse_args()
    print(json.dumps(run(args.demos.resolve(),args.new_directory.resolve()),indent=2,allow_nan=False))
