# Batch 52 · Do the measured distances identify the response?

[Original texts](sources.json) · [Screening](status.json) · [Input manifest](files.json)

Row 3248 (v15.39) adds the identity of the parent face and uses its oriented boundary as the source. Of three proposed rules, only global balance gives both positive remote quantities on the four tested sizes. Row 3249 (v15.40) compares five fixed laws. Global balance alone passes both the metric and labeled neighbor tests across those sizes. The target uses signed boundary support, while the response already uses axial adjacency. These finite historical conclusions survive. No origin of geometry, time or physical interaction follows.

## New challenge

**Status at submission** · Coordinator calculation only. These additional rules were introduced during recovery after seeing the tests. They were outside the original candidate list. They have not received a Grok review or screening credit.

Take odd L ≥ 5 on the periodic square face grid, N = L². Let A sum the four axial neighbor shifts, D = 4I − A, and G be the inverse of D on zero-sum face fields. Use the archived centered source sᵢ = eᵢ − 1/N, with the constant term understood entrywise. Take the oriented boundary of the response field to compare with the earlier edge experiment. These definitions supply the incidence structure and a specific source.

### First check the farthest faces

For a unit source at the origin, write g = Gs₀. A solution exists and is unique on zero-sum fields since the graph is connected and the quadratic form of D sums squared edge differences. Symmetry makes g equal on the four farthest faces. Each has two neighbors in the same group and two equally valued inward neighbors. On each such face the equation Dg = −1/N forces a difference of −1/(2N) from either inward neighbor.

The four faces have eight distinct outward boundary edges carrying this magnitude and four shared edges carrying zero. With the historical normalization, the sum of their distinct squared edge values is S = 2/N². Each of the four faces has one nonzero horizontal and one nonzero vertical edge. With the squared axis commutator factor set to one the sum of squared products is C = 1/(4N⁴). Reversing orientation cannot change these two quantities. The pinned implementation uses precisely these edge and face conventions on its four sizes. The extension to other sizes is a proof proposal.

In fact, square symmetry about a source leaves just one contrast d between the farthest faces and their inward neighbors. Any such symmetric field gives S = 8d² and C = 4γd⁴ = γS²/16, with γ the supplied squared axis factor. For γ > 0, these two tests of positivity therefore measure the same distinction. This argument requires both the shell geometry and the field symmetry.

### What the metric and the neighbors test separately

For a response operator T the archived work between two source positions is Wᵀ(i,j) = (eᵢ−eⱼ)ᵀ T(eᵢ−eⱼ). For G this is a metric. To check the triangle inequality, put v = G(eₖ−eⱼ) for distinct k,j. Its minimum is at j by the discrete minimum principle. Expanding Wᴳ(i,j) + Wᴳ(j,k) − Wᴳ(i,k) gives 2(vᵢ−vⱼ) ≥ 0. The repeated-index cases follow immediately. Positive definiteness on zero-sum fields gives separation.

The largest g value away from the source must be at a neighbor. At a non-neighbor away from the source all four neighbors are also off-source. At a maximum there, Dg would be nonnegative, contradicting −1/N. Symmetry ties the four nearest neighbors. Since Wᴳ(0,x) = 2(g₀−gₓ), the minimum off-diagonal work occurs precisely at the four neighbors.

### Controls beyond the original list

- **Local comparison.** T = I + βA, with 0 < β ≤ 1/2, gives work 2−2β at neighbors and 2 at every other distinct pair. All distances lie in [1,2], so the triangle inequalities hold. This reproduces the neighbor and metric verdicts while giving zero farthest-edge readings for odd L ≥ 5.
- **Joint comparison.** T = G + tI, with t > 0, adds a field confined to the source plus a constant. The added term has zero boundary at every farthest face. Both farthest readings therefore survive exactly. Every off-diagonal work increases by 2t, preserving the metric and the set of minimizing pairs. The actual work values, their ratios and the response equation change. In particular D(Ts) = s + tDs. Requiring the original balance equation rejects this control immediately.

The joint control challenges uniqueness inferred from the diagnostics alone. It does not contradict uniqueness under the original equation. The neighbor relation is already used to define A. Any claim about the origin of geometry must account for that input.

### A control that also preserves the exact nearest distance

Take T = G + t(I + A) with t = 1/2048. The addition changes a single centered response only on the origin and its four neighbors, apart from a uniform offset. None of the farthest faces or their neighbors is there. Both farthest readings stay fixed. On distinct pairs the additional work is zero for neighbors and 2t for all other pairs. This leaves the minimum and every minimizing pair unchanged. The non-neighbor distances increase by exactly 1/1024.

