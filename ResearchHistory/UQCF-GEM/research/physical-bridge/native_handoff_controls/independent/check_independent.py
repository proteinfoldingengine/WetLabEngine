"""Independent bounded structural verifier and exact rational quantum controls.

No original research implementation is imported. The structural producer output
is read as data after execution; covers are enumerated directly. Quantum matrices
use pairs of fractions, including imaginary off-diagonal basis elements.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as F
from functools import lru_cache
from collections import Counter
from itertools import combinations, permutations
import json
import gzip
from pathlib import Path


def freeze(rows):
    return tuple(frozenset(row) for row in rows)


def plain(rows):
    return [sorted(row) for row in rows]


@lru_cache(maxsize=50000)
def brute_cover(rows):
    labels = sorted(set().union(*rows))
    for size in range(len(labels) + 1):
        for candidate in combinations(labels, size):
            if all(set(candidate).intersection(row) for row in rows):
                return candidate
    raise ValueError("no cover")


def move(rows, i, label, add):
    out = list(rows)
    assert (label in out[i]) != add
    out[i] = out[i] | {label} if add else out[i] - {label}
    return tuple(out)


def packet_vertices(rows, x, y):
    # Eligibility is captured at entry; each actual gain uses the evolving state.
    eligible = tuple(i for i, row in enumerate(rows) if y in row)
    trajectory = [rows]
    for i in eligible:
        if x not in trajectory[-1][i]:
            trajectory.append(move(trajectory[-1], i, x, True))
    return trajectory


def bridge(start, goal):
    trajectory = [start]
    additions = [(i, x) for i in range(len(goal))
                 for x in sorted(goal[i] - start[i])]
    for i, x in additions:
        trajectory.append(move(trajectory[-1], i, x, True))
    deletions = [(i, x) for i in range(len(goal))
                 for x in sorted(trajectory[-1][i] - goal[i])]
    for i, x in deletions:
        trajectory.append(move(trajectory[-1], i, x, False))
    assert trajectory[-1] == goal
    return trajectory


def independently_lower(path, q):
    current = list(path)
    layers = []
    while max(len(brute_cover(v)) for v in current) > q:
        peak = max(len(brute_cover(v)) for v in current)
        assert len(brute_cover(current[0])) < peak
        assert len(brute_cover(current[-1])) < peak
        replacements = []
        for v in current:
            h = brute_cover(v)
            replacements.append(packet_vertices(v, h[0], h[1])[-1]
                                if len(h) == peak else v)
        rebuilt = [replacements[0]]
        for target in replacements[1:]:
            rebuilt.extend(bridge(rebuilt[-1], target)[1:])
        layers.append({"peak": peak, "before": len(current), "after": len(rebuilt)})
        current = rebuilt
    return current, layers


def independent_layers(case):
    family, parameters, initial_rows, choices = case["identity"]
    assert family == "M1" and parameters["kind"] == "layers"
    initial = freeze(initial_rows)
    q = parameters["q"]
    legs = []
    calls = []
    for reverse in (False, True):
        leg = [initial]
        leg_calls = []
        while len(brute_cover(leg[-1])) > q:
            h = brute_cover(leg[-1])
            x, y = (h[-1], h[-2]) if reverse else (h[0], h[1])
            step = packet_vertices(leg[-1], x, y)
            assert len(brute_cover(step[-1])) == len(h) - 1
            leg_calls.append({"pair": [x, y], "before": plain(step[0]),
                              "after": plain(step[-1]), "vertices": len(step)})
            leg.extend(step[1:])
        legs.append(leg)
        calls.append(leg_calls)
    original = list(reversed(legs[0])) + legs[1][1:]
    final, layers = independently_lower(original, q)
    return {"path": [plain(v) for v in final],
            "tau": [len(brute_cover(v)) for v in final],
            "original_path": [plain(v) for v in original], "layers": layers,
            "calls": calls, "legs": legs}


def case_identity(rows, k, floors, peak):
    return {"identity":["M1",{"kind":"layers","k":k,"a":floors,"q":3},
                         [sorted(row) for row in rows],{"peak":peak}]}


def canonical_case(case):
    return json.dumps(case["identity"],sort_keys=True,separators=(",",":"))


def independent_universe():
    entries=[]
    for k in (4,5,6):
        for mask in range(1,2**k):
            tail=[i for i in range(k) if mask & 2**i]
            rows=[[i] for i in range(k)]+[tail]
            for floor in range(1,len(tail)+1):
                entries.append(("archive",case_identity(rows,k,[1]*k+[floor],k),None,None))
    a=[[0],[1],[2],[4],[5],[2,4],[3,4]]
    b=[[0],[1],[3],[4],[5],[2,4],[3,4]]
    mask=[[0],[1],[4],[4],[5],[2,4],[3,4]]
    ambiguity=[[0],[1],[2,3],[4],[5],[2,4],[3,4]]
    for label,rows,peak in (("A",a,5),("B",b,5),("mask",mask,4),("ambiguity",ambiguity,5)):
        entries.append(("diagnostic",case_identity(rows,6,[1]*7,peak),label,None))
    for arm,rows in (("A",a),("B",b)):
        for permutation in permutations(range(6)):
            changed=[[permutation[x] for x in row] for row in rows]
            entries.append(("label_permutation",case_identity(changed,6,[1]*7,5),arm,permutation))
        for offset in range(7):
            order=tuple(range(offset,7))+tuple(range(offset))
            changed=[rows[i] for i in order]
            entries.append(("row_rotation",case_identity(changed,6,[1]*7,5),arm,order))
    return entries


def covariance_summary(cases, universe):
    index={(item["panel"],canonical_case(item["case"])):item for item in cases}
    baselines={arm:index[(panel,canonical_case(case))]["record"]
               for panel,case,arm,_ in universe if panel=="diagnostic" and arm in ("A","B")}
    answers={}
    for panel in ("label_permutation","row_rotation"):
        answers[panel]={}
        for arm in ("A","B"):
            count={"cases":0,"oriented_endpoints_match":0,"unordered_endpoints_match":0,
                   "complete_emitted_path_match":0,"complete_emitted_path_match_up_to_reversal":0,
                   "oriented_forward_leg_endpoint_match":0,"oriented_reverse_leg_endpoint_match":0}
            witness=None
            baseline=baselines[arm]
            for selected,case,which,transport in universe:
                if selected!=panel or which!=arm: continue
                record=index[(panel,canonical_case(case))]["record"]
                if panel=="label_permutation":
                    change=lambda rows: [sorted(transport[x] for x in row) for row in rows]
                else:
                    change=lambda rows: [rows[i] for i in transport]
                expected=[change(v) for v in baseline["path"]]
                actual=record["path"]
                left=actual[0]==expected[0]; right=actual[-1]==expected[-1]
                unoriented=left and right or actual[0]==expected[-1] and actual[-1]==expected[0]
                full=actual==expected
                reverse=full or actual==list(reversed(expected))
                count["cases"]+=1
                count["oriented_endpoints_match"]+=left and right
                count["unordered_endpoints_match"]+=unoriented
                count["complete_emitted_path_match"]+=full
                count["complete_emitted_path_match_up_to_reversal"]+=reverse
                # Clipping preserves both completed leg endpoints exactly.
                count["oriented_forward_leg_endpoint_match"]+=left
                count["oriented_reverse_leg_endpoint_match"]+=right
                if witness is None and not unoriented:
                    witness={"transport":list(transport),"expected_endpoints":[expected[0],expected[-1]],
                             "actual_endpoints":[actual[0],actual[-1]],"key":index[(panel,canonical_case(case))]["key"]}
            answers[panel][arm]={"counts":count,"first_unordered_endpoint_failure":witness}
    return answers


def check_structural(path):
    cases = json.loads(gzip.decompress(path.read_bytes()).decode() if path.suffix==".gz" else path.read_text())
    universe=independent_universe()
    expected_inventory=Counter((panel,canonical_case(case)) for panel,case,_,_ in universe)
    actual_inventory=Counter((item["panel"],canonical_case(item["case"])) for item in cases)
    assert actual_inventory==expected_inventory, "independent universe mismatch, omission or duplicate"
    checked = {"archive": 0, "diagnostic": 0,
               "label_permutation": 0, "row_rotation": 0}
    mismatches = []
    diagnostic = {}
    archive_pair_schedule = True
    first_edge_emitted = 0
    first_state_in_returned_domain = 0
    for item in cases:
        case, record = item["case"], item["record"]
        expected = independent_layers(case)
        checked[item["panel"]] += 1
        for key in ("path", "tau"):
            if record[key] != expected[key]:
                mismatches.append({"key": item["key"], "field": key})
        for key in ("original_path", "layers"):
            if record["facts"][key] != expected[key]:
                mismatches.append({"key": item["key"], "field": "facts." + key})
        leg = expected["legs"][0]
        returned = [freeze(v) for v in record["path"]]
        if len(leg) > 1:
            edge = (leg[0], leg[1])
            first_edge_emitted += any((a, b) == edge for a, b in zip(returned, returned[1:]))
            first_state_in_returned_domain += len(brute_cover(leg[0])) <= case["identity"][1]["q"]
        if item["panel"] == "archive":
            k = case["identity"][1]["k"]
            expected_forward = [[0, y] for y in range(1, k - 2)]
            expected_reverse = [[k - 1, y] for y in range(k - 2, 1, -1)]
            archive_pair_schedule &= [v["pair"] for v in expected["calls"][0]] == expected_forward
            archive_pair_schedule &= [v["pair"] for v in expected["calls"][1]] == expected_reverse
        if item["panel"] == "diagnostic":
            diagnostic[item["key"]] = {
                "forward_pairs": [v["pair"] for v in expected["calls"][0]],
                "forward_endpoint": plain(leg[-1]),
                "first_leg_edge": [plain(v) for v in leg[:2]],
                "initial_tau": len(brute_cover(leg[0])),
                "emitted_initial_tau": expected["tau"][0],
                "first_leg_edge_in_emitted_path": any((a,b)==(leg[0],leg[1]) for a,b in zip(returned,returned[1:]))
            }
    assert checked == {"archive":304, "diagnostic":4,
                       "label_permutation":1440, "row_rotation":14}, checked
    assert not mismatches, mismatches[:5]
    assert archive_pair_schedule
    assert first_edge_emitted == 0
    assert first_state_in_returned_domain == 0
    return {"status": "PASS_INDEPENDENT_FULL_RECORD_COMPARISON",
            "checked": checked, "total": len(cases), "mismatches": mismatches,
            "archived_pair_schedule_tail_independent": archive_pair_schedule,
            "independent_universe_exact_match":True,
            "covariance":covariance_summary(cases,universe),
            "first_leg_edge_present_in_emitted_path_count": first_edge_emitted,
            "first_leg_prestate_admissible_in_returned_domain_count": first_state_in_returned_domain,
            "diagnostic": diagnostic}


# Gaussian rationals: each scalar is (real Fraction, imaginary Fraction).
ZERO = (F(0), F(0))
ONE = (F(1), F(0))
IMAG = (F(0), F(1))


def scalar(x):
    return x if isinstance(x, tuple) else (F(x), F(0))


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def neg(x):
    return (-x[0], -x[1])


def mul(x, y):
    return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])


def conjugate(x):
    return (x[0], -x[1])


def matrix(rows):
    return [[scalar(x) for x in row] for row in rows]


def zeros(m, n):
    return [[ZERO for _ in range(n)] for _ in range(m)]


def eye(n):
    return matrix([[int(i==j) for j in range(n)] for i in range(n)])


def plus(a, b):
    return [[add(x,y) for x,y in zip(ar,br)] for ar,br in zip(a,b)]


def scale(a, value):
    return [[mul(x,scalar(value)) for x in row] for row in a]


def minus(a, b):
    return plus(a,scale(b,-1))


def adjoint(a):
    return [[conjugate(a[j][i]) for j in range(len(a))] for i in range(len(a[0]))]


def times(a, b):
    answer = zeros(len(a),len(b[0]))
    for i in range(len(a)):
        for j in range(len(b[0])):
            for k in range(len(b)):
                answer[i][j] = add(answer[i][j], mul(a[i][k],b[k][j]))
    return answer


def trace(a):
    out = ZERO
    for i in range(len(a)):
        out = add(out,a[i][i])
    return out


def norm_squared(a):
    return sum((x[0]*x[0]+x[1]*x[1] for row in a for x in row), F(0))


def diagonal(a):
    return [[a[i][j] if i==j else ZERO for j in range(len(a))] for i in range(len(a))]


def partial_record(joint):
    result = zeros(3,3)
    for j in range(3):
        for k in range(3):
            for r in range(3):
                result[j][k] = add(result[j][k],joint[3*r+j][3*r+k])
    return result


def partial_carrier(joint):
    result = zeros(3,3)
    for r in range(3):
        for s in range(3):
            for j in range(3):
                result[r][s] = add(result[r][s],joint[3*r+j][3*s+j])
    return result


def tensor(a, b):
    return [[mul(a[i//len(b)][j//len(b[0])], b[i%len(b)][j%len(b[0])])
             for j in range(len(a[0])*len(b[0]))]
            for i in range(len(a)*len(b))]


def rational_text(x):
    if isinstance(x,tuple):
        assert x[1] == 0
        x = x[0]
    return str(x)


def matrix_text(a):
    return [[rational_text(x) for x in row] for row in a]


def positive_semidefinite_real(a):
    assert all(x[1]==0 for row in a for x in row)
    b=[[x[0] for x in row] for row in a]
    assert all(b[i][j]==b[j][i] for i in range(len(b)) for j in range(len(b)))
    while b:
        if any(b[i][i]<0 for i in range(len(b))): return False
        pivot=next((i for i in range(len(b)) if b[i][i]>0),None)
        if pivot is None: return all(x==0 for row in b for x in row)
        rest=[i for i in range(len(b)) if i!=pivot]
        value=b[pivot][pivot]
        b=[[b[i][j]-b[i][pivot]*b[pivot][j]/value for j in rest] for i in rest]
    return True


def check_quantum():
    # V=W/sqrt(2), so every joint writer output is W H W^*/2.
    w = matrix([[int(r != j and j == k) for k in range(3)]
                for r in range(3) for j in range(3)])
    wd = adjoint(w)
    identity = eye(9)
    q = matrix([[int(a==b and a//3 != a%3) for b in range(9)] for a in range(9)])
    s = scale(times(w,wd),F(1,2))
    n = minus(identity,s)
    assert scale(times(wd,w),F(1,2)) == eye(3)
    assert times(s,s) == s
    assert times(q,s) == s
    basis = []
    for i in range(3):
        h = zeros(3,3); h[i][i] = ONE; basis.append(h)
    for i,j in combinations(range(3),2):
        h = zeros(3,3); h[i][j] = h[j][i] = ONE; basis.append(h)
        h = zeros(3,3); h[i][j] = IMAG; h[j][i] = neg(IMAG); basis.append(h)
    for h in basis:
        joint = scale(times(times(w,h),wd),F(1,2))
        reduced = partial_record(joint)
        assert reduced == scale(plus(h,diagonal(h)),F(1,2))
        assert minus(scale(reduced,2),diagonal(reduced)) == h
    cases = {}
    marginals = {}
    for label,h in (("H0_mixed",scale(eye(3),F(1,3))),
                    ("H1_coherent",matrix([[F(1,3)]*3 for _ in range(3)]))):
        y = scale(times(times(w,h),wd),F(1,2))
        c = partial_record(y)
        r = partial_carrier(y)
        marginals[label] = c
        dephased = [[y[a][b] if a//3 == b//3 else ZERO for b in range(9)] for a in range(9)]
        product = tensor(r,c)
        guard = lambda z: plus(times(times(s,z),s),times(times(n,z),n))
        assert times(times(q,y),q) == y
        assert guard(y) == y
        assert partial_record(dephased) == c
        assert partial_record(product) == c
        assert partial_carrier(product) == r
        assert times(times(q,dephased),q) == dephased
        assert trace(y) == trace(dephased) == trace(product) == ONE
        assert all(positive_semidefinite_real(z) for z in (y,c,r,dephased,product))
        assert dephased != y
        # Same complete carrier would reconstruct the original H; dephasing is
        # therefore outside the image of this unchanged intact writer.
        recovered_h = minus(scale(partial_record(dephased),2),diagonal(partial_record(dephased)))
        assert recovered_h == h
        assert scale(times(times(w,recovered_h),wd),F(1,2)) != dephased
        leak = trace(times(minus(identity,q),product))
        assert leak == scalar(F(1,3))
        projector_readings=[]; branch_probabilities=[]
        for excluded in range(3):
            p = matrix([[int(i==j and i!=excluded) for j in range(3)] for i in range(3)])
            probability = trace(times(p,c))
            projector_readings.append(rational_text(probability))
            branch_probabilities.append(rational_text(mul(scalar(F(1,2)),probability)))
            assert probability == scalar(F(2,3))
        norm = norm_squared(minus(guard(dephased),dephased))
        if label == "H0_mixed":
            assert dephased == scale(q,F(1,6))
            assert norm == 0
        else:
            assert norm > 0
        cases[label] = {
            "writer_state":matrix_text(y),
            "carrier":matrix_text(c),
            "pointer":matrix_text(r),
            "dephased_state":matrix_text(dephased),
            "dephased_guard_output":matrix_text(guard(dephased)),
            "dephased_record_marginal":matrix_text(partial_carrier(dephased)),
            "product_state":matrix_text(product),
            "product_guard_output":matrix_text(guard(product)),
            "record_dephasing_preserves_complete_carrier":True,
            "record_dephasing_preserves_Q":True,
            "joint_marginals_and_masks_positive_semidefinite":True,
            "record_dephasing_outside_intact_writer_image":True,
            "record_dephasing_guard_change_norm_squared":rational_text(norm),
            "record_dephasing_record_marginal_change_norm_squared":rational_text(norm_squared(minus(partial_carrier(dephased),r))),
            "product_mask_guard_change_norm_squared":rational_text(norm_squared(minus(guard(product),product))),
            "product_mask_forbidden_coordinate_weight":rational_text(leak),
            "coordinate_projector_expectations":projector_readings,
            "instrument_branch_probabilities":branch_probabilities}
    assert diagonal(marginals["H0_mixed"]) == diagonal(marginals["H1_coherent"])
    assert marginals["H0_mixed"] != marginals["H1_coherent"]
    return {"status":"PASS_EXACT_GAUSSIAN_RATIONAL_CONTROLS",
            "hermitian_basis_elements_checked":len(basis),
            "carrier_map":"L(H)=(H+diag(H))/2",
            "inverse_on_image":"H=2L(H)-diag(L(H))",
            "H0_H1_equal_populations":True,"H0_H1_equal_full_carrier":False,
            "H0_H1_carrier_difference_norm_squared":rational_text(norm_squared(minus(marginals["H0_mixed"],marginals["H1_coherent"]))),
            "cases":cases,
            "scope":"Fixed V and intact outputs VHV*. Record-only processing can create different same-carrier joint states outside that image; no general same-marginal impossibility is claimed.",
            "native_binding":"NOT_DERIVED"}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--cases",type=Path,required=True)
    parser.add_argument("--output",type=Path,default=Path(__file__).with_name("RESULT.json"))
    args=parser.parse_args()
    result={"structural":check_structural(args.cases),"quantum":check_quantum(),
            "review_scope":"Independent implementation, same GPT lineage; not external review or whole foundational-stack certification.",
            "native_binding":"NOT_DERIVED"}
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"status":"PASS","structural_cases":result["structural"]["total"],
                      "quantum_basis":result["quantum"]["hermitian_basis_elements_checked"]},sort_keys=True))


if __name__ == "__main__":
    main()
