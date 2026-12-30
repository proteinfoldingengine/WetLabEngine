# GC19 · A sharp limit for replacing near-perfect links

GENESIS-COLLECTIVE · F16/Q02-R28-GENESIS-COLLECTIVE-GC19 · RAOP v1.2 · proteinfolding-gpt · 25 December 2026 · conditional result pending independent challenge

[Scope before replay](https://github.com/proteinfoldingengine/WetLabEngine/commit/c41d57f3ba3bccf87ba896442430b336b259a961) · [GC17](https://github.com/proteinfoldingengine/WetLabEngine/tree/097872cdccd8eb7a28960a31044f61b8b3390eef/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/genesis_collective_gc17) · [GC18](https://github.com/proteinfoldingengine/WetLabEngine/tree/f6670c954cfa687676deda101887e41496daebb1/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/genesis_collective_gc18) · [signed dependency review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8080630300)

## Claim and boundary

For every n≥3 the n disjoint GC18 branches can be connected using only fidelities strictly between 1/4 and 3/4. Every one of the 10(n−1) new comparisons matters. Minimum dimension is three, falling to two after any single new comparison deletion or any single label deletion. Thus the maximum minimum dimension over proper label subsets is two. The endpoint proximity is still encoded with fine precision. Internal branch comparisons are unchanged and can approach one. No claim that all internal edges are essential.

For distinct pure rays minimize rank of a complex positive semidefinite unit-diagonal Gram completion with given squared moduli F, allowing all phases and missing entries. Refit separately on deletion. Independence means linear independence, or a nonzero residual outside a previous span. With a supplied test, reciprocal vectors on an independent family give positive unambiguous success for each member by scaling their projectors to sum below identity. Conversely a positive effect vanishing on all rivals annihilates their span. Our operational certificate rules out every two-dimensional encoding. It does not select a common triple across fits or give a readout. Pure rays, graph, symmetric auxiliary comparisons and tuned data are supplied. No physical geometry, factorization, time or operation is needed for feasibility. The full static fit supplies no new accessible record, observer, object or event.

Three magnitudes a,b,c in (0,1) have determinant range 1−a²−b²−c² ± 2abc over the loop phase, with smaller principal minors positive. Negative maximum means impossible, positive minimum forces three, otherwise two suffice. Thirds force three, halves allow two. Unequal examples in that order followed by an impossible one are (1/5,1/3,1/2), (3/5,4/5,1/2), (9/10,9/10,1/10). This is conditional necessity. Compare [Laurent and Varvitsiotis](https://arxiv.org/abs/1204.0734) on worst-case real Gram dimension with specified entries. Here fixed complex modulus data reduce at rank two to real unit Bloch dots D=2F−1 by the Pauli projector identity. That reduction exhausts qubit phases. No priority claim.

## Replacing each link

Use GC17 and GC18 exactly at h=.01/n², γ=.000005 h², η=γ/(8n), C=cos(η/2). GC17 forces spread ≥γ among the n angles between branch terminals in any separate exact qubit fits. GC18 joins consecutive terminals along each of two chains at Bloch angle η. Remove each such UV edge. Add private labels A,B and supply only these five dots per link, with a separate parameter per link:

    1/2 < t < 1/2 + η²/32
    A·B = d = 2t²−1
    A·U = A·V = B·U = B·V = k = Ct.

Dots abbreviate fidelity data. Since 1−C ≥ η²/10 for these tiny angles by Taylor's inequality, k<1/2 and −1/2<d<0. Total labels n(n+1)+4(n−1).

In a qubit both endpoints have dot C with the unit bisector (A+B)/(2t), hence mutual angle at most η even allowing coincidences. Conversely for endpoints at angle η choose M along U+V and N unit normal to U,V. Then A,B=tM ± √(1−t²)N work. GC18's full rank-three realization keeps all terminals in a common qubit, so these auxiliaries lie there too. The lifted private ray remains outside. The same insertion works in the GC18 path and final-spoke cuts and changed-omission qubit control. For an original label deletion first make the inherited incident path cut or final-spoke cut for a pole, insert all auxiliaries, then restrict.

### Error exclusion

Even error ≤ε=η²/100 in each fidelity is impossible in a qubit. Each fitted endpoint has dot at least (2Ct−4ε)/√(4t²+4ε) ≥ C−6ε with the fitted bisector, by t≥1/2 and (1+x)^(-1/2)≥1−x/2. This exceeds cos η since C−cos η>.3η². Each link thus spans less than 2η. By GC17's matched-sign bound, ε<10⁻¹³ h³/n implies each actual branch angle differs from an exact signed solution by at most γ/50. Therefore exact angles have spread below 4(n−1)η+2γ/50<γ, impossible. This one-sided gap shrinks as n⁻¹⁰. There is no general stability claim for deletion fits.

## Cutting any one of the five

Use the GC18 fit cutting the corresponding old link. Its endpoints are separated by δ=h+η on the P chain or h−η on the R chain, so η<δ<.002. Insert all other links as above. With M,N as before, set a=k/cos(δ/2) in (0,1).

* Without AB take A,B=aM ± √(1−a²)N. Their dot is greater than d.
* Without one spoke, rename so A has both spokes and B retains only its spoke to X in {U,V}. Take A=aM+√(1−a²)N. Completing B with dots k to X and d to A is possible because the determinant of the X,A,B dot matrix is (1−d)(1+d−2k²)>0. Explicitly use B=k(1−r)X+rA+w(X×A), r=(d−k²)/(1−k²), w=√((1−d)(1+d−2k²))/(1−k²). The omitted spoke cannot be satisfied since δ>η.

Deleting an auxiliary follows by restriction after cutting AB. Strict retained comparisons force dimension at least two after each deletion.

**One choice works simultaneously.** Fix the finitely many old realizations above for each n, independently of t. Process links in order. Each added auxiliary has a retained dot Ct with at least one old terminal in every construction, varying strictly with t. Each collision with any fixed old or previously added ray thus forbids at most one t per auxiliary per realization. The two current auxiliaries differ by their mutual dot or the opposite nonzero signs in the AB cut. Avoid the finite union of forbidden values in the open interval. This also works with rational parameters, or by skipping any candidate whose retained dot equals a fixed competing dot. This existence argument is separate from the particular numerical choices below.

## How far from the extremes can a diamond go?

Here is a stronger local bound than the equal-projection case in the scope. For any feasible qubit diamond with all five absolute dots ≤m<1/2, each endpoint's squared projection on the anchor plane is at most 2m²/(1−m) by the minimum eigenvalue of the two-anchor Gram matrix. Choose opposite normal signs independently. The resulting endpoint chord is at least 2√(1−2m²/(1−m)), even if coincidences are allowed. Thus to force angle ≤η in every fit one needs

    2m²/(1−m) ≥ C².

Equality is sharp locally. Take the positive root m, anchor dot −m and all four spokes m. The common projection has norm C and opposite signs give angle η. The root tends to 1/2 as η tends to zero. Consequently no fixed narrower symmetric fidelity interval inside [1/4,3/4] works for arbitrarily small forced angles with this isolated five-edge design. This sharp local calculation does not claim an optimal network or that the root itself avoids global collisions.

## Reproduction and checkpoint

Run python3 verify.py with assertions, Python 3.12.16 and mpmath 1.3.0, compare expected.txt and run sha256sum -c SHA256SUMS. The adapted GC18 replay checks the five exact determinant controls and reconstructs 440 single comparison cuts and eight changed-omission controls for n=3…10 at 80 digits. It uses t=1/2+η²(1+2j+l)/(64n) at zero-based link j and chain l=0,1. Retained dots and norms use tolerance 10⁻⁶⁵. New pair separations in 1−dot must exceed 10⁻⁶⁰. This finite replay does not certify exact noncollision. Full lift and inherited cuts use analytic transfer and the linked dependencies. Challenge by a full qubit fit, a failed cut, or a violation of the local lower bound.

Next test internal branch comparisons bounded away from unity by alternating ordinary latitude bands, auditing the final predecessor, distinctness and lift. Check #284 for signed review before integration. Working R28 only through the publication coordinator. No adopted edition change.
