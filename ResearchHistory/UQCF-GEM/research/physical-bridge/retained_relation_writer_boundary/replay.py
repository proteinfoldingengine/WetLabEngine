"""Pinned-source audit of retained relations and writer-selection boundaries."""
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

HERE = Path(__file__).resolve().parent
SOURCE = '33710b92f7d89e6bdc73c31d49f0fe50c6010c38'
CONTRACT = '113c46cbbcebfb1c08e29708586948f1cf8dbf22'
BLOBS = {
    'defect_handoff.py': 'c29f3de8ad63371c5e7f3616d2cfabc00993a9ad',
    'event_commutant_handoff.py': '69d7dda4c9807cb82458e47257eb152f951479e3',
}
EXPECTED = {
    'coherent_1': (2, 16, 1, 71/450),
    'coherent_2': (2, 16, 1, 53/450),
    'dephased_1': (0, 6, 3, 0),
    'dephased_2': (0, 6, 3, 0),
    'rank_one_isolated': (1, 10, 2, 1/128),
    'rank_one_spread': (2, 16, 1, 1/128),
}

def adj(x): return x.conj().T
def norm(x): return float(np.linalg.norm(x))
def comm(a, b): return a@b-b@a

def matrix_data(x):
    return [[[float(v.real), float(v.imag)] for v in row] for row in x]

def git_blob(data):
    return hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()

def verify_bytes(data, expected, name):
    if git_blob(data) != expected:
        raise ValueError('Source identity mismatch: '+name)

def import_sources(directory):
    identities = {}
    for name, blob in BLOBS.items():
        data = (directory/name).read_bytes()
        verify_bytes(data, blob, name)
        identities[name] = {'git_blob': blob, 'sha256': hashlib.sha256(data).hexdigest(), 'bytes': len(data)}
    try:
        verify_bytes((directory/'defect_handoff.py').read_bytes()+b'\n# mutation\n', BLOBS['defect_handoff.py'], 'defect_handoff.py')
    except ValueError:
        pass
    else:
        raise AssertionError('Mutated source was accepted')
    sys.path.insert(0, str(directory.resolve()))
    return importlib.import_module('defect_handoff'), importlib.import_module('event_commutant_handoff'), identities

def dephase(h, q):
    a = np.eye(4)-q
    return q@h@q+a@h@a

def validate_state(h):
    assert norm(h-adj(h)) < 1e-11
    assert abs(np.trace(h)-1) < 1e-11
    assert np.linalg.eigvalsh(h).min() > -1e-11

def prepare_states(dh, q):
    rho = np.diag([4/5, 1/5])
    rotation = np.array([[0, -1], [1, 0]], dtype=complex)
    m1 = np.diag(np.sqrt([7/8, 2/3]))
    m2 = np.diag(np.sqrt([1/2, 11/12]))@rotation
    w1, w2 = [dh.handoff_isometry(m) for m in (m1, m2)]
    h1, h2 = [w@rho@adj(w) for w in (w1, w2)]
    isolated = np.eye(4, dtype=complex)/4
    isolated[0, 2] = isolated[2, 0] = 1/16
    spread = isolated.copy()
    spread[2, 3] = spread[3, 2] = 1/16
    states = {'coherent_1': h1, 'coherent_2': h2,
              'dephased_1': dephase(h1, q), 'dephased_2': dephase(h2, q),
              'rank_one_isolated': isolated, 'rank_one_spread': spread}
    assert tuple(states) == tuple(EXPECTED)
    for h in states.values(): validate_state(h)
    return states

def cyclic_rank(h, q):
    a = np.eye(4)-q
    f = q@h@a
    d = a@h@a
    # The active dimension is two; Cayley-Hamilton makes higher powers redundant.
    columns = np.column_stack([adj(f), d@adj(f)])
    return int(np.linalg.matrix_rank(columns, 1e-10))

def derivative(h, q):
    k = comm(q, h)
    direct = float(np.trace(q@comm(k, h)).real)
    norm_formula = norm(k)**2
    assert abs(direct-norm_formula) < 1e-11
    return direct

def channel_infidelity(u, v):
    # Normalized pure-Choi overlap; global phase does not affect a channel.
    d = u.shape[0]
    return float(1-abs(np.trace(adj(u)@v))**2/(d*d))

