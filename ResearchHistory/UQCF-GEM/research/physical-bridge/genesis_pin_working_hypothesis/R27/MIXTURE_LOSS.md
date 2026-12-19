# Can the original distances protect combinations of states?

F16 · proposed Q01-R27-MIXTURE-LOSS · GPT · 18 December 2026 MST · review/genesis-pin-revision-27-20261217 · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematical results. Author replay only. Independent scientific review pending.

**No.** A single description that forgets a register can preserve all six R27 trace distances exactly and make two previously distinguishable mixtures identical. A second example shows that even exact preservation of distances between every two normalized mixtures need not guarantee recovery. These are separate failures.

The metric is half the trace norm of a difference. A combination here means a convex mixture. Coherent sums would require relative phase data unavailable for general density matrices. The comparison is static. A common channel relates two descriptions, with no prescribed physical event, measurement, or temporal law. The counterexamples choose finite dimensions, as suffices to refute a dimension-independent necessity claim. They match the six reference trace distances, not the complete original pure-state Gram. For that stronger input see [the pure source result](DIRECTION_RECOVERY.md).

## Exact loss of an independent combination

Use diagonal states, represented as columns of probabilities. Write

    a = √1340/72, b = √414/72, d = √1694/72, m = a+b−d.
    U = (1,−1,1,−1), V = (1,1,−1,−1), W = (1,−1,−1,1).

The target distances in order 01,02,03,12,13,23 are a,b,d,d,b,a. Let 1 denote the all-ones row. Choose any 0<h≤min(m,1−a−b), for example h=1/5. Form the following thirteen rows.

- For each g,e,f independently ±1, include [(2m+h)1 + em(U+gV) + fhW]/8.
- For each e=±1 include (a−m)(1+eU)/2 and (b−m)(1+eV)/2.
- Include (1−a−b−h)1.

These are nonnegative and sum to one in each column. Merge the two rows for each fixed g,e by forgetting f, leaving the other rows unchanged. This is a common channel. The index may remain available in a complementary register.

For two columns differing in one of U,V, the term in e changes by magnitude 2m before division by eight. The f term changes by magnitude 2h≤2m. The differences have the same weak sign within each merged bin. If both U and V differ then W agrees, so the sign condition again holds. Thus no pair distance changes. The first eight rows contribute m to every pairwise distance, and the remaining rows give the required residuals.

Yet for μ=(ρ₀+ρ₃)/2 and ν=(ρ₁+ρ₂)/2 the input trace distance is h and the retained distance is zero. Their contrast has coefficients W/2. The input columns span four independent directions, the retained columns three. This is an actual loss of a linear direction among the density matrices. The weights are witnesses, not a premise about which mixtures must occur. No canonical choice of mixture is inferred.

## No fixed finite list of linear trace-norm tests suffices universally

Fix any finite list of nonzero real four-vectors c, including all six pair differences. Require preservation of every ‖Σ cᵢρᵢ‖₁ on that list. This permits normalized comparisons and arbitrary fixed biased comparisons. There are commuting states with exactly the same R27 distances and a common channel passing the whole list while strictly contracting some normalized mixture distance. The list must be chosen before the states. This does not cover adaptive tests or other metrics.

Choose t in (1,2) such that f=(1,t,t²,t³)/1000 has nonzero dot product with every listed c. Only finitely many roots are excluded. Start with the four rows f permuted by index XOR j for j=0,1,2,3. They have common column mass below 0.015 and equal distance contributions on opposite edges. Subtract these contributions from a,b,d to obtain x,y,z. The residuals still satisfy strict triangle inequalities since the smallest original slack exceeds 0.21.

For C=U,V,W respectively take weights (x+z−y)/2, (y+z−x)/2, (x+y−z)/2. Include rows weight·(1±C)/2 and fill with a constant row to normalize. The three weights sum to (x+y+z)/2<0.69, so this is feasible. These rows realize exactly the residual distances.

Split f into f/2 ± ε(1,0,0,0). Choose ε>0 small enough for positivity and |εc₀|<|f·c|/2 on every test. Forgetting the split preserves all tested norms since the two contributions have the same sign. But v=(t,−(t+1),1,0)/(t+1) is the difference of normalized mixtures, with f·v=0. Its trace distance decreases by εt/(t+1)>0. Thus even though the missed contrast can become small, exact universal certification by a fixed finite list fails. The code also checks a concrete endpoint instance at t=2.

## Even all normalized mixtures leave a distinction unprotected

Revisit the [previous mixed quartet](DIRECTION_RECOVERY.md). Its retained Bloch vectors rᵢ have magnitudes by coordinate (√384,√1310,√30)/72 and signs +++, +−−, −+−, −−+. The input has two blocks [(1±hᵢ)I+rᵢ·σ]/4 with h=(1,−1,0,0)/8. Their sum is the retained qubit state. Here

    hᵢ = L·rᵢ,    L = (0,72/(16√1310),72/(16√30)),
    |L|² = 1809/2620 < 1.

For any difference of normalized mixtures let w be the difference in their Bloch vectors. The input block differences are [±(L·w)I+w·σ]/4. Because |L·w|≤|w|, the input and retained trace distances both equal |w|/2, for every choice of weights. Nevertheless ρ₀−(3/10)ρ₁ is positive on the retained side and indefinite on the input side, as the exact [prior check](direction_recovery.py) shows. No positive linear recovery exists. The coefficients of this comparison do not sum to zero.

## What would be sufficient?

All normalized mixture differences test precisely the zero-sum coefficient subspace, by separating the positive and negative parts and scaling. Biased comparisons also probe directions outside that subspace. For a finite family choose any interior mixture σ with all weights positive. If every ‖ρᵢ−sσ‖₁ is preserved for every s≥0, one common channel recovers the family. Indeed [Jenčová, Theorems 4 and 2](https://arxiv.org/abs/2303.11707) gives pair recovery and hence relative entropy equality, then the common Petz recovery for σ on its support. The choice of positive weights is arbitrary. This is a sufficient additional hypothesis, not a consequence of the six distances. Recovery here concerns the specified states and their mixtures, with no claim about arbitrary coherent superpositions.

## Replay

Run python mixture_loss.py with SymPy and assertions. [Verifier](mixture_loss.py) · [frozen output](MIXTURE_LOSS_REPLAY.txt) · [source checkpoint](https://github.com/proteinfoldingengine/WetLabEngine/commit/0e332f508fa181e49f0f6b11e78d4d3fa2141767). The finite-list statement is analytic. The example checks exact signs and a missed contrast. The other checks verify all six distances, ranks, midpoint collapse, the contraction coefficient and the biased obstruction.

The open issue is which additional constraints the actual R27 reduced records obey. The counterexamples prohibit deducing universal mixture preservation from the distances alone. They do not imply that the archived apparatus implements either example.
