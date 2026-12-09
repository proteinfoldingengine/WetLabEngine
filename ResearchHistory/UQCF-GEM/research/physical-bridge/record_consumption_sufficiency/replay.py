"""Same inherited writer, same readout: consume a retained distinction once."""
from __future__ import annotations
import argparse
import hashlib
import importlib
import json
from pathlib import Path
import sys
import numpy as np

if not __debug__:
    raise RuntimeError('Run without -O; scientific assertion gates are required.')
HERE=Path(__file__).resolve().parent
SOURCE_PARENT='33710b92f7d89e6bdc73c31d49f0fe50c6010c38'
CONTRACT='c8a243f87d70207d93a7201d0cb32a2e5bdcb32e'
EXPECTED={'defect_handoff.py':'c29f3de8ad63371c5e7f3616d2cfabc00993a9ad',
          'event_commutant_handoff.py':'69d7dda4c9807cb82458e47257eb152f951479e3'}

def adj(x): return x.conj().T
def norm(x): return float(np.linalg.norm(x))
def git_blob(data):
    return hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()

def verify_bytes(data,expected,name):
    if git_blob(data)!=expected:
        raise ValueError('Source mismatch: '+name)

def sources(directory):
    verified={}
    for name,expected in EXPECTED.items():
        data=(directory/name).read_bytes()
        verify_bytes(data,expected,name)
        verified[name]={'git_blob':expected,'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data)}
    data=(directory/'defect_handoff.py').read_bytes()
    try:
        verify_bytes(data+b'\n# mutated source\n',EXPECTED['defect_handoff.py'],'defect_handoff.py')
    except ValueError:
        pass
    else:
        raise AssertionError('Source mutation accepted')
    return verified

def restriction(state):
    return float(np.trace(state[:2,:2]).real),state[2:,2:]

def restricted_gap(a,b):
    pa,da=restriction(a);pb,db=restriction(b)
    return {'record_mass_gap':pa-pb,'successor_frobenius_gap':norm(da-db)}

def dephase(state):
    out=state.copy();out[:2,2:]=0;out[2:,:2]=0
    return out

def erase_to_restriction(state):
    out=dephase(state)
    out[:2,:2]=np.trace(out[:2,:2])*np.eye(2)/2
    return out

def unitary(rng,n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    q,r=np.linalg.qr(z)
    return q*(np.diag(r)/np.abs(np.diag(r)))

def state_valid(state):
    assert norm(state-adj(state))<1e-11
    assert abs(np.trace(state)-1)<1e-11
    assert np.linalg.eigvalsh(state).min()>-1e-11

def primary(dh,ec):
    rho=np.diag([4/5,1/5])
    v90=np.array([[0,-1],[1,0]],dtype=complex)
    m1=np.diag(np.sqrt([7/8,2/3]))
    m2=np.diag(np.sqrt([1/2,11/12]))@v90
    h=[]
    for m in [m1,m2]:
        w=dh.handoff_isometry(m)
        h.append(w@rho@adj(w))
        state_valid(h[-1])
    h1,h2=h
    l=ec.local_writer_fixed_order()
    q=dh.record_projector(2)
    b=adj(l)@q@l
    evolved=[dh.apply_channel((l,),state) for state in h]
    for state in evolved: state_valid(state)
    masses=[restriction(state)[0] for state in evolved]
    current=restricted_gap(h1,h2)
    future=restricted_gap(*evolved)
    assert abs(current['record_mass_gap'])<1e-12 and current['successor_frobenius_gap']<1e-12
    assert future['record_mass_gap']>1e-3 and future['successor_frobenius_gap']>1e-3
    effect_gap=float(np.trace(b@(h1-h2)).real)
    assert abs(effect_gap-future['record_mass_gap'])<1e-12
    no_cross=[dephase(state) for state in h]
    dc_evolved=[dh.apply_channel((l,),state) for state in no_cross]
    erased=[erase_to_restriction(state) for state in h]
    erased_evolved=[dh.apply_channel((l,),state) for state in erased]
    dephased_masses=[restriction(state)[0] for state in dc_evolved]
    assert abs(dephased_masses[0]-7/12)<1e-12
    assert abs(dephased_masses[1]-8/15)<1e-12
    assert norm(erased[0]-erased[1])<1e-12
    assert norm(erased_evolved[0]-erased_evolved[1])<1e-12
    identity_gap=restricted_gap(*[dh.apply_channel((np.eye(4),),state) for state in h])
    assert abs(identity_gap['record_mass_gap'])<1e-12 and identity_gap['successor_frobenius_gap']<1e-12
    swap=np.block([[np.zeros((2,2)),np.eye(2)],[np.eye(2),np.zeros((2,2))]])
    unordered=dh.handoff_unitary(dh.closure_contraction())
    order_error=norm(l-unordered@swap)
    assert order_error<1e-11 and norm(l-unordered)>1e-3
    # Orthogonal projection of the Heisenberg effect into the readout algebra.
    b_accessible=erase_to_restriction(b)
    assert norm(b-b_accessible)>1e-3
    return {'current_restriction':{'record_mass':restriction(h1)[0],
                'successor_diagonal':np.diag(h1[2:,2:]).real.tolist()},
            'current_gap':current,'next_record_masses':masses,'next_gap':future,
            'effect_prediction_gap':effect_gap,
            'effect_prediction_error':abs(effect_gap-future['record_mass_gap']),
            'unitarity_error':norm(adj(l)@l-np.eye(4)),
            'same_writer_for_both':True,'same_readout_for_both':True,
            'dephased_record_masses':dephased_masses,
            'dephased_next_gap':restricted_gap(*dc_evolved),
            'dephased_successor_difference':(dc_evolved[0][2:,2:]-dc_evolved[1][2:,2:]).real.tolist(),
            'erased_input_gap':norm(erased[0]-erased[1]),
            'erased_next_state_gap':norm(erased_evolved[0]-erased_evolved[1]),
            'identity_writer_gap':identity_gap,
            'fixed_order_convention_error':order_error,
            'wrong_order_operator_gap':norm(l-unordered),
            'effect_outside_current_algebra_norm':norm(b-b_accessible)}

def bounded_pairs(dh,ec):
    rng=np.random.default_rng(20261209)
    l=ec.local_writer_fixed_order()
    q=dh.record_projector(2)
    b=adj(l)@q@l
    records=[]
    for index in range(96):
        c=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
        c=(c+adj(c))/2;c-=np.trace(c)*np.eye(2)/2
        f=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
        x=np.block([[c,f],[adj(f),np.zeros((2,2))]])
        x/=max(abs(np.linalg.eigvalsh(x)))
        h1=np.eye(4)/4+x/8;h2=np.eye(4)/4-x/8
        for h in [h1,h2]:state_valid(h)
        current=restricted_gap(h1,h2)
        assert abs(current['record_mass_gap'])<1e-12 and current['successor_frobenius_gap']<1e-12
        next1,next2=[dh.apply_channel((l,),h) for h in [h1,h2]]
        for h in [next1,next2]:state_valid(h)
        observed=restriction(next1)[0]-restriction(next2)[0]
        predicted=float(np.trace(b@(h1-h2)).real)
        g=unitary(rng,4)
        gl=g@l@adj(g);gq=g@q@adj(g)
        transformed=[dh.apply_channel((gl,),g@h@adj(g)) for h in [h1,h2]]
        rotated=float(np.trace(gq@(transformed[0]-transformed[1])).real)
        erased=[dh.apply_channel((l,),erase_to_restriction(h)) for h in [h1,h2]]
        row={'case':index,'current_scalar_gap':current['record_mass_gap'],
             'current_successor_gap':current['successor_frobenius_gap'],
             'next_scalar_gap':observed,'next_successor_gap':norm(next1[2:,2:]-next2[2:,2:]),
             'effect_formula_error':abs(observed-predicted),
             'covariance_error':abs(rotated-observed),
             'erased_output_gap':norm(erased[0]-erased[1]),
             'minimum_input_eigenvalue':float(min(np.linalg.eigvalsh(h1).min(),np.linalg.eigvalsh(h2).min()))}
        assert row['effect_formula_error']<1e-11
        assert row['covariance_error']<1e-11
        assert row['erased_output_gap']<1e-11
        records.append(row)
    return {'seed':20261209,'count':len(records),
            'nonzero_scalar_responses_at_1e_10':sum(abs(row['next_scalar_gap'])>1e-10 for row in records),
            'max_effect_error':max(row['effect_formula_error'] for row in records),
            'max_covariance_error':max(row['covariance_error'] for row in records),
            'max_erased_output_gap':max(row['erased_output_gap'] for row in records),
            'cases':records}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-dir',type=Path,default=HERE.parent/'genesis_covariant_actualization')
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    verified=sources(args.source_dir)
    sys.path.insert(0,str(args.source_dir.resolve()))
    dh=importlib.import_module('defect_handoff')
    ec=importlib.import_module('event_commutant_handoff')
    result={'status':'PASS','native_bridge':'NOT_DERIVED','scientific_breakthrough':False,
            'scope':'Conditional consumption using one supplied fixed writer on the retained full carrier; no native invocation or destination derivation.',
            'source_parent':SOURCE_PARENT,'contract_commit':CONTRACT,
            'python_version':sys.version.split()[0],'numpy_version':np.__version__,
            'source_identities':verified,'source_mutation_control':'REJECTED through same verifier',
            'primary':primary(dh,ec),'bounded_pairs':bounded_pairs(dh,ec)}
    payload=json.dumps(result,indent=2,sort_keys=True)+'\n'
    if args.output:
        args.output.write_text(payload)
        summary={k:v for k,v in result.items() if k!='bounded_pairs'}
        summary['bounded_pairs']={k:v for k,v in result['bounded_pairs'].items() if k!='cases'}
        print(json.dumps(summary,indent=2,sort_keys=True))
    else:
        print(payload,end='')

if __name__=='__main__':
    main()
