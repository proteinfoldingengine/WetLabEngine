"""Replay the archived common-transport handoff; no proposed new dynamics."""
from __future__ import annotations
import argparse
import hashlib
import importlib
import json
from pathlib import Path
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError('Run without -O; scientific assertion gates must be enabled.')

def git_blob(data):
    return hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()

def verify_blob(data, expected, name):
    if git_blob(data) != expected:
        raise ValueError(f'Source mismatch: {name}')

def check_sources(source):
    records = json.loads((HERE / 'source_manifest.json').read_text())
    verified = {}
    for row in records:
        if '/genesis_covariant_actualization/' not in row['path']:
            continue
        name = Path(row['path']).name
        data = (source / name).read_bytes()
        verify_blob(data, row['sha'], name)
        verified[name] = {'git_blob': row['sha'], 'sha256': hashlib.sha256(data).hexdigest()}
    assert len(verified) == 8
    data = (source / 'defect_handoff.py').read_bytes()
    try:
        verify_blob(data + b'\n# substituted source\n', verified['defect_handoff.py']['git_blob'], 'defect_handoff.py')
    except ValueError as error:
        assert str(error) == 'Source mismatch: defect_handoff.py'
    else:
        raise AssertionError('Mutated source was accepted')
    return verified

def adj(x):
    return x.conj().T

def norm(x):
    return float(np.linalg.norm(x))

def eig_sqrt(x):
    values, vectors = np.linalg.eigh((x + adj(x)) / 2)
    assert min(values) > -1e-11
    return (vectors * np.sqrt(np.maximum(values, 0))) @ adj(vectors)

def reference_state(t):
    r = len(t)
    c = eig_sqrt(t @ (np.eye(r) - t))
    return np.block([[t, c], [c, np.eye(r) - t]]) / r

def full_state(dh, m, rho):
    w = dh.handoff_isometry(m)
    return w @ rho @ adj(w)

def unitary(rng, r):
    x = rng.normal(size=(r,r)) + 1j*rng.normal(size=(r,r))
    q, rr = np.linalg.qr(x)
    phase = np.diag(rr) / np.abs(np.diag(rr))
    return q * phase

def product(word):
    out = np.eye(len(word[0]), dtype=complex)
    for event in word:
        out = event @ out
    return out

def random_domain(dh):
    rng = np.random.default_rng(20261209)
    rows = []
    for r in [2,3,4,5]:
        for index in range(32):
            left, right, change = [unitary(rng,r) for _ in range(3)]
            singular = rng.uniform(0.15,0.85,size=r)
            m = left @ np.diag(singular) @ adj(right)
            m2 = m @ change
            rho = np.eye(r)/r
            w, w2 = dh.handoff_isometry(m), dh.handoff_isometry(m2)
            s1, s2 = w@rho@adj(w), w2@rho@adj(w2)
            vector = rng.normal(size=2*r)+1j*rng.normal(size=2*r)
            vector /= np.linalg.norm(vector)
            row = {
                'dimension':r,'case':index,
                'right_unitary_error':norm(w2-w@change),
                'full_state_gap':norm(s1-s2),
                'reference_formula_error':norm(s1-reference_state(m@adj(m))),
                'fixed_probe_gap':float(abs(adj(vector)@(s1-s2)@vector)),
                'isometry_error':norm(adj(w)@w-np.eye(r))
            }
            assert max(value for key,value in row.items() if key not in ['dimension','case']) < 1e-11
            rows.append(row)
    maxima = {key:max(row[key] for row in rows) for key in rows[0] if key not in ['dimension','case']}
    return {'seed':20261209,'count':len(rows),'maxima':maxima,'cases':rows}

def weak_fixture(dh, weak):
    p = weak.projector(np.array([1,0,0]))
    q = weak.projector(np.array([1,1,0]))
    rr = weak.projector(np.array([3,4,0]))
    u = np.eye(3,dtype=complex)
    u[:2,:2] = np.array([[121,-28],[28,121]])/np.sqrt(15425)
    word1 = [p,q,rr]
    word2 = [u@rr@adj(u),u@q@adj(u),u@p@adj(u)]
    density1,state1 = weak.sequential_update(np.eye(3)/3,word1,0.5)
    density2,state2 = weak.sequential_update(np.eye(3)/3,word2,0.5)
    c1 = product([weak.kraus(x,0.5) for x in word1])/np.sqrt(2)**3
    c2 = product([weak.kraus(x,0.5) for x in word2])/np.sqrt(2)**3
    h1,h2 = [full_state(dh,c,np.eye(3)/3) for c in [c1,c2]]
    next1,_ = weak.branch_update(state1,p,0.5)
    next2,_ = weak.branch_update(state2,p,0.5)
    overlap1 = float(np.trace(rr@state1).real)
    overlap2 = float(np.trace(word2[-1]@state2).real)
    out = {
        'cumulative_density':density1,'expected_density':1351/800,
        'density_gap':abs(density1-density2),'retained_state_gap':norm(state1-state2),
        'last_ray_overlap_1':overlap1,'last_ray_overlap_2':overlap2,
        'invariant_overlap_gap':abs(overlap1-overlap2),
        'common_next_probe_density_gap':abs(next1-next2),
        'diagnostic_contraction_T_gap':norm(c1@adj(c1)-c2@adj(c2)),
        'diagnostic_full_handoff_gap':norm(h1-h2),
        'diagnostic_scaling':'Both length-three Kraus amplitudes divided by (sqrt(2))^3; not a new event law.'
    }
    assert abs(density1-1351/800)<1e-11
    assert abs(overlap1-3604/4053)<1e-11
    assert abs(overlap2-3028/4053)<1e-11
    for key in ['density_gap','retained_state_gap','common_next_probe_density_gap','diagnostic_contraction_T_gap','diagnostic_full_handoff_gap']:
        assert out[key] < 1e-11, (key,out[key])
    assert out['invariant_overlap_gap']>0.1
    return out