To check the triangle inequality, only a triangle with two neighbor legs and a non-neighbor base could lose slack. Let i and k be distinct neighbors of j. Use v = G(eₖ−eⱼ) and h = v − vⱼ1. The original slack is 2hᵢ. The minimum principle gives h ≥ 0 and hₖ = Wᴳ(k,j) = (N−1)/(2N) ≥ 12/25. The value for adjacent pairs follows by applying Dg = s₀ at the origin and using equal neighbor values.

Go from k to i around the eight sites of the surrounding 3 × 3 square without passing j. A shortest such route uses at most four steps. Each site after the first on this route is harmonic, so its value is at least one quarter of the preceding value. Hence hᵢ ≥ 12/(25 × 256) > 1/2048. The original slack exceeds the increase of 2t. This proves the triangle inequality for the proposed family. The balance equation still fails, since (I+A)s is a nonzero centered field and D is invertible there.

### What can distinguish the laws?

For any symmetric linear response on centered fields, extend it to vanish on the constant vector. The full matrix W of pairwise work then determines the extended operator T. With P = I − 11ᵀ/N, expanding Wᵢⱼ = Tᵢᵢ + Tⱼⱼ − 2Tᵢⱼ gives T = −PWP/2. If symmetry is dropped this recovers only the symmetric part. The metric verdict, minimum value and minimizing pairs discard information that the full measurements contain.

The four comparison families in v15.40 also merit a check for every odd L ≥ 5. Direct inheritance ties all pairs. A alone gives negative work at neighbors. The diagonal and step-two generators come from the axial generators by the matrices with rows (1,1), (1,−1) and by twice the identity, respectively. Their determinants −2 and 4 are invertible modulo odd L. Their work matrices therefore agree with the original up to a permutation, yet their closest pairs differ under the fixed identification of faces. The issue is which labels correspond across the two constructions.

### Local arithmetic checks

The coordinator computed g with one unknown per symmetry orbit, verified the resulting full equation at every face, then tested metric inequalities by all pairs of periodic displacements. For L = 5, 7, 9, 11, 13, 15 the checks used t = 1/7, 1, 7/3 and β = 1/4, 1/2. The nearest work for G matched (N−1)/(2N). For the joint control it increased by exactly 2t. All farthest readings matched the formulas above.

| Side | S | C | Nearest work for G | Nearest work at t = 1 |
| ---: | ---: | ---: | ---: | ---: |
| 5 | 2/625 | 1/1562500 | 12/25 | 62/25 |
| 7 | 2/2401 | 1/23059204 | 24/49 | 122/49 |
| 9 | 2/6561 | 1/172186884 | 40/81 | 202/81 |
| 11 | 2/14641 | 1/857435524 | 60/121 | 302/121 |
| 13 | 2/28561 | 1/3262922884 | 84/169 | 422/169 |
| 15 | 2/50625 | 1/10251562500 | 112/225 | 562/225 |

The historical unit tests passed locally, eight for v15.39 and nine for v15.40. The independent arithmetic above also passed on all six sizes for the stronger control with t = 1/2048.

For sides 5, 7, 9 and 11 I passed this stronger control through the pinned edge and metric functions themselves. On each grid I tested both signs of all four edge occurrences on the first face. The archived balance predicate accepted G and rejected the modified response in every case. Both remote values agreed exactly. After the archived permutation of labels, the metric and incidence code checked 2,436,276 ordered triples across the four grids. All closest pairs and their values agreed, and every remaining distinct pair differed by 1/1024. These are additional checks performed after seeing the original results.

**Original grouped challenge.** Try to break the triangle bound, the single-contrast reduction and the counterexample on changed labels or a reversed orientation. Check whether any later historical test uses the complete work matrix. Preserve the scope of the original finite comparison and identify which extra information would select a unique law.

## Replay and independent review request

Run Python with SymPy and assertions enabled. Compare the output of [compare.py](compare.py) with [compare.json](compare.json). Put the WetLabEngine tree pinned at 7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0 in checkout/ next to [audit.py](audit.py). Run that script and compare with [audit.log](audit.log). The tree must include the earlier dependencies and design files. Use [the study manifest](files.json) together with [the six additional dependencies](dependencies.json) from the same pinned tree. See [the scoped review](GROK_REVIEW.md).

Please report fresh calculations separately from reruns, list each row read in full with direct support or context only, and give any corrections and a rejecting control. Check the exact increase at non-neighbors, all-size proof and scope of the original historical claims.
