# Degenerate-holonomy carrier succession and the finite geometry budget

**Date:** 2026-12-03 (America/Phoenix)  
**Status:** AUTHOR ANALYTICAL FOLLOW-UP; exact controls pass; independent review pending.  
**Project status:** native bridge **NOT_DERIVED**; physical result **Not claimed**; `scientific_breakthrough=false`.

## Result

The prior exact closure descent converted the minimal qutrit carrier into a classical holonomy record. This note asks whether a completed closure can leave a new active carrier for another geometry-generating cycle.

The answer is conditional and exact:

1. A degenerate holonomy eigenspace can carry the next active matrix factor.
2. This is succession from pre-existing multiplicity, not creation of new quantum capacity.
3. Every exact oriented qutrit-style closure consumes two active dimensions.
4. After `j` nested closures in a `D`-dimensional factor, the exact accessible algebra is
   \[
   M_{D-2j}(\mathbb C)\oplus\mathbb C^{2j}.
   \]
5. A finite factor supports at most `floor((D-1)/2)` such closures. Keeping `n` exact closure records and a fresh qutrit carrier requires `D >= 2n+3`.

## Construction

Let `D=2N+1`. Use a common anchor `e_0`. Cycle `j` uses the fresh pair `e_{2j+1},e_{2j+2}` and the primitive loss normals

\[
n_{j,0}=e_0,\quad
n_{j,1}=\frac{e_0+e_{2j+1}}{\sqrt2},\quad
n_{j,2}=\frac{e_0+e_{2j+1}+e_{2j+2}}{\sqrt3}.
\]

The retained events are `P_{j,a}=I-|n_{j,a}><n_{j,a}|`. Each is globally corank one. Its direct-rotation loop acts as a rotation through `pi/12` on the fresh pair and as identity elsewhere.

The holonomies commute. After `j` closures there are `2j` one-dimensional orientation eigenspaces and one joint eigenvalue-one multiplicity space of dimension `D-2j`. Hence

\[
\{H_0,\ldots,H_{j-1}\}'
\cong M_{D-2j}\oplus\mathbb C^{2j},
\]

with algebra dimension `(D-2j)^2+2j` and center dimension `1+2j`.

The next triad acts entirely in the residual matrix block and commutes with every earlier holonomy. Thus the primitive event law can recur branch-relatively without a supplied tensor-factor environment.

## Exact `D=7` control

The three closure profiles are

| closures | active factor | scalar sectors | algebra dimension | center dimension |
|---:|---:|---:|---:|---:|
| 1 | `M_5` | 2 | 27 | 3 |
| 2 | `M_3` | 4 | 13 | 5 |
| 3 | `M_1` | 6 | 7 | 7 |

Direct matrix calculation gives common-commutant dimensions `27,13,7`. The next-cycle projectors remain sharp global corank-one projectors and commute with prior recorded holonomies.

## State-support boundary

For spectral descent

\[
E_V(\rho)=\sum_\alpha R_\alpha\rho R_\alpha,
\]

every sector weight is conserved:

\[
Tr(R_\alpha E_V(\rho))=Tr(R_\alpha\rho).
\]

Therefore descent cannot populate an empty residual carrier. It only reveals multiplicity that already had state support. The exact control verifies zero residual weight before and after pinching for a state confined to a consumed rotation plane.

For the state uniform on all non-anchor coordinate directions, the `D=7` continuation-sector conditional weights are `2/3, 1/2, 0`, with cumulative weights `2/3, 1/3, 0`. In an all-history reading the continuing factor is one descendant sector; in a single-history reading selecting it still requires the unresolved realization rule.

## Boundary

Exact carrier succession gives a finite geometry budget:

\[
M_D\to M_{D-2}\oplus\mathbb C^2
\to M_{D-4}\oplus\mathbb C^4\to\cdots.
\]

It does not produce indefinite self-renewal. Infinite continuation needs at least one of: algebra growth, record erasure/compression, approximate descent, noncentral quantum provenance, or unbounded initial multiplicity.

The next question is whether compression or approximate descent can recycle active capacity while preserving enough holonomy information for stable recursively extensible geometry.

## Reproduce

```bash
python -m py_compile carrier_succession.py verify_carrier_succession.py test_carrier_succession.py
python -B verify_carrier_succession.py | cmp - carrier_succession_expected.json
pytest -q test_carrier_succession.py
```