def sharp_fixture(dh, pc, cd, ec):
    p0, p1, p2 = pc.active_event_projectors()
    m = pc.full_qutrit_closure_amplitude()[1:,1:]
    v, _ = dh.polar_factors(m)
    u = np.eye(3, dtype=complex)
    u[1:,1:] = v
    word1 = [p0,p1,p2,p0]
    word2 = [p0,u@p2@adj(u),u@p1@adj(u),p0]
    b1, b2 = product(word1), product(word2)
    m2 = b2[1:,1:]
    rho = np.eye(2)/2
    t = m @ adj(m)
    s1, s2 = full_state(dh,m,rho), full_state(dh,m2,rho)
    w1, a1 = dh.accessible_handoff_state(m,rho)
    w2, a2 = dh.accessible_handoff_state(m2,rho)
    q = dh.record_projector(2)
    raw1 = np.vstack([m,eig_sqrt(np.eye(2)-adj(m)@m)])
    raw2 = np.vstack([m2,eig_sqrt(np.eye(2)-adj(m2)@m2)])
    pure = np.diag([1.,0.])
    fixed_probe = np.outer(np.array([1,2,3,4])/np.sqrt(30),np.array([1,2,3,4])/np.sqrt(30))
    writer0, writer1 = ec.global_writer(2,0), ec.global_writer(2,1)
    incoming = np.zeros((6,6),dtype=complex); incoming[-2:,-2:] = rho
    h1 = cd.loop_holonomy([p0,p1,p2])
    h2 = cd.loop_holonomy([p0,u@p2@adj(u),u@p1@adj(u)])
    out = {
        'active_product_error':norm(m-dh.closure_contraction()),
        'alternate_product_error':norm(m2-v@adj(m)@adj(v)),
        'qutrit_retained_output_gap':norm(b1@adj(b1)/3-b2@adj(b2)/3),
        'retained_T_gap':norm(t-m2@adj(m2)),
        'full_handoff_gap':norm(s1-s2),
        'full_formula_error':norm(s1-reference_state(t)),
        'record_weight':w1,'successor_weight':float(np.trace(a1).real),
        'restricted_weight_gap':abs(w1-w2),'restricted_active_gap':norm(a1-a2),
        'common_fixed_probe_gap':float(abs(np.trace(fixed_probe@(s1-s2)))),
        'sector_commutator_norm_squared':norm(s1@q-q@s1)**2,
        'operator_gap_squared':norm(m-m2)**2,
        'input_effect_gap_squared':norm(adj(m)@m-adj(m2)@m2)**2,
        'reversed_holonomy_error':norm(h2-u@adj(h1)@adj(u)),
        'changed_unoriented_writer_gap':norm(raw1@rho@adj(raw1)-raw2@rho@adj(raw2)),
        'changed_pure_input_gap':norm(full_state(dh,m,pure)-full_state(dh,m2,pure)),
        'substituted_contraction_T_gap':norm(t-0.9*m@adj(0.9*m)),
        'changed_supplied_target_gap':norm(writer0@incoming@adj(writer0)-writer1@incoming@adj(writer1))
    }
    for key in ['active_product_error','alternate_product_error','qutrit_retained_output_gap','retained_T_gap','full_handoff_gap','full_formula_error','restricted_weight_gap','restricted_active_gap','common_fixed_probe_gap','reversed_holonomy_error']:
        assert out[key] < 1e-11, (key,out[key])
    for key in ['changed_unoriented_writer_gap','changed_pure_input_gap','substituted_contraction_T_gap','changed_supplied_target_gap']:
        assert out[key] > 1e-3, (key,out[key])
    assert abs(out['sector_commutator_norm_squared']-491/2592)<1e-11
    return out

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-dir',type=Path,default=HERE.parent/'genesis_covariant_actualization')
    parser.add_argument('--output',type=Path)
    args = parser.parse_args()
    sources = check_sources(args.source_dir)
    sys.path.insert(0,str(args.source_dir.resolve()))
    dh,pc,cd,ec,weak = [importlib.import_module(name) for name in ['defect_handoff','predictive_consumer','closure_descent','event_commutant_handoff','weak_ray']]
    result = {
        'status':'PASS','scientific_breakthrough':False,'native_bridge':'NOT_DERIVED',
        'parent_commit':'33710b92f7d89e6bdc73c31d49f0fe50c6010c38',
        'preregistration_commit':'3bdb298852406ec680eb0ad461823bf46d3ec2f7',
        'numpy_version':np.__version__,'python_version':sys.version.split()[0],'source_identities':sources,
        'source_mutation_control':'REJECTED by blob mismatch',
        'sharp_fixture':sharp_fixture(dh,pc,cd,ec),
        'random_domain':random_domain(dh),
        'weak_fixture':weak_fixture(dh,weak)
    }
    encoded = json.dumps(result,indent=2,sort_keys=True)+'\n'
    if args.output:
        args.output.write_text(encoded)
        summary = {k:v for k,v in result.items() if k not in ['source_identities','random_domain']}
        summary['random_domain'] = {k:v for k,v in result['random_domain'].items() if k!='cases'}
        print(json.dumps(summary,indent=2,sort_keys=True))
    else:
        print(encoded,end='')

if __name__ == '__main__':
    main()
