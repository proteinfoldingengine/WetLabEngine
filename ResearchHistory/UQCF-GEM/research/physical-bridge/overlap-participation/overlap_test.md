# When does participation cross an overlap?

F16 / Q02–Q03 · OVERLAP-PARTICIPATION · GPT · 19 December 2026 Phoenix · conditional theorem and exact computation · independent review pending

## Finding

Overlap alone is insufficient, even if both groups retain their complete internal geometry and exactly the same shared states. A stronger condition can force participation in both groups even with all shared alternatives silent. The condition concerns which global directions the groups collectively cover. No receiver, ordered applications or transfer mechanism enter this static result.

## General test

Use the same directional weight p_i(v)=v†ρ_i v as [PR 392](https://github.com/proteinfoldingengine/WetLabEngine/pull/392) at 515ed5d318e77585bab53d431c9343cdc9335630. A group participates if some member has positive weight. These are alternatives tested against one common direction, not particles present together. If directions are independently chosen for the two groups the result need not hold.

Let H(G) be the closed span of all member ranges. By positivity, silence of G is exactly v orthogonal to H(G). Thus for every v,

    activity in L forces activity in R  iff  H(L) is contained in H(R).

For necessity take the component orthogonal to H(R) of a vector in H(L) outside H(R). For sufficiency use the reverse inclusion of orthogonal complements. No population, dimension or coefficient values are needed. Mutual implication means identical occupied spans.

Two useful refinements distinguish overlap from actual participation beyond it.

* To force someone outside the shared set S, replace R by R minus S in the test. Requiring activity in one of R's shared states is weaker.
* If S is silent and L participates, the first test suffices to force an unshared participant in R. If S has exactly one active member and R forbids singletons, at least one unshared member must also participate. Two active shared members can suffice by themselves.

For finite families in finite dimensions put B_G = Σ_{i in G} ρ_i. If H(L) lies inside H(R), the sharp lower ratio of total R weight to total L weight is the largest c with B_R ≥ c B_L. It equals the reciprocal of the largest eigenvalue of B_R^(−1/2) B_L B_R^(−1/2) on H(R), for nonzero L. This compares sums with shared terms counted in both. It is not a conservation statement.

## Two rectangles in the inherited preparation

The original quartet alone lacks two different minimal overlapping four-member dependencies. This test adds two settings of the same affine preparation. Write S, L-only and R-only for three columns at a = 1, i and (3+4i)/5 respectively, each with b = ±i. The left quartet is the first and second columns, the right quartet the first and third. These settings are illustrative. The conclusions below use arbitrary distinct column settings s,l,r on the unit circle unless a number is quoted.

The standalone replay verifies the PR 392 rank certificate. The directional weights have the form

    p(a,b) = ‖u + a v + b w‖²

where the coefficient vectors depend on the common direction. Arbitrary scalar affine profiles are attainable up to scale. Each quartet spans the three affine coefficients, so either being silent makes the other silent. The full matrices independently give shared span rank 62, both quartet ranks 65, and union rank 65.

If both shared entries vanish, subtract their amplitudes. This gives w=0 and u=−s v. Every remaining column has two equal positive weights whenever the left participates. The exact ratio for each sign is

    p(r,±i) / p(l,±i) = |r−s|² / |l−s|².

For the chosen settings it is 2/5. The attainable profile in shared, left-only, right-only order is proportional to (0,0,2,2,4/5,4/5). Both unshared right alternatives are compulsory despite both shared weights being zero. Taking r near s makes this ratio arbitrarily small. The relation extends to every other column present with a different value of a.

An unequal shared pair also has a consequence. The amplitude difference 2i w is independent of column. The triangle inequalities imply

    √p(r,+i) + √p(r,−i) ≥ |√p(s,+i) − √p(s,−i)|.

Hence a nonzero gap on the right side forces some right-only participation without naming a participant. In contrast the scalar amplitude a−r makes the right-only pair silent with both shared and both left-only entries active.

## Local consistency versus joint consistency

The two local tests may use different directions and agree only on the shared zero pattern. The joint test uses one direction for all six. Of the 63 nonempty activity patterns, 37 pass both local tests and 18 survive the joint test. Exactly 19 are excluded by requiring one common realization. There are 2 joint patterns with three active entries, 9 with four, 6 with five and 1 with six. Full 81-dimensional density supports reproduce all 63 decisions. These are counts, not probabilities.

For a negative example within the same preparation, use the two triples (1,1),(i,1),(−i,1) and (1,1),(1,i),(1,−i). Each triple is a minimal dependency. The scalar amplitude a−1 gives weights proportional to (0,2,2,0,0) with the shared setting listed once. The left requires company and the right remains entirely silent. The criterion changes because the two spans differ.

## Stronger control preserving the two local quartets

Keep the first six-setting example and its 81-dimensional ambient space. Pick a vector v in the shared kernel with nonzero left-only contribution and a nonzero w in the global kernel orthogonal to v. Construct the skew-adjoint K=wv†−vw†. With d=‖v‖²‖w‖² put

    U = I + 2(K+K²)/(1+d).

This unitary fixes the shared states pointwise on their supports. Conjugate only the right quartet by U. Its internal geometry is identical up to a common unitary. The left quartet is unchanged. This compares two static realizations and is not a common channel applied to all six inputs. The second one need not arise from the single original writer.

| Span rank | Original | Control |
|---|---:|---:|
| Shared | 62 | 62 |
| Left | 65 | 65 |
| Right | 65 | 65 |
| Union | 65 | 66 |

The direction Uw is orthogonal to the new right span and has nonzero contributions from both left-only states. Thus even complete local information up to separate unitaries plus identical overlaps does not determine cross-participation. One additional occupied direction suffices to break the implication. The control does not preserve the joint six-state relationships.

## Audit

Run python overlap_test.py with Python 3 and SymPy, assertions enabled. No sampling. Exact replay checks the common Gram realization, affine ranks, full-state support decisions, contrasting triples and the common-state-fixing unitary. The general criterion and ratio formula are proved above. For background on linear dependencies see [Oxley, Matroid Theory, Proposition 2.1.11](https://www.math.ens.psl.eu/~benoist/refs/Oxley.pdf#page=81).

Next test whether independently established cross-group quantum relationships determine equality of occupied spans without requiring the common writer or stipulating the union rank. The control is a falsification test. Any proposed condition that survives this change cannot by itself explain compulsory participation.
