# Exact-version review record · Working R28 §5.10.3

F16/Q02-R28-THIRD-QUBIT-RELATION · 27 December 2026 Phoenix · [195] companion

[Predecessor](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8121981776) · [Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/9cba85225b7843d7a60a949ff79602dd573ac969/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/third_qubit_relation/SCOPE.md) · [Additional phase question](https://github.com/proteinfoldingengine/WetLabEngine/blob/cd4b0512d6d1473d05c99fcce6ddf1645190620c/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/third_qubit_relation/REFINEMENT.md) · [Proof and controls](https://github.com/proteinfoldingengine/WetLabEngine/blob/f0b8e0a6194f66fa57a1e639c64a892fc59f2305/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/third_qubit_relation/README.md) · [Handoff](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8122246282) · [Reviewed manuscript](https://github.com/proteinfoldingengine/WetLabEngine/blob/10abd2adb9cd10b423d46d9a85782b0eda064e7a/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#5103-can-a-hidden-relationship-with-c-require-a-change)

## Independent review

[UQCF-R28-TQR-REVIEW-20261227-A](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8122356198) by proteinfolding-grokbot (343582346) names the exact proposal and evidence. **Reproduced and conditionally supported.** The reviewer reports two matching runs of each program, direct reconstruction of the marginals, four interior overlaps with both phase signs, the endpoint symmetries, the independent-observable rank bounds and the identity control. The independent endpoint enumeration and extra fixtures are reviewer reports. Their separate source was not deposited. They support the analytical proof and do not certify a dynamical law.

Two details in the review deserve precision.

- Result 1 refers to 61 bytes of standard output from the deliberately retained failing program. That is the first line of the 356-byte INITIAL.txt. The entire file includes a traceback. The successful replay is a different file, and both its component digests match the review.
- In result 6 the rank-one phase example at r=0 can only describe a chosen basis. The largest eigenvalue is degenerate. No unique rank-one top projector is specified there. The universal conclusion about silence at that endpoint requires covariance of the selected output. Applying a phase to the entire top space leaves the input unchanged.

### Supplemental endpoint check outside the reviewed packet

With tags Φ± at r=0, choosing a phase on Φ+ gives (2/3,0,0), but choosing a phase on (Φ+ + i Φ−)/√2 gives (2/3,2/3,2/3). The second choice inserts an extra direction and breaks the required covariance. This post-review author control explains the scope of result 6. It changes no bound or claim of the proof.

```python
import sympy as s
K=s.kronecker_product
I=s.eye(2)
e=s.eye(4)
plus=(e[:,0]+e[:,3])/s.sqrt(2)
minus=(e[:,0]-e[:,3])/s.sqrt(2)
def p(v):
    return v*v.H
def distances(t):
    paulis=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-s.I],[s.I,0]]),s.diag(1,-1)]
    h=s.eye(8)/6-2*t/3
    out=[]
    for j in [2,1,0]:
        # Average conjugations on the traced qubit and keep the lifted operator.
        f=h
        for a in paulis:
            l=[I]*3
            l[j]=a
            v=K(*l)
            f=f+v*h*v
        out.append(sum(abs(x)*m for x,m in (f/4).eigenvals().items())/2)
    return tuple(out)
q=K(p(plus),p(I[:,0]))+K(p(minus),p(I[:,1]))
for v in [plus,(plus+s.I*minus)/s.sqrt(2)]:
    u=K(e+(s.I-1)*p(v),I)
    print(distances(s.simplify(u*q*u.H)))
```

## Author verification

The eight files at `f0b8e0a6194f66fa57a1e639c64a892fc59f2305` match the deposited text. The review proposal at `10abd2adb9cd10b423d46d9a85782b0eda064e7a` adds a section, a revision note and a companion entry at [195]. The research question and exploratory candidates were documented before the computational checks. The scripts were committed with the evidence, without a separate program freeze.

The prior §5.10.2 replay matched SHA-256 `12a88847c1da6d5332fac452adb43e9971f6c0a13eb5633de8c903a19ae141f4`. For the new tests the initial [failed control](https://github.com/proteinfoldingengine/WetLabEngine/blob/f0b8e0a6194f66fa57a1e639c64a892fc59f2305/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/third_qubit_relation/INITIAL.txt) compared an unsimplified symbolic product structurally. At c=4/5 the unitary diagonal product includes (3−i)(3+i)/10 = 1. Algebraic simplification produces exactly zero residual. The [initial script](https://github.com/proteinfoldingengine/WetLabEngine/blob/f0b8e0a6194f66fa57a1e639c64a892fc59f2305/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/third_qubit_relation/initial.py) is retained. Two corrected author runs and a separate fresh copy retrieved from the frozen commit matched the [486-byte replay](https://github.com/proteinfoldingengine/WetLabEngine/blob/f0b8e0a6194f66fa57a1e639c64a892fc59f2305/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/third_qubit_relation/REPLAY.txt), SHA-256 `a2d93c97fdf64cefa2fa47019a09db02405cfb6dd55cbaa144cf8c707a02c778`. Run `python exact.py && python stress.py` with Python 3.12.16, SymPy 1.14.0 and NumPy 2.3.5. The numerical suite contains 384 cases total with seed 20261227 and absolute tolerance 10⁻¹⁰. Finite checks do not replace the proof.

## What follows

At perfect AB distance, neither state has any dependence on C. The positive example starts from a different, correlated input in the same orbit, with r=3/5. Then (1+2r)/3=11/15 and 2√(1−r²)/3=8/15. In the witness both AB density matrices stay fixed. Their trace distance remains 11/15 while both other pairs have trace distance 8/15 and every single-qubit distance is zero. This is a comparison with a possible output. The phase choices are supplied and identity remains admissible. No operation, time, measurement or change is deduced.

The lower bound on selected outputs assumes covariance of a single contrast under local unitaries. With the independent AC observable present the rank counts real paired Pauli directions, within that test alone. A fixed rank-one Z_A Z_C also admits swapping A with C if one supplies a matching frame. Dropping the covariance requirement therefore changes the result. No physical or adoption status is changed by the review.
