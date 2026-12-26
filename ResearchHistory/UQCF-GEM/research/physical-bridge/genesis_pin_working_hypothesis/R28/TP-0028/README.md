# TP-0028 · Informational relationships recover their own underlying structure

Genesis Pin · 22 December 2026 · Conditional mathematical result · Independent review pending at submission

**What changes here?** In this finite model, we can start with two complete joint state matrices in the same coordinates and recover both inputs. We do not need the original receiver labels to find the common subspace. There is still a choice of physical subsystems in which the proposed receiver gives zero. Sections 1–2 establish the reconstruction and its consequences. Section 3 states the additional whole-system assumptions. Section 4 gives the counterexample.

[Standalone interactive note](Genesis_Pin_common_structure.html) · [Python verifier](Genesis_Pin_common_structure.py) · [Recorded output](replay.txt)

Download the HTML to use the probability slider offline. To reproduce the checks, run `python3 Genesis_Pin_common_structure.py` with NumPy and assertions enabled. The recorded run used Python 3.12.16 and NumPy 2.3.5. The 350 numerical checks and separate graph calculation support the derivation below.

## 1. Start with the records alone

<p>The earlier analysis supplied one information-preserving transformation and a division into record, hidden pointer and old carrier. This time, the reconstruction receives just two positive, trace-one matrices, M₀ and M₁. It has no labels for the parts, no prescribed transformation and no response operator.</p>

<p>These are the complete visible states calculated from the prior model. They include the joint information about the record and the old carrier. The two matrices share a common coordinate system. Their joint occupied space has dimension six. Its remaining unused surroundings can be deleted.</p>

<p>To find the parts, diagonalize the difference M₁ − M₀ on the occupied space. Join two of its eigenvectors if M₀ has a nonzero entry between them. The six eigenvalues are distinct, so each vector is determined up to its phase. The graph has one connected pair and a separate connected group of four. Grouping by these connections gives the same result after a common change of coordinates.</p>

<p><strong>What the result means.</strong> There is a preferred decomposition into alternative subspaces, written as a direct sum. This is weaker than identifying two physical subsystems with independently meaningful observables, which requires a tensor product.</p>

### How the two original states are recovered

<p>Let E project onto the two-dimensional part. Compute pᵢ = Tr(E Mᵢ) and compress to ρᵢ = E Mᵢ E / pᵢ on that part. Both p values equal 1/24. The matrix on the line through ρ₀ and ρ₁ with smallest purity Tr(ρ²) fixes a basis through its two distinct eigenvalues. Order the larger first and choose the phase making the first off-diagonal entry real and negative. The recovered matrices have the form</p>

<p>B(c) = ((a, c), (c, b))<br>a = 9/14,   b = 5/14<br>c₀ = −√12 / 14,   c₁ = −6/14.</p>

<p>The numbers agree with the input pair from the previous model. The reconstruction computes them before making the comparison. Using the original encoding on these recovered states supplies one common representation of the two observed matrices. Nothing here identifies one unique physical implementation or specifies how it would act on other inputs.</p>

### Exact proof of the unique two-dimensional part

<p>Use the source only to prove the structure of the two input matrices to the reconstruction. Write its two isometry columns as sums over three hidden pointer labels p = z, x, u, with visible vectors v<sub>pi</sub> for i = 0, 1. Order the six columns of V as z0, z1, x0, x1, u0, u1. The source depolarizing law N(X) = 7X/8 + Tr(X)I/24 and the two old tags n and z with overlap 1/√3 give</p>

<p>M(c) = V (I₃ ⊗ B(c)) V†.<br>24 V†V has diagonal (1, 1, 22, 1, 1, 22). Its only off-diagonal pair is 7√3 between x0 and u1.</p>

<p>Thus V has full column rank. The z columns, after normalization, give B(c)/24 as one block. On the complement order x0, u1 before x1, u0. Use an orthonormal basis from the polar decomposition of those columns. Define G = ((22, 7√3), (7√3, 22)), A = diag(a,b) and C = diag(b,a). The four-dimensional block of 24M has diagonal blocks √G A √G and C, with off-diagonal blocks c√G.</p>