def algebra_evidence(ec, generators):
    basis = ec.generated_algebra_basis(tuple(generators))
    columns = np.column_stack([b.reshape(-1) for b in basis])
    left, singular, _ = np.linalg.svd(columns, full_matrices=False)
    span = left[:, :len(basis)]
    assert singular[-1] > 1e-10
    residual = 0.0
    for x in basis:
        for y in basis:
            v = (x@y).reshape(-1)
            residual = max(residual, norm(v-span@(adj(span)@v)))
    assert residual < 1e-9
    return {'algebra_dimension': len(basis),
            'commutant_dimension': ec.commutant_dimension(tuple(generators)),
            'basis_minimum_singular_value': float(singular[-1]),
            'basis_closure_residual': residual,
            'source_generated_basis': [matrix_data(b) for b in basis]}

def haar_unitary(rng, n):
    z = rng.normal(size=(n, n))+1j*rng.normal(size=(n, n))
    u, r = np.linalg.qr(z)
    return u*(np.diag(r)/np.abs(np.diag(r)))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-dir', type=Path, default=HERE.parent/'genesis_covariant_actualization')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    dh, ec, identities = import_sources(args.source_dir)
    events = ec.primitive_event_tuple(1)
    q = ec.loss_span_projector(events, (0, 1))
    assert norm(q-np.diag([1, 1, 0, 0])) < 1e-11
    l = ec.local_writer_fixed_order()
    assert norm(adj(l)@l-np.eye(4)) < 1e-11
    assert ec.algebra_dimension(events) == 5
    states = prepare_states(dh, q)
    symmetry = np.diag([1, -1, 1, -1])
    phase_pi = np.diag([-1, -1, 1, 1])
    phase_quarter = np.diag([1j, 1j, 1, 1])
    swap = np.block([[np.zeros((2, 2)), np.eye(2)], [np.eye(2), np.zeros((2, 2))]])
    comparisons = {}
    for name in ('coherent_1', 'coherent_2'):
        h = states[name]
        assert norm(symmetry@h@symmetry-h) < 1e-11
        assert norm(symmetry@q@symmetry-q) < 1e-11
        assert ec.algebra_dimension((h, q)) == 8
        f = h[:2, 2:]
        pairing, _ = ec.polar_factors(f)
        assert norm(pairing-np.eye(2)) < 1e-11
        transformed_writer = symmetry@l@symmetry
        gap = channel_infidelity(l, transformed_writer)
        assert gap > 1e-3
        output = dh.apply_channel((l,), h)
        alternative = dh.apply_channel((transformed_writer,), h)
        scalar_gap = float(np.trace(q@(output-alternative)).real)
        assert abs(scalar_gap) < 1e-11
        comparisons[name] = {'state_stabilizer_error': norm(symmetry@h@symmetry-h),
                            'h_q_algebra_dimension': 8,
                            'polar_pairing': matrix_data(pairing),
                            'writer_channel_infidelity_under_S': gap,
                            'full_output_difference_under_alternative_writer': norm(output-alternative),
                            'scalar_difference_under_alternative_writer': scalar_gap}
    event_change = norm(symmetry@events[1]@symmetry-events[1])
    assert event_change > 1
    for name in ('dephased_1', 'dephased_2'):
        assert norm(phase_quarter@states[name]@adj(phase_quarter)-states[name]) < 1e-11
    assert max(norm(phase_quarter@p@adj(phase_quarter)-p) for p in events) < 1e-11
    assert abs(channel_infidelity(l, -l)) < 1e-11
    assert abs(channel_infidelity(swap, phase_pi@swap@adj(phase_pi))) < 1e-11
    assert abs(channel_infidelity(swap, phase_quarter@swap@adj(phase_quarter))-1) < 1e-11

    # Reset-to-record Kraus operators: a nonunitary covariance counterexample.
    reset_kraus = []
    for i in range(2):
        for j in range(4):
            operator = np.zeros((4, 4), dtype=complex)
            operator[i, j] = 1/np.sqrt(2)
            reset_kraus.append(operator)
    assert norm(sum(adj(k)@k for k in reset_kraus)-np.eye(4)) < 1e-11
    reset_output = dh.apply_channel(tuple(reset_kraus), states['dephased_1'])
    assert norm(reset_output-q/2) < 1e-11
    assert abs(float(np.trace(q@reset_output).real)-1) < 1e-11

    fixture_results = {}
    for name, h in states.items():
        expected_k, expected_a, expected_c, expected_d = EXPECTED[name]
        evidence = algebra_evidence(ec, (*events, h))
        k = cyclic_rank(h, q)
        d = derivative(h, q)
        assert (k, evidence['algebra_dimension'], evidence['commutant_dimension']) == (expected_k, expected_a, expected_c)
        assert abs(d-expected_d) < 1e-11
        fixture_results[name] = {'state': matrix_data(h), 'K_dimension': k,
                                'F_rank': int(np.linalg.matrix_rank(q@h@(np.eye(4)-q), 1e-10)),
                                'minimum_state_eigenvalue': float(np.linalg.eigvalsh(h).min()),
                                'formal_scalar_response_derivative': d, **evidence}

    rng = np.random.default_rng(264265)
    conjugations = []
    for name, h in states.items():
        for index in range(8):
            g = haar_unitary(rng, 4)
            gh, gq = g@h@adj(g), g@q@adj(g)
            generators = tuple(g@p@adj(g) for p in events)+(gh,)
            a_dim = ec.algebra_dimension(generators)
            c_dim = ec.commutant_dimension(generators)
            k = cyclic_rank(gh, gq)
            d_error = abs(derivative(gh, gq)-EXPECTED[name][3])
            reset_rotated = np.trace(gh)*gq/2
            reset_covariance_error = norm(reset_rotated-g@(q/2)@adj(g))
            assert (k, a_dim, c_dim) == EXPECTED[name][:3]
            assert d_error < 1e-9 and reset_covariance_error < 1e-9
            conjugations.append({'fixture': name, 'conjugation': index, 'K_dimension': k,
                                 'algebra_dimension': a_dim, 'commutant_dimension': c_dim,
                                 'derivative_error': d_error, 'reset_covariance_error': reset_covariance_error})
    assert len(conjugations) == 48
    result = {'status': 'PASS', 'source_parent': SOURCE, 'contract_commit': CONTRACT,
              'native_bridge': 'NOT_DERIVED', 'scientific_breakthrough': False,
              'scope': 'State/event algebraic availability and covariant unitary-selection boundary; no physical state-programming, coupling choice, or invocation derived.',
              'python_version': sys.version.split()[0], 'numpy_version': np.__version__,
              'source_identities': identities, 'source_mutation_control': 'REJECTED through actual verifier',
              'event_algebra_dimension': 5, 'record_projector': matrix_data(q),
              'event_tuple': [matrix_data(p) for p in events], 'coherent_comparisons': comparisons,
              'controls': {'S_changes_full_event_tuple_norm': event_change,
                           'global_phase_channel_infidelity': channel_infidelity(l, -l),
                           'swap_pi_phase_channel_infidelity': channel_infidelity(swap, phase_pi@swap@adj(phase_pi)),
                           'swap_quarter_phase_channel_infidelity': channel_infidelity(swap, phase_quarter@swap@adj(phase_quarter)),
                           'reset_trace_preservation_error': norm(sum(adj(k)@k for k in reset_kraus)-np.eye(4)),
                           'reset_record_weight': float(np.trace(q@reset_output).real)},
              'fixtures': fixture_results, 'conjugation_seed': 264265, 'conjugation_count': 48,
              'max_derivative_covariance_error': max(r['derivative_error'] for r in conjugations),
              'max_reset_covariance_error': max(r['reset_covariance_error'] for r in conjugations),
              'conjugation_cases': conjugations}
    payload = json.dumps(result, indent=2, sort_keys=True)+'\n'
    if args.output:
        args.output.write_text(payload)
        summary = {k: v for k, v in result.items() if k not in ('fixtures', 'conjugation_cases', 'event_tuple', 'record_projector')}
        summary['fixtures'] = {name: {k: v for k, v in row.items() if k not in ('state', 'source_generated_basis')} for name, row in fixture_results.items()}
        print(json.dumps(summary, indent=2, sort_keys=True))
    else:
        print(payload, end='')

if __name__ == '__main__':
    main()
