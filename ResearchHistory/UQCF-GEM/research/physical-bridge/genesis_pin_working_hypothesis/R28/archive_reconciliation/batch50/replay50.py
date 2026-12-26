"""Recover four historical displays and their selected scientific checks."""
import argparse
from hashlib import sha1, sha256
import json
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
DEMO = 'ResearchHistory/UQCF-GEM/demos'
MODELS = [
    (25,'v15.25-pretime-gravity-canary','pretime_gravity_canary',28),
    (26,'v15.26-response-selector-rank','selector_rank',26),
    (27,'v15.27-target-origin','target_origin',27),
    (28,'v15.28-coupling-space','coupling_gate',35)
]
FIELDS = {
    25: 'closure_residual global_response_fraction remote_noncommuting_holonomy remote_shell face_epsilon_scaling_ratio commutator_epsilon_scaling_ratio local_cancellation_closure_residual local_cancellation_support local_cancellation_remote_holonomy',
    26: 'rank_B1 cycle_dimension face_response_rank_on_cycle_space full_response_rank_on_cycle_space full_response_sigma_min max_common_source_residual hodge_period_target zero_full_target_current_distance_from_hodge',
    27: 'factorization_obstruction_dimension same_q_error same_q_response_difference microscopic_q_equivalence_error microscopic_target_drift topology_family_max_source_error topology_family_target_spread homology_basis_reconstruction_error',
    28: 'q_control eligible_candidate_count blocked_candidate_count gravity_observables_evaluated'
}

def check(ok, msg):
    if not ok:
        raise ValueError(msg)

def recover(repo, out):
    records = (HERE/'replay-inputs.json').read_bytes()
    check(sha256(records).hexdigest()=='a1b8e96a71bf8b1c008bfe4b34d421fde8734664736e3f9b7a642d8ad97a671b','manifest')
    out.mkdir(exist_ok=False, parents=True)
    tree = out/'tree'
    files = json.loads(records)['files']
    for item in files:
        name = item['path']
        data = (repo/name).read_bytes()
        check(len(data)==item['bytes'] and sha256(data).hexdigest()==item['sha256'],name)
        check(sha1(b'blob %d\0'%len(data)+data).hexdigest()==item['git_blob'],name)
        (tree/name).parent.mkdir(parents=True,exist_ok=True)
        (tree/name).write_bytes(data)
    env = dict(PATH=os.environ.get('PATH',''),HOME=str(out),TMPDIR=str(out),
               OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
    summary = {'input_locations':len(files),'tests':0}
    for v, folder, model, nt in MODELS:
        wd = tree/DEMO/folder
        def run(*args):
            return subprocess.run([sys.executable,'-EBs',*args],cwd=wd,env=env,
                                  check=True,text=True,capture_output=True,timeout=300)
        log = run('-m','unittest','-v',*sorted(p.name for p in wd.glob('test_*.py'))).stderr
        check(f'Ran {nt} tests in' in log and log.strip().endswith('OK'), folder)
        summary['tests'] += nt
        audit = out/f'model{v}'
        display = out/f'ui{v}'
        run(model+'.py','--out',str(audit))
        run('replay.py','--out',str(display))
        raw = (display/'verification.json').read_bytes()
        check(raw==(audit/'verification.json').read_bytes(),'model and replay disagree')
        r = json.loads(raw)
        ui = json.loads((display/'replay_data.json').read_bytes())
        check(ui['audit']==r, 'audit mismatch')
        html, = display.glob('*.html')
        before,after = (wd/'viewer.html').read_bytes().split(b'__DATA__')
        page = html.read_bytes()
        check(page.startswith(before) and page.endswith(after) and
              json.loads(page[len(before):-len(after)])==ui,'HTML payload')
        details = {k:r[k] for k in FIELDS[v].split()}
        if v==26:
            details['targets'] = {}
            for key, row in ui['targets'].items():
                check(len(row['current'])==98,key)
                count = sum(abs(x)>1e-10 for x in row['current'])
                check(count/98==row['support_fraction'],key)
                details['targets'][key] = dict(edges=count,loop=row['remote_holonomy'])
            check([details['targets'][k]['edges'] for k in ('HODGE_TARGET','MICROSCOPIC_TARGET')]==[85,1],'support')
        summary[r['version']] = dict(tests=nt,model_equals_replay=True,html_payload_matches=True,
            sha256={p.name:sha256(p.read_bytes()).hexdigest() for p in sorted(display.iterdir())},
            results=details)
    return summary

if __name__=='__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('repository',type=Path)
    p.add_argument('new_directory',type=Path)
    args = p.parse_args()
    print(json.dumps(recover(args.repository.resolve(),args.new_directory.resolve()),indent=2,allow_nan=False))