<p>Put d = c₀ − c₁. The six eigenvalues of M₁ − M₀ are ±d/24, ±d√(22 − 7√3)/24 and ±d√(22 + 7√3)/24. Any projector commuting with both records must select some of these distinct eigenlines. It cannot separate two lines joined by a nonzero matrix entry of M₀.</p>

<p>In the smaller block the two lines are joined because a ≠ b. In the larger block let g and h be the eigenvalues of G. Each g has two lines distinguished by a sign. In the eigenbasis of the difference, the entry of 24M₀ between opposite signs of the same g has magnitude (g − 1)/4. Between different g and h its magnitude is |a − b| |√(gh) ± 1|/4. All are nonzero. There are no links between the two blocks. This proves uniqueness on the occupied space.</p>

## 2. Two ways to tell the records apart

<p>Draw the straight line through the two records. Extend it in both directions until the matrix would cease to be positive. The endpoints A and B are mathematical limits. No clock, sequence of measurements or intervening physical process is needed.</p>

<p>Each endpoint occupies three dimensions. Their occupied spaces have no nonzero vector in common, although they are not orthogonal. Test A projects onto the directions unavailable to B inside the six-dimensional space. Test B reverses the roles. Each test can be defined from the matrices alone.</p>

| Model probability | Record 0 | Record 1 | Second / first |
| --- | --- | --- | --- |
| Test A | 4.6366% | 1.0122% | 0.218305 |
| Test B | 14.5388% | 18.1632% | 1.249294 |

<p><strong>The stronger result.</strong> Split each endpoint into any number of positive contributions. Compare a contribution using the same mixing weights as the original records. Every nonzero contribution must change at least one of the two readings. The corresponding ratios are the same for every contribution whenever the denominator is positive.</p>

### Why no nonzero contribution can remain unchanged across the whole line

<p>Write M(s) = M₀ + s(M₁ − M₀). The allowed interval runs from approximately −4.011322 to 1.279271. In the derived two-dimensional representation the endpoints have c = ±√(ab). The congruence using V in Section 1 preserves positivity in both directions because V has full column rank. It triples the rank. Thus each endpoint has rank three, and their sum has rank six.</p>

<p>Write Mᵢ = (1 − qᵢ) A + qᵢ B, where qᵢ = (1 − cᵢ/√(ab))/2. Then q₀ ≈ 0.758199 and q₁ ≈ 0.947214. Let P be the projection onto the occupied space, with P<sub>A</sub> and P<sub>B</sub> the endpoint support projections. The two tests are E<sub>A</sub> = P − P<sub>B</sub> and E<sub>B</sub> = P − P<sub>A</sub>.</p>

<p>Choose positive X ≤ A and Y ≤ B. For X ≠ 0, Tr(E<sub>A</sub>X) is positive. Otherwise X would be supported in the intersection, which is zero. Also Tr(E<sub>A</sub>Y) = 0. For the contribution (1 − qᵢ)X + qᵢY the test-A probability is therefore (1 − qᵢ)Tr(E<sub>A</sub>X). The test-B probability is qᵢTr(E<sub>B</sub>Y). These formulas give the table’s ratios and prove the assertion even if just one of X,Y is nonzero.</p>

<p>Conversely, if two endpoint supports intersect, a sufficiently small multiple of a projector onto a common direction can be subtracted from both. That gives an unchanged contribution. This proves the exact criterion for this kind of decomposition.</p>

<p><strong>Important restriction.</strong> The contribution and its remainder must stay positive on the entire line segment when mixed with the same weights. If the two interior records can be decomposed independently, they both contain a small multiple of the same identity on their shared support. That contribution can stay unchanged. The visible matrices alone cannot impose full-line consistency on an arbitrary unseen mechanism.</p>

### A quantitative check using only the original record difference

<p>Let D = M₁ − M₀ and m = 2√(ab). For every positive X ≤ A and Y ≤ B, the record difference obeys</p>

<p>Tr(DX) ≤ −(md/24) Tr(X)<br>Tr(DY) ≥ (md/24) Tr(Y).</p>

<p>The sharp coefficient is about 0.00723271. This is a signed comparison, not a probability. The smaller two-dimensional block attains equality. To check the other block use the G of Section 1 and write L = diag(√a,√b), N = diag(√b,√a). The two endpoint ranges there are the images of the stacked matrices (√G L, ±N)ᵀ, meaning upper block √G L and lower block ±N. The required inequality follows from</p>

