"""Same-model independent audit of PR281, including its stated sharpness.

This checks three exact single-side saturation instruments and replays two
original constructors by source hash. It does not instantiate a native caller.
"""
from pathlib import Path
import hashlib
import importlib.util
import json
import numpy as np
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
I = s.eye(3)
e = [I[:, j] for j in range(3)]
r = [(sum(e, s.zeros(3, 1)) - e[j])/s.sqrt(2) for j in range(3)]
K = [(I - e[j]*e[j].T)/s.sqrt(2) for j in range(3)]
records = []
for j in range(3):
    A = s.zeros(3)
    for i in range(3):
        T = K[i]*r[j]*r[j].T*K[i]
        N = sum((K[i]*r[k]*r[k].T*K[i] for k in range(3) if k != j), s.zeros(3))
        plane = [k for k in range(3) if k != i]
        gap = N - T/2
        u2 = gap.extract(plane, plane).nullspace()[0]
        u = s.zeros(3, 1)
        for k, value in zip(plane, u2):
            u[k] = value
        B = s.Rational(5, 9)*u*u.T/(u.T*u)[0]
        assert all(x >= 0 for x in B.eigenvals())
        assert all(x >= 0 for x in (I-B).eigenvals())
        A += K[i]*B*K[i]
    probabilities = [s.simplify((r[k].T*A*r[k])[0]) for k in range(3)]
    assert probabilities[j] == s.Rational(1, 2)
    assert sum(probabilities[k] for k in range(3) if k != j) == s.Rational(1, 4)
    assert s.simplify(probabilities[j]/sum(probabilities)) == s.Rational(2, 3)
    records.append({'selected_program': j, 'probabilities': list(map(str, probabilities)), 'posterior_equal_priors': '2/3'})

def original(name, expected):
    path = ROOT/'quantum_audit/source'/f'{name}.py'
    data = path.read_bytes()
    actual = hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
    assert actual == expected, (name, actual)
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

history = original('history_algebra', '44dfe458bfb620ca219c2351f4d4c5fc1d133613')
atomic = original('atomic_actualization', '3861dcad6b21d5f29a2888603fa94bb32e6d3c2c')
maximum_error = 0.0
for j in range(3):
    vector = np.ones(3); vector[j] = -1
    desired = np.outer(vector, vector)/4
    p = history.tetrahedral_projectors()[j+1]
    first, second = atomic.minimal_face_path(p, 0.5)
    for difference in (p - (np.eye(3)-np.outer(vector,vector)/3),
                       second.conj().T@second - desired,
                       first.conj().T@first + second.conj().T@second - np.eye(3)):
        error = float(np.max(np.abs(difference)))
        maximum_error = max(maximum_error, error)
        assert error < 2e-15

result = {'review': 'same-model independent local review; not Gemini or CI',
          'resolved_first_bound': 'accepted under stated fixed-frame contract',
          'exact_saturation_at_true_probability_half': records,
          'original_constructor_identity': 'J = minimal_face_path(tetrahedral_projectors()[j+1], 1/2)[1]; J^* J = |s_j><s_j|/4',
          'original_source_numeric_error_below_2e_minus_15': maximum_error < 2e-15,
          'native_binding': 'NOT_DERIVED'}
print(json.dumps(result, indent=2))
Path(__file__).with_name('independent_review_result.json').write_text(json.dumps(result, indent=2)+'\n')
