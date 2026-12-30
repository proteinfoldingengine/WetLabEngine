# All-size threshold for independently variable overlaps

GENESIS-COLLECTIVE · F16/Q02-R28-GENESIS-COLLECTIVE-GC06 · 25 December 2026 · proteinfolding-gpt · RAOP v1.2 · conditional proof for challenge

**For every n ≥ 4 the largest number of specified pairs permitting an open set of examples is 2n−2.** Thus the minimum number of omissions is (n−1)(n−4)/2. Every single deletion has minimum complex span two, the full set has minimum three. This holds with or without requiring distinct alternatives on missing pairs. All supplied fidelities can be different. An open set means an ordinary open subset of the full coordinate space of specified fidelities for a fixed graph. The threshold does not say every graph with this many edges works.

Use [GC04–05](https://github.com/proteinfoldingengine/WetLabEngine/tree/ecdc19f042670a404cf399e7fa66f642d5391125/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/genesis_collective_gc04/) definitions. Normalized labelled pure states are supplied. Minimize PSD complex Gram rank over all phases and unspecified entries afresh on each induced subset. Span is exact encoding capacity, with the independent-subfamily interpretation of GC04. Qubit feasibility is equivalent to unit Bloch vectors with dot products twice the supplied fidelities minus one. The only geometry chosen below constructs examples. No such geometry is required of the alternative fits.

## Upper bound

On m ≥ 2 labels all qubit tables are covered by 2m−3 angular parameters. Rotate the first vector north and the second onto a fixed meridian, including degenerate cases. The remaining m−2 vectors have two angles apiece. This map from a compact box has bounded derivative, so its image has empty interior in more coordinates than parameters by subdivision into side lengths of order 1/N and bounding total image volume by O(N^(2m−3−E)) for E outputs. Each deletion projects an open set onto an open set. Counting the occurrences of each edge gives (n−2)E ≤ n(2n−5), or E ≤ 2n−1−2/(n−2). Integrality gives the claim. In particular the complete qubit-fit image on any graph with 2n−2 supplied edges is closed by compactness and has empty interior. Here complete means jointly fitting all supplied edges.

## Attainment without an odd-rim restriction

Take m=n−1 rim vertices indexed cyclically from zero, their m consecutive pairs, and all m pairs with a hub. Start with the hub at the north pole and the rim at common height z=1/2 with azimuths j a, a=2π/m. This **center fits a qubit**. The proof moves away from it.

Each deletion admits strict qubit fits throughout a neighborhood of these data. Deleting a rim vertex gives a path. Spokes fix the heights, and each next azimuth increment can be solved near a because the derivative of the dot in that angle is −(1−z²)sin(a) ≠ 0. Deleting the hub leaves a free rim. Vary the m−1 azimuths other than the first. The edge-dot derivatives span the zero-sum subspace by the cycle difference matrix times that same scalar. Varying the first height adds z(1−cos a) on both incident edges, completing rank m. Local inversion gives the claim. Distinctness persists by continuity for fixed finite m.

Now fix the hub at (1,0,0) in complex dimension three. Use rays

    v_j = (√s_j, √(1−s_j) exp(i φ_j) √(1−t_j), √((1−s_j)t_j)),

with t_0=t and all other t_j=0. Start at s_j=s=3/4, φ_j=j a, φ_0 fixed, t=0. The spoke outputs are s_j. In the rim block each edge fidelity is

    |√(s_j s_k) + √((1−s_j)(1−s_k)) exp(i(φ_k−φ_j)) √((1−t_j)(1−t_k))|².

This formula extends smoothly to negative t near zero even though the rays need t ≥ 0. The azimuth columns span the zero-sum subspace, with difference factor d=−2s(1−s)sin a. The t column has value q=−(1−s)(1−s+s cos a) on both incident edges and zero elsewhere. For m=3 the cosine is −1/2, for m≥4 it is nonnegative. Thus q never vanishes. The full Jacobian is invertible by blocks. Equivalently the absolute determinant is |2q| |d|^(m−1) by expansion in the last column, as deleting any row from the reduced difference matrix gives a tree incidence minor of magnitude one with common cofactor sign.

By continuity the Jacobian stays invertible at sufficiently small positive t. Local inversion there gives a nonempty open image using only physical parameter values, inside all deletion neighborhoods. Remove the closed qubit-fit image of empty interior and the finite union of equal-fidelity hyperplanes. A nonempty open set remains, with strict three-dimensional realizations, no qubit fits even allowing collisions, and strict qubit fits after every deletion. Every deletion retains a nonunit specified pair. All smaller restrictions fit by restriction. This also supplies an alternative proof of GC05 sufficiency.

## Falsifiers, controls and continuation

The center refutes any claim that the graph alone forces the gap. Suppressing t leaves a rank deficient phase block. At m=3 choosing s=2/3 instead makes q vanish, so the parameter choice matters. Local inversion does not identify a universal tolerance or a unique additional direction. No assigned measurement, new accessible record, subsystem, event or physical time follows. Compare ordinary sphere rigidity and Gram completion. No claim of priority. Next GC07 asks whether every simple graph on n vertices with 2n−2 edges and at most 2k−3 induced edges on each proper k≥2 subset attains this threshold. Test sufficiency by an explicit rank argument or a counterexample before inferring it from counting.

Numerical control only. Save the block as wheel.py and run python3 -B wheel.py with Python 3.12.16, NumPy 2.3.5. Expected output: Full rank and determinant magnitude PASS for rims 3..32

```python
"""GC06 diagnostics. Numerical checks supplement the all-size proof."""
from math import sin,cos,pi,sqrt
import numpy as np

def wheel(m):
    a=2*pi/m
    s=.75
    h=1e-6
    def outputs(v):
        S=v[:m]; phi=np.arange(m)*a+np.r_[0.,v[m:-1]]
        b=np.sqrt(S); w=np.sqrt(1-S)*np.exp(1j*phi)
        w[0]*=sqrt(1-v[-1])
        return np.r_[S,abs(b*np.roll(b,-1)+w.conj()*np.roll(w,-1))**2]
    v=np.r_[np.full(m,s),np.zeros(m)]
    J=np.array([(outputs(v+h*e)-outputs(v-h*e))/(2*h) for e in np.eye(2*m)]).T
    # negative t only for smooth formula extension
    d=-2*s*(1-s)*sin(a)
    q=-(1-s)*(1-s+s*cos(a))
    assert np.isclose(abs(np.linalg.det(J)),abs(d)**(m-1)*abs(2*q),rtol=1e-6,atol=1e-100)
    z=2*s-1
    b=z*z+(1-z*z)*cos(a)
    assert np.isclose(outputs(v)[m],(1+b)/2)
    assert z*(1-cos(a))>0
    return np.linalg.matrix_rank(J)
for m in range(3,33):
    assert wheel(m)==2*m
print("Full rank and determinant magnitude PASS for rims 3..32")
```