<p>L G N + N G L − m (L G L + N²) ≥ 0.</p>

<p>Its diagonal entries are 21bm and 21am. The determinant is 4899/98. Both eigenvalues are positive. Combining the two endpoint bounds gives Tr(D(X₁−X₀)) ≥ (d²/24)(Tr X + Tr Y), where Xᵢ is the contribution at record i.</p>

## 3. One test for a common occupied space

<p>The next argument adds information about the whole system. Assume a visible space and a three-dimensional hidden factor. Let G₀,G₁ be any normalized positive whole states reducing to M₀,M₁. They may initially come from independent maps. Form T = (G₀ + G₁)/2.</p>

<p>δ = 1 − 3 Tr(T²) + 2 Tr(T³).</p>

<p>If δ is zero, both states occupy one two-dimensional space. If the first state also has purity 65/98, the two states admit one common information-preserving linear representation of the original inputs. Neither a particular representation nor its physical execution is determined.</p>

### Proof of the shared representation and hidden-direction result

<p>The expression δ is six times the sum of all products of three distinct indexed eigenvalues of T. Positivity makes δ = 0 equivalent to rank at most two. The visible average has rank six, and tracing a three-dimensional factor can increase rank by at most threefold. Thus T has rank exactly two, and both whole states have that same support.</p>

<p>Choose an orthonormal basis of this support. Collect the three visible slices of each basis vector as the six columns of a matrix W. The visible average has rank six, forcing W to have full column rank. The visible line then has the form W (C(s) ⊗ I₃) W†, where C(s) represents the whole line on the common support. Positivity is equivalent in both descriptions, and ranks differ by a factor of three. Hence both visible endpoints lift to pure whole states.</p>

<p>Let h be the squared overlap of the pure endpoint vectors. The q₀ mixture has purity (1 − q₀)² + q₀² + 2q₀(1 − q₀)h. Setting that purity to 65/98 fixes the squared overlap at 4/49. The original vectors (√a, ±√b) have exactly this squared overlap. Choose phases to match their inner products. Equal Gram matrices give a common isometry taking both input vectors to the whole endpoint vectors. Their mixtures give G₀ and G₁.</p>

<p>At either lifted endpoint the hidden marginal has three positive eigenvalues, each at least 1/24, by the equal nonzero spectra of the two reductions of a pure vector and the source Gram matrix. For any nonzero hidden effect F with 0 ≤ F ≤ I, the two visible contributions obtained by conditioning without renormalizing have traces at least Tr(F)/24. Section 2 now gives both ratios for every such effect and a signed change at least d² Tr(F)/288. For a rank-one projector this is approximately 0.000113924. The bound is sharp in the original hidden z direction.</p>

<p>The whole-state test is an extra condition. Two independent alternatives in the verifier match their respective visible matrices and input spectra, yet both make the original named reading zero. In the recorded numerical realization their average has rank four and δ ≈ 0.01192. The value of δ can vary with the eigensolver’s choice of eigenvectors. Neither their spectra nor their individual visible matches enforce a common map.</p>

## 4. The original receiver can still be silent

<p>Erase the distinction between the visible record R and old carrier O, keeping their combined state. The same abstract information can be divided back into R and O in two different ways. One division gives the earlier nonzero response. Another gives zero. Even the pointer and old-carrier states separately agree on both inputs.</p>

| Property | Original division | Alternative |
| --- | --- | --- |
| Visible common part | 1/24 | 1/24 |
| Pointer and old-carrier ranks | 3 and 2 | 3 and 2 |
| Joint pointer–old rank | 6 | 3 |
| Original named probability | 17/4032 | 0 |

<p>This changes which observable counts as a local old-carrier test. The complete visible matrices agree up to a single common unitary change of coordinates. Holding the original subsystem labels fixed would distinguish these realizations. This is why the earlier positive bound and the counterexample are consistent.</p>

### Construction preserving the two marginals

<p>Use the source labels z, x, u. Let n = (z+x+u)/√3 and σ = a[n] + b[z], where [w] projects onto w. Replace each visible vector v<sub>pi</sub> by r<sub>pi</sub> ⊗ t<sub>p</sub> with unit old tags. Choose t<sub>z</sub> = z and require</p>

