"""Independent audits of packet vertices, pruning loss and affine preparation models."""
import hashlib
import itertools
import json
import math
from pathlib import Path
import subprocess
import sys

import numpy as np
from scipy.optimize import linprog


def entropy(probabilities):
    return -sum(v * math.log2(v) for v in probabilities if v > 0)


def kl(p, q):
    return sum(v * math.log2(v / w) for v, w in zip(p, q) if v > 0)


def rounded(x):
    return round(float(x), 9)


def merges(p):
    rows = []
    for i, j in itertools.combinations(range(3), 2):
        mass = p[i] + p[j]
        coarsened = [mass, 1 - mass]
        expected = list(p)
        expected[i] = expected[j] = mass / 2
        erased = [entropy(p) - entropy(coarsened), entropy(coarsened)]
        averaged = [kl(p, expected), kl(expected, [1/3]*3)]
        assert abs(sum(erased)-entropy(p))<1e-12
        assert abs(sum(averaged)-kl(p,[1/3]*3))<1e-12
        rows.append({"first_pair": [i+1, j+1], "shannon_step_bits": list(map(rounded, erased)),
                     "conditional_expectation_step_bits": list(map(rounded, averaged)),
                     "sum_squares": rounded(sum(v*v for v in erased))})
    return rows


def checked_spectrum(a):
    vals, basis = np.linalg.eigh(a)
    assert min(vals) > -1e-12 and np.isclose(sum(vals), 1)
    return np.maximum(vals, 0), basis


def vn(a):
    vals, _ = checked_spectrum(a)
    return entropy(vals)


def quantum_relative(a, b):
    # Compute Tr(a log a) in a's eigenbasis and Tr(a log b) in b's.
    vals, basis = checked_spectrum(b)
    masses = np.real(np.diag(basis.conj().T @ a @ basis))
    if sum(masses[vals < 1e-13]) > 1e-10:
        return math.inf
    return -vn(a) - sum(w * math.log2(v) for w, v in zip(masses, vals) if v >= 1e-13)


def audit_quantum_loss():
    identity = np.eye(2)
    pauli = (np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]))
    cases = 0
    pure_steps = {}
    for xyz in [(0,0,0), (0,0,1), (1,0,0), (0,1,0), (.6,0,.8), (.3,-.4,.5)]:
        rho = (identity + sum(coef * m for coef, m in zip(xyz, pauli))) / 2
        for axis, unitary in zip("XYZ", pauli):
            projected = (rho + unitary @ rho @ unitary.conj().T) / 2
            first = quantum_relative(rho, projected)
            last = quantum_relative(projected, identity/2)
            assert abs(first - (vn(projected) - vn(rho))) < 1e-10
            assert abs(first + last - quantum_relative(rho, identity/2)) < 1e-10
            if xyz == (0,0,1):
                pure_steps[axis] = [rounded(first), rounded(last)]
            cases += 1
    # Same reset endpoint, different costs for general stochastic channels.
    p, mid, q = [.75,.25], [.625,.375], [.5,.5]
    return {"qubit_chains_checked": cases, "pure_Z_to_scalar_via_Z": pure_steps["Z"],
            "pure_Z_to_scalar_via_X": pure_steps["X"],
            "reset_direct": rounded(kl(p,q)), "reset_via_intermediate": rounded(kl(p,mid)+kl(mid,q))}


