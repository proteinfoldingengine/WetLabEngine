#!/usr/bin/env python3
"""Original Task 30 response solver: exact access-rank audit, not a native event.
Usage: python access_audit.py /path/to/original/pruning_response.py
Requires numpy and sympy. No external model invocation.
"""
import ast
import hashlib
import importlib.util
import inspect
import itertools
import json
import pathlib
import sys

import numpy as np
import sympy as sp

PIN = '937325efc761d988d3cf34eb3378035a610e0773'

def load(path):
    raw = pathlib.Path(path).read_bytes()
    assert hashlib.sha1(f'blob {len(raw)}\0'.encode() + raw).hexdigest() == PIN
    spec = importlib.util.spec_from_file_location('original', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def exact_green(mod, keys):
    n = len(keys)
    L = sp.Matrix(mod.lap(keys).astype(int))
    J = sp.ones(n, n) / n
    G = (L + J).inv() - J
    assert L * G == sp.eye(n) - J and G * L == sp.eye(n) - J
    assert G * sp.ones(n, 1) == sp.zeros(n, 1)
    return G

def encode(x):
    return [str(v) for v in x]

def main(path):
    mod = load(path)
    # Recover the literal historical cases from the verified original source.
    cases = ast.literal_eval(ast.parse(inspect.getsource(mod.run)).body[0].body[0].value)
    historical = mod.run()
    assert historical['case_count'] == len(cases) == 4
    assert historical['verdict'] == 'SYSTEMATIC_MISMATCH'
    counts = dict(single_source=0, cross_fiber_ordered=0, same_fiber_ordered=0,
                  initial_receiver_grade_equal=0, pre_response_distinguishes=0,
                  owner_rank_tests=0, nonzero_nullity_tests=0,
                  nullspace_basis_vectors=0, numeric_column_checks=0)
    audit = []
    for number, (X, Y) in enumerate(cases, 1):
        removed = [i for i, x in enumerate(X) if x not in Y]
        P = sp.zeros(len(Y), len(X))
        for j, x in enumerate(X):
            P[Y.index(mod.retract(x, Y)), j] = 1
        G, C = exact_green(mod, X), exact_green(mod, Y)
        H = C * P
        # Check the actual inherited push and solve on every basis column.
        # These basis checks certify the linear diagnostic over the whole space.
        for j in range(len(X)):
            e = np.eye(len(X))[j]
            assert np.allclose(mod.push(e, X, Y), np.array(P[:, j], float).ravel(), atol=1e-12, rtol=0)
            assert np.allclose(mod.solve(X, e), np.array(G[:, j], float).ravel(), atol=1e-12, rtol=0)
            assert np.allclose(mod.solve(Y, mod.push(e, X, Y)), np.array(H[:, j], float).ravel(), atol=1e-12, rtol=0)
            counts['numeric_column_checks'] += 3
        owners = sorted({mod.retract(X[i], Y) for i in removed})
        records = []
        for a in owners:
            r, t = X.index(a), Y.index(a)
            # Delta is supported entirely on removed addresses. Impose equal total
            # grade and blindness of the nominated owner's original fine response.
            M = sp.ones(1, len(removed)).col_join(G[r, removed])
            B = P[:, removed]
            # The entire P1 contrast, not just the owner's response, vanishes.
            assert M.rank() == M.col_join(B).rank()
            coeffs = []
            for k in range(len(Y)):
                sol = M.T.gauss_jordan_solve(B[k, :].T)[0]
                assert sol.T * M == B[k, :]
                coeffs.append(encode(sol))
            basis = M.nullspace()
            for d in basis:
                assert B*d == sp.zeros(len(Y), 1)
                assert H[t, removed]*d == sp.zeros(1, 1)
            counts['owner_rank_tests'] += 1
            counts['nonzero_nullity_tests'] += bool(basis)
            counts['nullspace_basis_vectors'] += len(basis)
            records.append(dict(owner=a, pre_response_row=encode(G[r, removed]),
                                post_response_row=encode(H[t, removed]), rank=M.rank(),
                                nullity=len(basis), stacked_rank=M.col_join(B).rank(),
                                pushed_grade_rows_in_pre_span=coeffs))
        for u in removed:
            a = mod.retract(X[u], Y)
            r = X.index(a)
            e = sp.eye(len(X))[:, u]
            assert e[r] == 0 and (G*e)[r] != 0
            counts['single_source'] += 1
            counts['initial_receiver_grade_equal'] += 1
            counts['pre_response_distinguishes'] += 1
        for u,v in itertools.permutations(removed, 2):
            a,b = mod.retract(X[u], Y),mod.retract(X[v], Y)
            r = X.index(a)
            d = sp.eye(len(X))[:,u] - sp.eye(len(X))[:,v]
            if a == b:
                assert P*d == sp.zeros(len(Y),1)
                assert (G*d)[r] == 0
                counts['same_fiber_ordered'] += 1
            else:
                assert d[r] == 0 and (G*d)[r] != 0
                counts['cross_fiber_ordered'] += 1
                counts['initial_receiver_grade_equal'] += 1
                counts['pre_response_distinguishes'] += 1
        audit.append(dict(case=number, fine=X, coarse=Y, removed=[X[i] for i in removed], owners=records))
    assert counts['single_source']==12 and counts['cross_fiber_ordered']==18
    assert counts['initial_receiver_grade_equal']==counts['pre_response_distinguishes']==30
    assert counts['owner_rank_tests']==8
    return dict(original_blob=PIN, historical_run=historical, counts=counts, cases=audit,
                scope='original four Task 30 fixtures, removed-only equal-total contrasts, assumed access to pre-pruning scalar response',
                native_bridge_status='NOT_DERIVED', gemini_called=False)

if __name__=='__main__':
    print(json.dumps(main(sys.argv[1]), indent=2, sort_keys=True))