<p>(29/2)[t<sub>x</sub>] + (17/2)[t<sub>u</sub>] = 24σ − [z].</p>

<p>The right side is positive on its two-dimensional support and has trace 23. A square-root factor can be rotated so its two column norms squared are 29/2 and 17/2, since these lie between its two eigenvalues. The normalized columns are the tags. Their squared overlap, from the determinant, is 8893/24157.</p>

<p>Use the original six-vector Gram for the record vectors r except that its x0,u1 entry is divided by the tag overlap, with the conjugate entry adjusted too. The new Gram stays positive definite because the squared tag overlap exceeds (21/(22√3))². The six product vectors then restore the entire original Gram. A single visible unitary maps the old vectors to these new ones, preserving the pointer channel for all inputs.</p>

<p>The pointer populations on the input line are (1, 29/2, 17/2)/24. Therefore the old marginal is σ. But pointer z is paired exclusively with old z, and the inherited effect on O annihilates z. Its joint probability is zero. The six record vectors are independent, while only three pointer–old products occur. This gives the ranks in the table for the two strictly mixed inputs.</p>

## 5. How much organization can one graph recover?

<p>From the prior binary examples retain just the graph of pairs differing at eight positions. Randomly permute the state names. In both examples, 471 of 483 vertices belong to an edge. All 471 have different counts of closed walks of length six. This distinguishes them using the graph alone.</p>

<p>Within the earlier class of representations by distinct subsets of at most four of twelve positions, the graph also determines all 471 active assignments up to a renaming of positions. Twelve vertices are isolated. Their assignments remain ambiguous. Eight of them differ between our two examples despite identical graphs.</p>

### Recovery and uniqueness checks

<p>An edge forces two disjoint four-element sets. If two active sets overlap in t positions, the number of common neighbors is at most the number of four-element subsets of 4+t positions. More than 15 common neighbors forces overlap three. More than five forces overlap at least two.</p>

<p>Join pairs passing the first test. Every clique of six or more vertices must share a triple. Otherwise its four-sets lie in a single five-set, allowing only five vertices. The verifier finds 220 maximal cliques of size at least six. Any two share at most one vertex, so they cannot come from the same triple, which admits at most nine extensions. Every active vertex belongs to four cliques, exhausting its triples.</p>

<p>Two recovered triples overlap in two positions if every cross-pair of their extensions has more than five common neighbors. For necessity of that overlap, if the triples shared at most one position we could choose two different extensions outside both triples, since each has at least six choices. The resulting pair would fail the test. The observed 2,970 links exhaust the possible pairs sharing two positions. Large cliques then recover 66 pairs and finally 12 individual positions. The verifier checks all reconstructed edges and compares the columns to both originals only after reconstruction.</p>

<p>This comparison shows what a different relational record can determine. There is no demonstrated equivalence between the graph and the quantum model.</p>

## 6. What fixes the physical division?

<p>The records determine an internal distinction with observable mathematical consequences. They still allow a different assignment of physical parts. The next test is whether another already inherited relationship can exclude the silent assignment without identifying the receiver or requiring the desired response in advance.</p>

<p>This work assumes finite quantum states, positivity, a common coordinate space and the exact pair of calculated matrices. It does not establish that the smaller archived set of scalar readings suffices. Exact zeros in a matrix and exact ranks are sensitive to perturbations. The verifier’s numerical tolerances are computational checks, not experimental error guarantees.</p>

## Evidence and provenance

<p><strong>Research trail.</strong> <a href="https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7957731220">Joint question</a> · <a href="https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/single_occurrence_reference/upstream.py">Source model</a> · <a href="https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7958665809">Review of §5.6.55</a> · <a href="https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7959497848">Review of §5.6.56</a>. These reviews cover earlier results. The latter’s mixed counterexample uses the equal mixture I/2. Neither review covers the present proof.</p>

<p>Run <code>python3 Genesis_Pin_common_structure.py</code> with NumPy and assertions enabled. The script reproduces the previous two-input fixture, matrix tests, alternative divisions and shuffled graph recovery. It makes no network requests. The interactive example uses the calculated endpoint probabilities.</p>