def check_packet(raw, packet_archive, packet_study, previous_record):
    executed = subprocess.check_output([sys.executable, "-B", str(packet_study / "replay.py"),
                                        str(packet_archive), str(previous_record)])
    assert executed == raw
    data = json.loads(raw)
    # Recount from successive holdings. Ignore the published scoring fields.
    nlabels = len(data["normalized_digest_by_relabeling"])
    assert nlabels == 24 and len(set(data["normalized_digest_by_relabeling"].values())) == 1
    assert not data["relabeling_exceptions"]
    matched = hits = both = unsupported = 0
    for k, loss in data["canonical_cases"].items():
        if not k.endswith("_loss"):
            continue
        child_id, a_id, marks, _ = k.split("_")
        child = int(child_id.removeprefix("child"))
        a = int(a_id.removeprefix("A"))
        def split(record):
            vertices = record["vertices"]
            boundary, = [i for i in range(1,len(vertices)) if not (vertices[i-1][child]&1) and vertices[i][child]&1]
            edits = []
            for old, new in zip(vertices[boundary:], vertices[boundary+1:]):
                diffs = [(site, y-x) for site,(x,y) in enumerate(zip(old,new)) if x!=y]
                assert len(diffs)==1
                edits.append(diffs[0])
            return vertices[boundary], edits
        boundary, edits = split(loss)
        assert edits == split(data["canonical_cases"][k.removesuffix("loss")+"ordinary"])[1]
        matched += 1
        if marks != "AB":
            continue
        both += 1
        # Enumerate candidate maps at the boundary using that vertex alone.
        valid = []
        for left in itertools.combinations(range(3,8),2):
            parents = (0,0,*(1 if v in left else 2 for v in range(3,8)))
            if all(boundary[v] & ~boundary[p] == 0 for v,p in enumerate(parents,1)):
                valid.append(parents)
        tree, = valid
        supported, = [v for v in (5,7) if boundary[tree[v-1]] & 1]
        assert a != supported and edits == [(5,1),(7,1)]
        hits += edits[0][0] == supported
        unsupported += (a,1) in edits
    return {"frozen_replay_sha256":hashlib.sha256(executed).hexdigest(), "ordinary_loss_pairs":matched*nlabels,
            "two_leaf_presentations":both*nlabels, "supported_first":hits*nlabels,
            "unsupported_eventually":unsupported*nlabels}


CORNERS = list(itertools.product((-1,1), repeat=2))
def affine_feasible(states):
    # Four affine corner masses, each with coefficients (constant, z, x).
    eq, rhs, ub = [], [], []
    for z,x in states:
        point = np.array([1,z,x])
        for idx, goal in enumerate((1,z,x)):
            weights = [((1,*corner)[idx]) for corner in CORNERS]
            eq.append(np.concatenate([w * point for w in weights]))
            rhs.append(goal)
        for j in range(4):
            row = np.zeros((4,3))
            row[j] = -point
            ub.append(row.ravel())
    res = linprog(np.zeros(12), A_eq=eq,b_eq=rhs,A_ub=ub,b_ub=np.zeros(len(ub)),
                  bounds=(None,None),method="highs")
    assert res.status in (0,2),res.message
    return res.status == 0


def prepare():
    base = [(1,0),(-1,0),(0,1)]
    assert affine_feasible(base)
    totals = {"feasible":0,"infeasible":0}
    for z,x in itertools.product(range(-5,6),repeat=2):
        if z*z+x*x > 25: continue
        expected = abs(z)+abs(x)<=5
        for use_minus in (False,True):
            states = base + ([(0,-1)] if use_minus else []) + [(z/5,x/5)]
            outcome = affine_feasible(states)
            assert outcome == expected, (states,outcome)
            totals["feasible" if outcome else "infeasible"] += 1
    return {"baseline_three_feasible":True, "grid_with_and_without_negative_X":totals,
            "psi_3_5_4_5_min_corner_mass":rounded((1-.6-.8)/4)}


if __name__ == "__main__":
    archive, study, prior = map(Path,sys.argv[1:])
    p = [.5,.25,.25]
    out = {"packet":check_packet((study/"result.json").read_bytes(),archive,study,prior),
           "equal_quarters":merges(p), "distinct_weights":merges([.5,.3,.2]),
           "von_neumann":audit_quantum_loss(),"preparations":prepare()}
    print(json.dumps(out, sort_keys=True, indent=2))
